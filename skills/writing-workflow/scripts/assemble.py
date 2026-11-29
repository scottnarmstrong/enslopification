#!/usr/bin/env python3
"""Assemble the manuscript from the writers' drafts and the frozen text: the assembler places frozen statements,
writers never retype them (L51).

Usage: assemble.py CONFIG.json [--check] [--drift-log FILE] [--quiet]
                   [--hashes OUT.tsv] [--compare-hashes OLD.tsv [--reasons FILE]]

What it does, in order:
  1. reads the frozen files and collects every theorem-like environment that carries a \\label (the frozen text);
  2. for every draft, in the order of the config, replaces each theorem-like environment whose label is frozen by the
     frozen text, verbatim (resync), and records a drift entry when the draft's text differed (comments ignored,
     each run of whitespace collapsed to one space: "ab" and "a b" differ);
  3. in a Part II draft, removes an environment that carries a principal label (one that Part I states) and heads
     the proof that follows "Proof of <Kind>~\\ref{label}", so that principal statements are stated once;
  4. concatenates the drafts into the output file (and, with section_dir, writes each assembled draft there);
  5. reports labels defined twice and frozen statements missing from the assembled text. A frozen statement is
     present only if its environment, with its label, is present: a draft holds at the statement's place the
     environment with the frozen label (a copy or an empty one; its body is replaced), never a bare \\label on
     a section. After placement every statement must equal its frozen text exactly. When a step-5 or placement
     problem exists nothing is written (the previous output stays), with or without --check.

Hashes (L18): --hashes OUT.tsv (the only file written under --check, and only when no step-5 or placement
problem exists) writes the SHA-256 of every labelled statement and every proof body of the
assembled text (comments ignored, whitespace runs collapsed), keyed by label ("proof:LABEL" for a proof, named after the
statement above it or the \\ref in its heading). Run it before and after a polishing pass; --compare-hashes OLD.tsv
lists every key whose hash changed, appeared or vanished, and exits 1 unless --reasons FILE (TSV: key, then a
written reason) gives a reason for each.

With --check no manuscript file is written: the exit status is 1 if any draft text differs from the frozen text (the labels
are printed), or if a step-5 problem exists. Without it, drift is listed and repaired (exit 0 for drift alone).
Run it at every integration, after the editor has placed the delivered section in its draft file, and snapshot
(snapshot.sh) before.

Config (JSON; relative paths are relative to the config file; keys starting with "_" are notes):
  sections            ordered list; each item is a path or {"file": path, "part": 1 or 2}
  default_part        part of a path item (default 2); Part I files state the principal statements
  frozen              list of frozen files (paths or globs)
  output              the assembled file
  section_dir         optional: also write each assembled draft here, under its own file name
  principal           optional explicit list of principal labels
  principal_from_part1  also take every labelled statement environment of the Part I drafts (default true)
  principal_pattern   optional regex: only matching labels count as principal
  envs                statement environments (default theorem, lemma, proposition, corollary, definition,
                      maintheorem, claim)
  kinds               {environment: word for the proof heading}, e.g. {"maintheorem": "Theorem"}; the default
                      is the environment name capitalised, taken from the statement in Part I when it exists

Assumes: statements are theorem-like environments whose first \\label comes before any nested environment, comments
start with an unescaped %, and environments of one name do not nest. Does not check: that the frozen text is
correct, that a proof belongs to the statement above it, that references resolve (check_labels.py does), or the
mathematics of anything it places. The config has no field that names a home section per frozen statement, so
the assembler does not check that a frozen label sits in its home section (none is invented here); a frozen
statement placed in the wrong section is found by the register and the review.

Exit status: 0 ok; 1 drift under --check, missing or duplicated labels, a principal label never stated in Part I;
2 usage or input error (unreadable file, malformed config, unbalanced environment).

Example config:
  {"sections": [{"file": "drafts/intro.tex", "part": 1}, "drafts/s03.tex", "drafts/s04.tex"],
   "frozen": ["frozen/*.tex"], "output": "build/assembled.tex", "principal_pattern": "^(thm|prop):"}
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

DEFAULT_ENVS = ["theorem", "lemma", "proposition", "corollary", "definition", "maintheorem", "claim"]


class InputError(Exception):
    pass


def mask(text: str) -> str:
    """Blank out comments and verbatim-like environments, keeping every offset and newline."""
    def blank(m: re.Match) -> str:
        return re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"\\begin\{(verbatim|lstlisting|comment)\*?\}.*?\\end\{\1\*?\}", blank, text, flags=re.S)
    return re.sub(r"(?<!\\)%[^\n]*", blank, text)


def norm(text: str) -> str:
    """Drop comments, collapse each run of whitespace to one space (to a blank line when the run holds one)."""
    t = re.sub(r"(?<!\\)%[^\n]*", "", text)
    return re.sub(r"\s+", lambda m: "\n\n" if m.group(0).count("\n") > 1 else " ", t).strip()


@dataclass
class Stmt:
    env: str
    start: int
    end: int
    label: str | None


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def statements(text: str, envs: list[str], where: str) -> list[Stmt]:
    """Top-level statement environments of `text`, each with its first label (None if it has none)."""
    m_text = mask(text)
    begin = re.compile(r"\\begin\{(" + "|".join(map(re.escape, envs)) + r")\}")
    out: list[Stmt] = []
    pos = 0
    while True:
        m = begin.search(m_text, pos)
        if not m:
            return out
        env = m.group(1)
        tok = re.compile(r"\\(begin|end)\{" + re.escape(env) + r"\}")
        depth, end = 1, None
        for t in tok.finditer(m_text, m.end()):
            depth += 1 if t.group(1) == "begin" else -1
            if depth == 0:
                end = t.end()
                body_end = t.start()
                break
        if end is None:
            raise InputError(f"{where}:{line_of(text, m.start())}: \\begin{{{env}}} is never closed")
        i = m.end()
        while i < body_end and m_text[i].isspace():
            i += 1
        if i < body_end and m_text[i] == "[":           # optional argument, brackets may nest
            d = 0
            while i < body_end:
                d += {"[": 1, "]": -1}.get(m_text[i], 0)
                i += 1
                if d == 0:
                    break
        label = None
        lm = re.search(r"\\label\{([^}]*)\}", m_text[i:body_end])
        if lm and "\\begin{" not in m_text[i:i + lm.start()]:
            label = lm.group(1).strip()
        out.append(Stmt(env, m.start(), end, label))
        pos = end


def sha(text: str) -> str:
    return hashlib.sha256(norm(text).encode("utf-8")).hexdigest()


def body_hashes(result: dict[str, str], envs: list[str]) -> dict[str, str]:
    """SHA-256 of every labelled statement and every proof of the assembled sections."""
    out: dict[str, str] = {}
    for name, text in result.items():
        sts = [s for s in statements(text, envs, name) if s.label]
        for st in sts:
            out[st.label] = sha(text[st.start:st.end])
        for pr in statements(text, ["proof"], name):
            head = text[pr.start:pr.start + 300].split("\n")[0]
            m = re.search(r"\\ref\{([^}]*)\}", head)
            above = [s.label for s in sts if s.end <= pr.start]
            key = m.group(1) if m else (above[-1] if above else None)
            if key is None:
                continue
            k, n = "proof:" + key, 1
            while k in out:
                n += 1
                k = f"proof:{key}#{n}"
            out[k] = sha(text[pr.start:pr.end])
    return out


def label_defs(text: str) -> list[str]:
    return [x.strip() for x in re.findall(r"\\label\{([^}]*)\}", mask(text))]


def load_config(path: Path) -> dict:
    try:
        cfg = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise InputError(f"{path}: {e}")
    if not isinstance(cfg, dict):
        raise InputError(f"{path}: the config must be a JSON object")
    base = path.resolve().parent
    for key in ("sections", "frozen", "output"):
        if key not in cfg:
            raise InputError(f"{path}: missing key {key!r}")

    def p(x: str) -> Path:
        return (base / x).resolve() if not Path(x).is_absolute() else Path(x)
    default_part = int(cfg.get("default_part", 2))
    secs = []
    for item in cfg["sections"]:
        d = {"file": item} if isinstance(item, str) else dict(item)
        if "file" not in d:
            raise InputError(f"{path}: a section needs 'file'")
        d["file"] = p(d["file"])
        d["part"] = int(d.get("part", default_part))
        if d["part"] not in (1, 2):
            raise InputError(f"{path}: part must be 1 or 2 ({d['file']})")
        secs.append(d)
    frozen: list[Path] = []
    for g in cfg["frozen"]:
        hits = sorted(glob.glob(str(p(g))))
        if not hits:
            raise InputError(f"{path}: no frozen file matches {g!r}")
        frozen += [Path(h) for h in hits]
    cfg = dict(cfg, sections=secs, frozen=frozen, output=p(cfg["output"]))
    if cfg.get("section_dir"):
        cfg["section_dir"] = p(cfg["section_dir"])
    return cfg


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise InputError(f"{path}: {e}")


def assemble(cfg: dict, check: bool) -> tuple[dict[str, str], list[str], list[str]]:
    """Return ({section file: assembled text}, drift lines, problem lines)."""
    envs = cfg.get("envs", DEFAULT_ENVS)
    kinds = {e: e.capitalize() for e in envs}
    kinds.update(cfg.get("kinds", {}))
    problems: list[str] = []

    frozen: dict[str, str] = {}
    for f in cfg["frozen"]:
        t = read(f)
        for s in statements(t, envs, str(f)):
            if s.label is None:
                continue
            if s.label in frozen:
                problems.append(f"frozen label defined twice: {s.label} ({f})")
            frozen[s.label] = t[s.start:s.end]

    texts = {str(s["file"]): read(s["file"]) for s in cfg["sections"]}
    principal: dict[str, str] = {}            # label -> kind word
    pat = re.compile(cfg["principal_pattern"]) if cfg.get("principal_pattern") else None
    for lab in cfg.get("principal", []):
        principal[lab] = ""
    if cfg.get("principal_from_part1", True):
        for s in cfg["sections"]:
            if s["part"] != 1:
                continue
            for st in statements(texts[str(s["file"])], envs, str(s["file"])):
                if st.label and (pat is None or pat.search(st.label)):
                    principal[st.label] = kinds.get(st.env, st.env.capitalize())
    stated_in_one = {st.label for s in cfg["sections"] if s["part"] == 1
                     for st in statements(texts[str(s["file"])], envs, str(s["file"])) if st.label}
    for lab in sorted(principal):
        if lab not in stated_in_one:
            problems.append(f"principal label never stated in Part I: {lab}")

    drift: list[str] = []
    result: dict[str, str] = {}
    for s in cfg["sections"]:
        name = str(s["file"])
        text = texts[name]
        edits: list[tuple[int, int, str]] = []
        for st in statements(text, envs, name):
            if st.label is None:
                continue
            old = text[st.start:st.end]
            if st.label in frozen and norm(old) != norm(frozen[st.label]):
                drift.append(f"{Path(name).name}\t{st.label}\tline {line_of(text, st.start)}")
            if s["part"] == 2 and st.label in principal:
                end = st.end
                while end < len(text) and text[end].isspace():
                    end += 1
                edits.append((st.start, end, ""))
                kind = principal[st.label] or kinds.get(st.env, st.env.capitalize())
                pm = re.match(r"(?:\s*(?:%[^\n]*\n))*\s*\\begin\{proof\}(?!\s*\[)", text[st.end:])
                if pm:
                    b = st.end + pm.end()
                    edits.append((b, b, f"[Proof of {kind}~\\ref{{{st.label}}}]"))
                else:
                    problems.append(f"{Path(name).name}: {st.label} removed but no plain proof follows it")
            elif st.label in frozen:
                edits.append((st.start, st.end, frozen[st.label]))
        for a, b, new in sorted(edits, reverse=True):
            text = text[:a] + new + text[b:]
        result[name] = text.rstrip() + "\n"

    assembled = "\n".join(result.values())
    defs = label_defs(assembled)
    for lab in sorted({d for d in defs if defs.count(d) > 1}):
        problems.append(f"label defined twice: {lab}")
    # A frozen statement is present only as its environment with its label; a bare \label elsewhere does not count.
    placed: dict[str, list[str]] = {}
    for name, text in result.items():
        for st in statements(text, envs, name):
            if st.label:
                placed.setdefault(st.label, []).append(text[st.start:st.end])
    for lab in sorted(frozen):
        if lab not in placed:
            problems.append(f"frozen statement missing from the assembled text (no environment with its label): {lab}")
        elif any(t != frozen[lab] for t in placed[lab]):
            problems.append(f"placed statement differs from the frozen text: {lab}")
    return result, drift, problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Assemble the manuscript from drafts and frozen text; the assembler places frozen statements.",
        epilog="Example: assemble.py assemble.json --check   (exit 1 if a draft differs from the frozen text)\n"
               "         assemble.py assemble.json --drift-log drift.tsv   (resync, write, log)",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", help="JSON config (see the module docstring)")
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 on drift or a label problem")
    ap.add_argument("--drift-log", metavar="FILE", help="append one TSV line per drifted statement (not with --check)")
    ap.add_argument("--quiet", action="store_true", help="print only the summary line")
    ap.add_argument("--hashes", metavar="OUT.tsv", help="write the hash of every statement and proof body")
    ap.add_argument("--compare-hashes", metavar="OLD.tsv", help="list keys whose hash differs from this earlier file")
    ap.add_argument("--reasons", metavar="FILE", help="TSV key<TAB>reason: a written reason per changed hash")
    a = ap.parse_args(argv)
    try:
        cfg = load_config(Path(a.config))
        result, drift, problems = assemble(cfg, a.check)
    except InputError as e:
        print(f"assemble: {e}", file=sys.stderr)
        return 2
    if not a.quiet:
        for d in drift:
            print(("DRIFT\t" if a.check else "RESYNCED\t") + d)
        for p in problems:
            print("PROBLEM\t" + p)
    nh = 0
    structural = len(problems)
    hs: dict[str, str] = {}
    if a.hashes or a.compare_hashes:
        hs = body_hashes(result, cfg.get("envs", DEFAULT_ENVS))
        if a.compare_hashes:
            try:
                old = dict(l.rstrip("\n").split("\t")[:2] for l in open(a.compare_hashes, encoding="utf-8") if "\t" in l)
                why = {}
                if a.reasons:
                    for l in open(a.reasons, encoding="utf-8"):
                        k, _, r = l.rstrip("\n").partition("\t")
                        if k and r.strip():
                            why[k] = r.strip()
            except OSError as e:
                print(f"assemble: {e}", file=sys.stderr)
                return 2
            for k in sorted(set(old) | set(hs)):
                if old.get(k) != hs.get(k):
                    kind = "NEW" if k not in old else "GONE" if k not in hs else "CHANGED"
                    if k in why:
                        print(f"{kind}\t{k}\treason: {why[k]}")
                    else:
                        nh += 1
                        problems.append(f"hash {kind.lower()} without a written reason: {k}")
                        print(f"{kind}\t{k}\tNO REASON")
    # Every write comes after the structural gate: on a structural problem the previous output and hash file stay.
    if a.hashes and not structural:
        Path(a.hashes).parent.mkdir(parents=True, exist_ok=True)
        Path(a.hashes).write_text("".join(f"{k}\t{v}\n" for k, v in sorted(hs.items())), encoding="utf-8")
    wrote = not a.check and not structural
    if wrote:
        out: Path = cfg["output"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(result.values()), encoding="utf-8")
        if cfg.get("section_dir"):
            cfg["section_dir"].mkdir(parents=True, exist_ok=True)
            for name, t in result.items():
                (cfg["section_dir"] / Path(name).name).write_text(t, encoding="utf-8")
        if a.drift_log and drift:
            with open(a.drift_log, "a", encoding="utf-8") as fh:
                for d in drift:
                    fh.write(d + "\n")
    bad = bool(problems) or (a.check and bool(drift))
    print(f"assemble: {len(result)} section(s); {len(drift)} drifted statement(s) "
          f"{'found' if a.check else 'resynced'}; {len(problems)} problem(s)"
          + (f"; wrote {cfg['output']}" if wrote else "" if a.check else "; NOT written (structural problems)"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
