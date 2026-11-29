#!/usr/bin/env python3
"""Check the labels and references of an assembled manuscript (or of a list of section files).

Usage: check_labels.py FILE [FILE ...] [--frozen FILE ...] [--inventory OUT.tsv] [--split-sections]
                       [--typed-error] [--quiet]

Each FILE is one section (the section's name is the file name without its extension); with --split-sections every
\\section of a file is a section of its own (named FILE#N), which makes a single assembled file usable for the
inventory. Reported, in the order of the output:
  DUPLICATE   a label defined twice (error)
  UNDEFINED   a \\ref, \\eqref, \\autoref, \\cref, \\Cref, \\pageref or \\nameref to a label no file defines (error)
  MISSING     with --frozen: a label defined in a frozen file and in none of the FILEs (error)
  TYPED       a number typed by hand where a \\ref belongs, such as "Lemma 3.2" or "Section~4" (warning; an error
              with --typed-error); a number followed by "of [..]" or "of \\cite" names another work and is skipped
With --inventory OUT.tsv, every citation from one section to a label defined in another is written as
citing_section, label, defining_section, line (a header row first; line is in the citing file). That table is the
input of the routed-inputs check of cross-section-consistency. Labels cited by several comma-separated keys
(\\cref{a,b}) are split. Comments and verbatim text are ignored.

Assumes: labels are written \\label{...}; references use the commands above; a section is a file or a \\section.
Does not check: that a label is attached to the right object, that typed numbers are wrong (a quotation of a
published theorem number is legitimate), citations (\\cite), or numbering as compiled (the LaTeX log shows that).

Exit status: 0 no error-class finding; 1 at least one; 2 usage or input error.
Example: check_labels.py sections/*.tex --frozen frozen/*.tex --inventory xref/routed.tsv
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REF_CMDS = r"ref|eqref|autoref|cref|Cref|vref|pageref|nameref"
REF = re.compile(r"\\(?:" + REF_CMDS + r")\*?\s*\{([^}]*)\}")
LABEL = re.compile(r"\\label\{([^}]*)\}")
TYPED = re.compile(
    r"\b(?:Theorems?|Lemmas?|Propositions?|Corollar(?:y|ies)|Definitions?|Remarks?|Claims?|Sections?|Appendix|"
    r"Appendices|Equations?|Examples?|Figures?|Tables?|Eqs?\.)(?:~|\\,|\s)\s*\(?\d+(?:\.\d+)*[a-z]?\)?")
EXTERNAL = re.compile(r"\s*(?:of|in|from)(?:~|\s)+(?:\\cite|\[)")


def mask(text: str) -> str:
    def blank(m: re.Match) -> str:
        return re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"\\begin\{(verbatim|lstlisting|comment)\*?\}.*?\\end\{\1\*?\}", blank, text, flags=re.S)
    return re.sub(r"(?<!\\)%[^\n]*", blank, text)


def sections_of(path: Path, split: bool) -> list[tuple[str, str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print(f"check_labels: {path}: {e}", file=sys.stderr)
        sys.exit(2)
    if not split:
        return [(path.stem, text)]
    cuts = [m.start() for m in re.finditer(r"\\section\*?\s*[\[{]", mask(text))]
    if not cuts or cuts[0] != 0:
        cuts = [0] + cuts
    # newlines stand in for the text before a chunk, so that line numbers are those of the file
    return [(f"{path.stem}#{i + 1}", "\n" * text.count("\n", 0, a) + text[a:b])
            for i, (a, b) in enumerate(zip(cuts, cuts[1:] + [len(text)]))]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Duplicate labels, undefined references, hand-typed numbers, missing frozen labels.",
        epilog="Example: check_labels.py sections/*.tex --frozen frozen/*.tex --inventory xref/routed.tsv",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", help="TeX files: the assembled manuscript, or one file per section")
    ap.add_argument("--frozen", action="append", default=[], metavar="FILE",
                    help="frozen file whose labels must all occur in FILEs (repeatable)")
    ap.add_argument("--inventory", metavar="OUT.tsv", help="write citations between sections to this TSV")
    ap.add_argument("--split-sections", action="store_true", help="treat each \\section of a file as a section")
    ap.add_argument("--typed-error", action="store_true", help="count hand-typed numbers as errors")
    ap.add_argument("--quiet", action="store_true", help="print only the summary line")
    a = ap.parse_args(argv)

    secs: list[tuple[str, str, str]] = []              # (section, file name, masked text)
    for f in a.files:
        for name, text in sections_of(Path(f), a.split_sections):
            secs.append((name, Path(f).name, mask(text)))
    defs: dict[str, list[tuple[str, int]]] = {}
    for name, _, t in secs:
        for m in LABEL.finditer(t):
            defs.setdefault(m.group(1).strip(), []).append((name, t.count("\n", 0, m.start()) + 1))

    out: list[str] = []
    errors = warnings = 0
    for lab, where in sorted(defs.items()):
        if len(where) > 1:
            errors += 1
            out.append(f"DUPLICATE\t{lab}\t" + "; ".join(f"{s}:{ln}" for s, ln in where))
    cites: list[tuple[str, str, int]] = []
    for name, fname, t in secs:
        for m in REF.finditer(t):
            ln = t.count("\n", 0, m.start()) + 1
            for lab in (x.strip() for x in m.group(1).split(",") if x.strip()):
                cites.append((name, lab, ln))
                if lab not in defs:
                    errors += 1
                    out.append(f"UNDEFINED\t{lab}\t{name}:{ln}")
        for m in TYPED.finditer(t):
            if EXTERNAL.match(t, m.end()):
                continue
            warnings += 0 if a.typed_error else 1
            errors += 1 if a.typed_error else 0
            out.append(f"TYPED\t{m.group(0).strip()!r}\t{name}:{t.count(chr(10), 0, m.start()) + 1}")
    missing = 0
    if a.frozen:
        want: dict[str, str] = {}
        for f in a.frozen:
            try:
                for lab in LABEL.findall(mask(Path(f).read_text(encoding="utf-8"))):
                    want.setdefault(lab.strip(), Path(f).name)
            except (OSError, UnicodeDecodeError) as e:
                print(f"check_labels: {f}: {e}", file=sys.stderr)
                return 2
        for lab, f in sorted(want.items()):
            if lab not in defs:
                missing += 1
                errors += 1
                out.append(f"MISSING\t{lab}\t(frozen in {f})")
    if a.inventory:
        rows = sorted({(c, lab, defs[lab][0][0], ln) for c, lab, ln in cites
                       if lab in defs and defs[lab][0][0] != c}, key=lambda r: (r[0], r[2], r[1], r[3]))
        Path(a.inventory).parent.mkdir(parents=True, exist_ok=True)
        with open(a.inventory, "w", encoding="utf-8") as fh:
            fh.write("citing_section\tlabel\tdefining_section\tline\n")
            for r in rows:
                fh.write("\t".join(map(str, r)) + "\n")
        out.append(f"INVENTORY\t{len(rows)} citation(s) between sections written to {a.inventory}")
    if not a.quiet:
        print("\n".join(out))
    print(f"check_labels: {len(secs)} section(s), {len(defs)} label(s), {len(cites)} reference(s); "
          f"{errors} error(s), {warnings} warning(s)" + (f", {missing} frozen label(s) missing" if a.frozen else ""))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
