#!/usr/bin/env python3
"""Counted, protected renaming of terms across a manuscript.

Usage:
    rename_sweep.py RENAMES FILE_OR_DIR... [--protect LIST] [--apply] [--tsv OUT] [--glob '*.tex'] [--ignore-case]

RENAMES is a tab-separated file, one `old<TAB>new` per line (blank lines and lines starting with # are ignored).
LIST is a file with one protected term per line: terms a human reader uses, which no rename may touch.

Without --apply nothing is written: the script counts, per rename and per file, the whole-word occurrences it
would replace. With --apply it writes the files, but only if every protected term occurs as often after the sweep
as before, in every file. A rename whose old term is itself protected is refused. An occurrence of an old term
inside a protected term (old "field", protected "random field") is masked, counted as kept, and left alone.

Assumes: plain text sources (TeX or Markdown); a term is a whole word, bounded by anything but a letter, so
`\\old` and `old_1` match and `older` does not; renames are applied in the order of the file, each to the result of
the previous ones. Does not check: that a rename is right, that the new term is free in the text, spelling, case
variants (use --ignore-case), plurals or inflected forms (list them as separate renames), or references to a term
inside labels or file names.

Exit codes: 0 ok, 1 a protected term would change or a rename touches one, 2 usage or input error.

Example:
    printf 'site\\tvertex\\n' > renames.tsv; printf 'site percolation\\n' > protect.txt
    rename_sweep.py renames.tsv manuscript/ --protect protect.txt --tsv counts.tsv          # dry run
    rename_sweep.py renames.tsv manuscript/ --protect protect.txt --apply
"""
from __future__ import annotations

import argparse
import fnmatch
import os
import re
import sys


def die(msg: str, code: int = 2) -> None:
    print(f"rename_sweep: {msg}", file=sys.stderr)
    sys.exit(code)


def word_re(term: str, flags: int) -> re.Pattern:
    return re.compile(r"(?<![A-Za-z])" + re.escape(term) + r"(?![A-Za-z])", flags)


def read_pairs(path: str) -> list[tuple[str, str]]:
    pairs = []
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError as e:
        die(f"cannot read {path}: {e}")
    for n, line in enumerate(lines, 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 2 or not parts[0].strip():
            die(f"{path}:{n}: expected 'old<TAB>new'")
        pairs.append((parts[0].strip(), parts[1].strip()))
    if not pairs:
        die(f"{path}: no renames")
    return pairs


def read_terms(path: str | None) -> list[str]:
    if not path:
        return []
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except OSError as e:
        die(f"cannot read {path}: {e}")
    return [t.strip() for t in lines if t.strip() and not t.lstrip().startswith("#")]


def collect(paths: list[str], pattern: str) -> list[str]:
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, _, names in os.walk(p):
                files += [os.path.join(root, n) for n in sorted(names) if fnmatch.fnmatch(n, pattern)]
        elif os.path.isfile(p):
            files.append(p)
        else:
            die(f"no such file or directory: {p}")
    if not files:
        die("no files to sweep")
    return sorted(set(files))


def mask(text: str, protected: list[re.Pattern]) -> tuple[str, int]:
    """Replace every protected occurrence by NUL characters of the same length; return the text and the count."""
    n = 0
    for rx in protected:
        def blank(m: re.Match) -> str:
            nonlocal n
            n += 1
            return "\0" * len(m.group(0))
        text = rx.sub(blank, text)
    return text, n


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog=__doc__.split("\n\n", 1)[1],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("renames", help="TSV file: old<TAB>new")
    ap.add_argument("paths", nargs="+", help="files or directories to sweep")
    ap.add_argument("--protect", default=os.environ.get("ENSLOP_PROTECT"),
                    help="file of protected terms, one per line (env ENSLOP_PROTECT)")
    ap.add_argument("--apply", action="store_true", help="write the files (default: dry run)")
    ap.add_argument("--glob", default="*.tex", help="file pattern for directories (default '*.tex')")
    ap.add_argument("--ignore-case", action="store_true", help="match terms case-insensitively")
    ap.add_argument("--tsv", help="write the table rename<TAB>file<TAB>replaced<TAB>kept to this file")
    a = ap.parse_args()

    flags = re.I if a.ignore_case else 0
    pairs = read_pairs(a.renames)
    terms = read_terms(a.protect)
    files = collect(a.paths, a.glob)
    prot_rx = [word_re(t, flags) for t in sorted(terms, key=len, reverse=True)]

    clash = [(o, t) for o, _ in pairs for t in terms
             if (o.lower() == t.lower() if a.ignore_case else o == t)]
    for o, t in clash:
        print(f"REFUSED: the rename of '{o}' touches the protected term '{t}'", file=sys.stderr)
    if clash:
        print("rename_sweep: FAIL (a rename names a protected term)")
        sys.exit(1)

    texts = {f: open(f, encoding="utf-8").read() for f in files}
    before = {f: [len(rx.findall(texts[f])) for rx in prot_rx] for f in files}
    rows: list[tuple[str, str, int, int]] = []
    new_texts = dict(texts)
    for old, new in pairs:
        rx = word_re(old, flags)
        for f in files:
            masked, _ = mask(new_texts[f], prot_rx)
            total = len(rx.findall(new_texts[f]))
            free = len(rx.findall(masked))
            if total == 0:
                continue
            # replace only where the masked text matches, so protected occurrences stay
            out, last = [], 0
            for m in rx.finditer(masked):
                out.append(new_texts[f][last:m.start()])
                out.append(new)
                last = m.end()
            out.append(new_texts[f][last:])
            new_texts[f] = "".join(out)
            rows.append((old, f, free, total - free))

    bad = []
    for f in files:
        after = [len(rx.findall(new_texts[f])) for rx in prot_rx]
        for t, b, c in zip(sorted(terms, key=len, reverse=True), before[f], after):
            if b != c:
                bad.append((f, t, b, c))

    width = max([len(r[0]) for r in rows] + [6])
    print(f"{'rename':<{width}}  replaced  kept  file")
    for old, f, n, kept in rows:
        print(f"{old:<{width}}  {n:>8}  {kept:>4}  {f}")
    if a.tsv:
        with open(a.tsv, "w", encoding="utf-8") as fh:
            fh.write("rename\tfile\treplaced\tkept\n")
            for old, f, n, kept in rows:
                fh.write(f"{old}\t{f}\t{n}\t{kept}\n")
    for f, t, b, c in bad:
        print(f"PROTECTED TERM CHANGED: '{t}' in {f}: {b} before, {c} after", file=sys.stderr)
    replaced = sum(r[2] for r in rows)
    if bad:
        print(f"rename_sweep: FAIL ({len(bad)} protected count(s) would change; nothing written)")
        sys.exit(1)
    if a.apply:
        for f in files:
            if new_texts[f] != texts[f]:
                with open(f, "w", encoding="utf-8") as fh:
                    fh.write(new_texts[f])
    mode = "applied" if a.apply else "dry run"
    print(f"rename_sweep: ok ({mode}) {replaced} replacement(s) in {len({r[1] for r in rows})} of {len(files)} file(s), "
          f"{sum(r[3] for r in rows)} kept inside protected terms")


if __name__ == "__main__":
    main()
