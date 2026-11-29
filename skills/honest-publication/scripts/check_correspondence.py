#!/usr/bin/env python3
"""Check a published correspondence table (numbered statements <-> Lean declarations) mechanically.

Usage:
  check_correspondence.py TABLE.tsv --db GRAPH.sqlite [--tex PATH ...] [--commit SHA]
                          [--lean-repo DIR] [--check-graph-locations] [options]

TABLE.tsv: UTF-8, tab-separated, one header row. Lines starting with "#" above the header are
metadata "# key: value"; the table must record its pin as "# commit: <hash>" (or pass --pin-file).
Columns (found by header, case-insensitive; override with --col-*):
  label     the \\label of the statement, definition or display in the TeX
  kind      free text (definition, lemma, identity, ...)
  names     Lean declarations, separated by --sep (default ";"); a name may carry a tag in
            parentheses, e.g. "Foo.bar (Mathlib)": tags listed in --external-tags are external
            declarations, counted but not looked up; an entry wholly in parentheses is a note
  relation  one of --relations (default DIRECT,WEAKENING,COMPOSITION,CITED,SHARPER,NONE)
  where     file:line or file:start-end entries at the pinned commit, separated by --sep
  support   optional (required by --require-support): the support of the claim, one of lean (proved by
            the listed declarations), audited (proved on paper only, audited; no declaration) or both
            (a formal part and an audited part, e.g. a SHARPER row)
  chain     optional: the status of the listed declarations, one of on-chain, paper-only, dead (the
            decl_status of closure.py); it applies only to rows that name a declaration
Other columns (e.g. notes, with the bibliography key of a standard result) are ignored. Several
rows may share a label (one row per part of a statement). The relation words and the chain
statuses are defined in references/correspondence-and-statement.md of the honest-publication
skill. An association with a declaration is not an equivalence: the header of the table says so.

A names cell "-" or an em dash means no declaration. A where entry may be a GitHub link
(.../blob/<commit>/<path>#L10-L20) or a module name with a line (Pkg.Sub.Mod:52, read as
Pkg/Sub/Mod.lean). Rows whose relation is in --text-relations (default NONE) point into the
TeX and are not looked up in the Lean repository.

The support column records what backs the claim, the chain column what the listed declarations are; never
use one for the other. The relation column is checked for membership in the allowed set and for the declarations it
requires, never for being the RIGHT relation: whether an item is exact, a specialization, an
ingredient or sharper on the page is a judgment of a reader of the two texts, and this script
cannot make it. The chain column, when present, is checked against the graph (see CHAIN-*
below); the script does not check that the graph was built at the table's pin.

Checks (each failure is printed with a tag; any failure gives exit 1):
  NOT-IN-GRAPH / UNUSED  every Lean name exists in the graph table and has used = 1 there (it is in
                         the closure of the main theorem as computed by the graph builder)
  BAD-RELATION           the relation is in the allowed set (put notes in another column)
  NO-LABEL / NO-NAMES    every row has a label; rows whose relation is in --needs-names (default
                         every relation but NONE) list at least one declaration
  NO-PIN / PIN-MISMATCH  a commit is recorded, equals --commit when given (prefix match), and every
                         link in a where cell is pinned at that commit
  LABEL-NOT-IN-TEX       with --tex: every table label is a \\label of the TeX
  NOT-IN-TABLE           with --tex: every label of a numbered statement environment is in the table
                         (--envs auto = environments declared by \\newtheorem; --displays adds
                         labelled equation, align, gather, multline, flalign, eqnarray)
  BAD-LOCATION           with --lean-repo: the commit exists there, each cited file exists at the
                         commit and each cited line is within it (uses git)
  STALE-LOCATION         with --check-graph-locations: each name's path and line in the graph lie in
                         one of the row's where entries (re-pin when either side changes)
  BAD-CHAIN              with a chain column: the status is not in --chain-allowed (default
                         on-chain,paper-only,dead; a published table passes on-chain,paper-only)
  CHAIN-MISMATCH         with a chain column: a row without a declaration has no chain value; on-chain
                         needs every project declaration in the closure; paper-only and dead need at
                         least one declaration in the graph, none in the closure, and, when the graph has
                         the decl_status table, that status for each (such rows are not reported as UNUSED)
  UNPROVED               a listed declaration has unproved = 1 in decl_status (it reaches sorry or a project
                         axiom: reachability from a paper-facing root is not proof)
  CHAIN-UNVERIFIABLE     a paper-only row when the graph has no decl_status table (paper-only and dead
                         cannot be told apart: run closure.py --paper-roots-file)
  BAD-SUPPORT / SUPPORT-MISMATCH
                         with a support column: the value is lean, audited or both (an empty value is
                         allowed only on a NONE row); lean and both name a declaration, audited names none,
                         SHARPER has support both; a lean or both row whose chain is paper-only or dead fails;
                         --require-support also fails a table without the column and a row without a value
                         (a NONE row is audited)

Graph database: SQLite, table --table (default nodes) with columns --name-col (name), --used-col
(used), and for --check-graph-locations --path-col (path) and --line-col (line). A name may occur in
several rows; it counts as used if any row has used = 1.

Output: one line per failure, then a summary such as
  "3 rows, 3 name references (2 distinct project names, 1 external); all 2 in the closure; ...".
Exit status: 0 all checks pass, 1 a check failed, 2 usage or input error.
"""
import argparse
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

DEFAULT_RELATIONS = "DIRECT,WEAKENING,COMPOSITION,CITED,SHARPER,NONE"
CHAIN_STATUSES = ("on-chain", "paper-only", "dead")
SUPPORTS = ("lean", "audited", "both")
DEFAULT_ENVS = ["theorem", "proposition", "lemma", "corollary", "definition"]
DISPLAY_ENVS = ["equation", "align", "gather", "multline", "flalign", "eqnarray", "alignat"]
COL_ALIASES = {
    "label": ["label", "manuscript label", "tex label"],
    "kind": ["kind", "type"],
    "names": ["lean declarations used=1", "lean declarations", "lean declaration", "lean names", "lean",
              "declarations", "names"],
    "relation": ["relation"],
    "where": ["file:line", "lean file:line", "lean module:line", "module:line", "where", "location", "locations",
              "file_line", "lines"],
    "chain": ["chain", "chain status"],
    "support": ["support", "claim support"],
}
PLACEHOLDERS = {"-", "\u2013", "\u2014", "n/a", "none", "\u2205"}
COMMENT = re.compile(r"(?<!\\)%.*")
IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def die(msg):
    print(f"check_correspondence: {msg}", file=sys.stderr)
    sys.exit(2)


def read_table(path, args):
    try:
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().split("\n")
    except (OSError, UnicodeDecodeError) as e:
        die(f"cannot read {path}: {e}")
    meta, i = {}, 0
    while i < len(lines) and (not lines[i].strip() or lines[i].lstrip().startswith("#")):
        m = re.match(r"^\s*#\s*([A-Za-z][\w .-]*?)\s*[:=]\s*(.+?)\s*$", lines[i])
        if m:
            meta[m.group(1).strip().lower()] = m.group(2)
        i += 1
    if i >= len(lines):
        die(f"{path}: no header row")
    header = [h.strip() for h in lines[i].split("\t")]
    lower = [h.lower() for h in header]
    cols = {}
    for key, aliases in COL_ALIASES.items():
        wanted = getattr(args, f"col_{key}")
        if wanted:
            if wanted.lower() not in lower:
                die(f"{path}: no column {wanted!r} (header: {header})")
            cols[key] = lower.index(wanted.lower())
        else:
            cols[key] = next((lower.index(a) for a in aliases if a in lower), None)
    for key in ("label", "names", "relation"):
        if cols[key] is None:
            die(f"{path}: cannot find the {key} column (header: {header}); use --col-{key}")
    rows = []
    for n in range(i + 1, len(lines)):
        line = lines[n]
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        cells = [c.strip() for c in line.split("\t")]
        rows.append((n + 1, cells))
    return meta, cols, rows


def split_names(cell, sep, external_tags):
    names, external, notes = [], [], []
    for raw in cell.split(sep):
        e = raw.strip().strip("`").strip()
        if not e or e.lower() in PLACEHOLDERS:
            continue
        if e.startswith("(") and e.endswith(")"):
            notes.append(e)
            continue
        m = re.match(r"^(\S+)\s*\(([^()]*)\)\s*$", e)
        if m:
            name, tag = m.group(1).strip("`"), m.group(2).strip()
            if tag.lower() in external_tags:
                external.append(name)
                continue
            e = name
        names.append(e)
    return names, external, notes


def parse_where(cell, sep):
    """Return [(path, first line, last line, commit in a link or None)]; (entry, None, None, None) if unparsable."""
    out = []
    for raw in cell.split(sep):
        e = raw.strip().strip("`<>")
        if not e:
            continue
        link_commit = None
        u = re.match(r"^https?://\S*?/blob/([0-9a-fA-F]{7,40})/(.+)$", e)
        if u:
            link_commit, e = u.group(1).lower(), u.group(2)
        m = re.match(r"^(.+?)#L(\d+)(?:-L(\d+))?$", e) or re.match(r"^(.+?):(\d+)(?:\s*[-\u2013]\s*L?(\d+))?$", e)
        if not m:
            out.append((e, None, None, link_commit))
            continue
        a = int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        path = m.group(1)[2:] if m.group(1).startswith("./") else m.group(1)
        if re.fullmatch(r"[A-Z][\w']*(\.[A-Z][\w']*)*", path):
            path = path.replace(".", "/") + ".lean"  # a module name such as Pkg.Sub.Mod
        out.append((path, a, b, link_commit))
    return out


def tex_labels(paths, envs_opt, displays):
    """Return (all labels, {label: (env, file:line)} for numbered statements, envs used)."""
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs.sort()
                files += [os.path.join(root, n) for n in sorted(names) if n.endswith(".tex")]
        elif os.path.isfile(p):
            files.append(p)
        else:
            die(f"no such TeX file or directory: {p}")
    texts = {}
    for f in files:
        try:
            with open(f, encoding="utf-8") as fh:
                texts[f] = "\n".join(COMMENT.sub("", l) for l in fh.read().split("\n"))
        except (OSError, UnicodeDecodeError) as e:
            die(f"cannot read {f}: {e}")
    if envs_opt == "auto":
        declared = set()
        for t in texts.values():
            declared.update(re.findall(r"\\newtheorem\s*\{([A-Za-z@]+)\}", t))
        envs = set(declared) if declared else set(DEFAULT_ENVS)
    else:
        envs = {e.strip() for e in envs_opt.split(",") if e.strip()}
    if displays:
        envs |= set(DISPLAY_ENVS)
    token = re.compile(r"\\(begin|end)\s*\{([A-Za-z@*]+)\}|\\label\s*\{([^}]*)\}")
    all_labels, statement_labels = set(), {}
    for f, t in texts.items():
        stack = []
        for m in token.finditer(t):
            if m.group(1) == "begin":
                stack.append(m.group(2))
            elif m.group(1) == "end":
                if m.group(2) in stack:
                    k = len(stack) - 1 - stack[::-1].index(m.group(2))
                    del stack[k:]
            else:
                lab = m.group(3).strip()
                all_labels.add(lab)
                if stack and stack[-1] in envs and lab not in statement_labels:
                    statement_labels[lab] = (stack[-1], f"{f}:{t.count(chr(10), 0, m.start()) + 1}")
    return all_labels, statement_labels, sorted(envs), len(files)


def lookup_used(db, table, name_col, used_col, used_value, names):
    for ident in (table, name_col, used_col):
        if not IDENT.match(ident):
            die(f"bad SQL identifier {ident!r}")
    try:
        con = sqlite3.connect(Path(db).resolve().as_uri() + "?mode=ro", uri=True)
    except sqlite3.Error as e:
        die(f"cannot open {db}: {e}")
    found = {}
    names = sorted(names)
    try:
        for k in range(0, len(names), 500):
            chunk = names[k:k + 500]
            q = (f'SELECT "{name_col}", MAX(CASE WHEN CAST("{used_col}" AS TEXT) = ? THEN 1 ELSE 0 END) '
                 f'FROM "{table}" WHERE "{name_col}" IN ({",".join("?" * len(chunk))}) GROUP BY "{name_col}"')
            for name, used in con.execute(q, [str(used_value)] + chunk):
                found[name] = bool(used)
    except sqlite3.Error as e:
        die(f"query on {db} failed ({e}); check --table, --name-col, --used-col")
    return con, found


def git_lines(repo, commit, path, cache):
    key = path
    if key not in cache:
        r = subprocess.run(["git", "-C", repo, "show", f"{commit}:{path}"], capture_output=True)
        cache[key] = None if r.returncode != 0 else r.stdout.count(b"\n") + (0 if r.stdout.endswith(b"\n") else 1)
    return cache[key]


def main():
    ap = argparse.ArgumentParser(
        description="Check a correspondence table (statement labels <-> Lean declarations) against a compiled "
                    "dependency graph (SQLite), the TeX labels and the pinned Lean commit.",
        epilog="Example:\n"
               "  check_correspondence.py correspondence.tsv --db graph.sqlite --tex manuscript/ \\\n"
               "      --commit 0a1b2c3 --lean-repo path/to/lean-source --chain-allowed on-chain,paper-only --tally",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tsv", metavar="TABLE.tsv", help="correspondence table (TSV)")
    ap.add_argument("--db", default=os.environ.get("ENSLOP_GRAPH_DB"),
                    help="SQLite dependency graph (default: $ENSLOP_GRAPH_DB)")
    ap.add_argument("--table", dest="graph_table", default="nodes", help="graph table (default nodes)")
    ap.add_argument("--name-col", default="name", help="declaration-name column (default name)")
    ap.add_argument("--used-col", default="used", help="closure flag column (default used)")
    ap.add_argument("--used-value", default="1", help="value of the closure flag for used declarations (default 1)")
    ap.add_argument("--path-col", default="path", help="source path column, for --check-graph-locations")
    ap.add_argument("--line-col", default="line", help="source line column, for --check-graph-locations")
    ap.add_argument("--tex", action="append", metavar="PATH", help="TeX file or directory to scan for \\label (repeatable)")
    ap.add_argument("--envs", default="auto", help="numbered statement environments: 'auto' (\\newtheorem) or a list")
    ap.add_argument("--displays", action="store_true", help="also require labelled displays in the table")
    ap.add_argument("--exclude-label", metavar="REGEX", help="TeX labels matching REGEX need no row")
    ap.add_argument("--relations", default=DEFAULT_RELATIONS, help=f"allowed relations (default {DEFAULT_RELATIONS})")
    ap.add_argument("--needs-names", default="DIRECT,WEAKENING,COMPOSITION,CITED,SHARPER",
                    help="relations whose rows must name a declaration "
                         "(default DIRECT,WEAKENING,COMPOSITION,CITED,SHARPER)")
    ap.add_argument("--chain-allowed", default=",".join(CHAIN_STATUSES),
                    help="allowed values of the chain column (default %(default)s; a published table: "
                         "on-chain,paper-only)")
    ap.add_argument("--require-support", action="store_true",
                    help="fail a table without a support column (routes LS: every claim has lean, audited or both)")
    ap.add_argument("--tally", action="store_true",
                    help="also print the count of rows per relation, per chain status and per support")
    ap.add_argument("--text-relations", default="NONE",
                    help="relations whose where entries point into the TeX, not the Lean (default NONE); "
                         "they are skipped by --lean-repo")
    ap.add_argument("--external-tags", default="Mathlib,core,Lean,Std,Batteries",
                    help="name tags marking declarations outside the project graph (default Mathlib,core,Lean,Std,Batteries)")
    ap.add_argument("--sep", default=";", help="separator inside the names and where cells (default ';')")
    ap.add_argument("--commit", help="expected pinned commit (prefix match against the table's '# commit:')")
    ap.add_argument("--pin-file", help="file whose first hexadecimal token is the pin, if the table has no '# commit:' line")
    ap.add_argument("--lean-repo", help="git checkout of the Lean source: check cited files and lines at the pin")
    ap.add_argument("--check-graph-locations", action="store_true",
                    help="require each name's graph path and line to lie in one of the row's where entries")
    ap.add_argument("--max-print", type=int, default=200, help="print at most this many failures (default 200)")
    for key in COL_ALIASES:
        ap.add_argument(f"--col-{key}", help=f"exact header of the {key} column")
    args = ap.parse_args()

    if not args.db:
        ap.error("--db is required (or set ENSLOP_GRAPH_DB)")
    if not os.path.isfile(args.db):
        die(f"no such database: {args.db}")
    if not os.path.isfile(args.tsv):
        die(f"no such table: {args.tsv}")
    relations = {r.strip().upper() for r in args.relations.split(",") if r.strip()}
    needs_names = {r.strip().upper() for r in args.needs_names.split(",") if r.strip()}
    text_relations = {r.strip().upper() for r in args.text_relations.split(",") if r.strip()}
    chain_allowed = {c.strip().lower() for c in args.chain_allowed.split(",") if c.strip()}
    external_tags = {t.strip().lower() for t in args.external_tags.split(",") if t.strip()}
    try:
        exclude = re.compile(args.exclude_label) if args.exclude_label else None
    except re.error as e:
        ap.error(f"bad --exclude-label: {e}")
    if args.lean_repo and not shutil.which("git"):
        die("--lean-repo needs git on the PATH")
    if args.lean_repo and not os.path.isdir(args.lean_repo):
        die(f"no such directory: {args.lean_repo}")

    meta, cols, rows = read_table(args.tsv, args)
    failures = []

    def fail(msg):
        failures.append(msg)

    # pin
    pin = meta.get("commit") or meta.get("pin") or meta.get("pinned commit")
    if not pin and args.pin_file:
        try:
            with open(args.pin_file, encoding="utf-8") as fh:
                m = re.search(r"\b[0-9a-fA-F]{7,40}\b", fh.read())
            pin = m.group(0) if m else None
        except OSError as e:
            die(f"cannot read {args.pin_file}: {e}")
    if not pin or not re.fullmatch(r"[0-9a-fA-F]{7,40}", pin.strip()):
        fail("NO-PIN the table records no pinned commit (add '# commit: <full hash>' above the header)")
        pin = None
    else:
        pin = pin.strip().lower()
        if args.commit and not (pin.startswith(args.commit.lower()) or args.commit.lower().startswith(pin)):
            fail(f"PIN-MISMATCH the table is pinned at {pin}, expected {args.commit}")

    # rows
    def cell(cells, key):
        c = cols.get(key)
        return cells[c] if c is not None and c < len(cells) else ""

    all_names, all_external, table_labels, row_names = set(), set(), {}, []
    references = 0
    has_chain = cols.get("chain") is not None
    has_support = cols.get("support") is not None
    if args.require_support and not has_support:
        fail("NO-SUPPORT the table has no support column (lean, audited or both for every claim)")
    chain_rows, tally_rel, tally_chain, tally_support = [], {}, {}, {}
    for lineno, cells in rows:
        label = cell(cells, "label")
        relation = cell(cells, "relation").upper()
        names, external, _ = split_names(cell(cells, "names"), args.sep, external_tags)
        tally_rel[relation or "(empty)"] = tally_rel.get(relation or "(empty)", 0) + 1
        if has_support:
            support = cell(cells, "support").strip().lower()
            support = "" if support in PLACEHOLDERS else support
            tally_support[support or "(empty)"] = tally_support.get(support or "(empty)", 0) + 1
            if support and support not in SUPPORTS:
                fail(f"BAD-SUPPORT {support!r} for {label} (line {lineno}); allowed: {', '.join(SUPPORTS)}")
            elif not support and (relation != "NONE" or args.require_support):
                fail(f"BAD-SUPPORT (empty) for {label} (line {lineno}): "
                     + ("every row needs a support value with --require-support (a NONE row is audited)"
                        if args.require_support else "only a NONE row may leave it empty"))
            elif support in ("lean", "both") and not (names or external):
                fail(f"SUPPORT-MISMATCH {label} (line {lineno}) has support {support} but lists no declaration")
            elif support == "audited" and (names or external):
                fail(f"SUPPORT-MISMATCH {label} (line {lineno}) is audited but lists a declaration "
                     f"(support both, if a formal part exists)")
            if relation == "SHARPER" and support != "both":
                fail(f"SUPPORT-MISMATCH {label} (line {lineno}) is SHARPER but its support is "
                     f"{support or '(empty)'}, not both")
        if has_chain:
            chain = cell(cells, "chain").strip().lower()
            chain = "" if chain in PLACEHOLDERS else chain
            tally_chain[chain or "(empty)"] = tally_chain.get(chain or "(empty)", 0) + 1
            if (chain or names or external) and chain not in chain_allowed:
                fail(f"BAD-CHAIN {chain or '(empty)'!r} for {label} (line {lineno}); allowed: "
                     f"{', '.join(sorted(chain_allowed))}")
            if has_support and support in ("lean", "both") and chain in ("paper-only", "dead"):
                fail(f"SUPPORT-MISMATCH {label} (line {lineno}) has support {support} but its chain is {chain}: "
                     f"lean and both need declarations on the chain of the main theorem")
            chain_rows.append((lineno, label, chain, names, external))
        where = parse_where(cell(cells, "where"), args.sep) if cols.get("where") is not None else []
        if not label:
            fail(f"NO-LABEL line {lineno}")
        table_labels.setdefault(label, lineno)
        if relation not in relations:
            fail(f"BAD-RELATION {relation or '(empty)'!r} for {label} (line {lineno})")
        if relation in needs_names and not names and not external:
            fail(f"NO-NAMES {label} (line {lineno}) has relation {relation} but names no declaration")
        all_names.update(names)
        all_external.update(external)
        references += len(names) + len(external)
        row_names.append((lineno, label, names, where if relation not in text_relations else []))

    con, found = lookup_used(args.db, args.graph_table, args.name_col, args.used_col, args.used_value, all_names)
    missing = sorted(n for n in all_names if n not in found)
    unused = sorted(n for n in all_names if n in found and not found[n])
    first_use = {}
    for lineno, label, names, _ in row_names:
        for n in names:
            first_use.setdefault(n, (label, lineno))
    decl_status, unproved = None, set()  # closure.py --paper-roots-file writes it; without it paper-only, dead look alike
    if con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='decl_status'").fetchone():
        has_unproved = any(r[1] == "unproved" for r in con.execute("PRAGMA table_info(decl_status)"))
        ds_rows = con.execute("SELECT name, status, " + ("unproved" if has_unproved else "0") + " FROM decl_status").fetchall()
        decl_status = {n: st for n, st, _ in ds_rows}
        unproved = {n for n, _, u in ds_rows if u}
    for n in sorted(all_names & unproved):
        fail(f"UNPROVED {n} ({first_use[n][0]}, line {first_use[n][1]}): reaches sorry or a project axiom "
             f"(decl_status.unproved); a row cannot cite it as proved")
    dead_ok = set(unused)  # unused names are reported unless every row naming them is a paper-only or dead row
    for lineno, label, chain, names, external in chain_rows:
        if chain not in ("dead", "paper-only"):
            dead_ok -= set(names)
        if not chain:
            continue
        if not (names or external):  # the chain describes declarations: a row without one has none
            fail(f"CHAIN-MISMATCH {label} (line {lineno}) is {chain} but lists no declaration")
            continue
        outside = [n for n in names if n in found and not found[n]]
        inside = [n for n in names if found.get(n)]
        if chain == "on-chain":
            if outside:
                fail(f"CHAIN-MISMATCH {label} (line {lineno}) is on-chain but lists a declaration outside the closure")
        elif not outside:
            fail(f"CHAIN-MISMATCH {label} (line {lineno}) is {chain} but lists no declaration outside the closure")
        elif inside:
            fail(f"CHAIN-MISMATCH {label} (line {lineno}) is {chain} but lists a declaration in the closure")
        elif decl_status is not None:
            for n in outside:
                if decl_status.get(n) != chain:
                    fail(f"CHAIN-MISMATCH {label} (line {lineno}) is {chain} but decl_status gives "
                         f"{decl_status.get(n, '(none)')} for {n}")
        elif chain == "paper-only":
            fail(f"CHAIN-UNVERIFIABLE {label} (line {lineno}): paper-only needs the decl_status table "
                 f"(closure.py --paper-roots-file)")
    for n in missing:
        fail(f"NOT-IN-GRAPH {n} ({first_use[n][0]}, line {first_use[n][1]})")
    for n in unused:
        if has_chain and n in dead_ok:
            continue
        fail(f"UNUSED {n} ({first_use[n][0]}, line {first_use[n][1]}): not in the closure (used != {args.used_value})")

    # graph locations
    if args.check_graph_locations:
        for ident in (args.path_col, args.line_col):
            if not IDENT.match(ident):
                die(f"bad SQL identifier {ident!r}")
        locs = {}
        try:
            names = sorted(all_names)
            for k in range(0, len(names), 500):
                chunk = names[k:k + 500]
                q = (f'SELECT "{args.name_col}", "{args.path_col}", "{args.line_col}" FROM "{args.graph_table}" '
                     f'WHERE "{args.name_col}" IN ({",".join("?" * len(chunk))})')
                for name, path, line in con.execute(q, chunk):
                    locs.setdefault(name, []).append((path, line))
        except sqlite3.Error as e:
            die(f"location query failed ({e}); check --path-col and --line-col")
        for lineno, label, names, where in row_names:
            for n in names:
                ok_any = False
                for path, line in locs.get(n, []):
                    try:
                        line = int(line)
                    except (TypeError, ValueError):
                        continue
                    if any(p == path and a is not None and a <= line <= b for p, a, b, _ in where):
                        ok_any = True
                if locs.get(n) and not ok_any:
                    gp, gl = locs[n][0]
                    fail(f"STALE-LOCATION {n} ({label}, line {lineno}): the graph has {gp}:{gl}, "
                         f"not in the row's where entries")
    con.close()

    # links pinned to another commit
    if pin:
        for lineno, label, _, where in row_names:
            for path, a, b, link_commit in where:
                if link_commit and not (link_commit.startswith(pin) or pin.startswith(link_commit)):
                    fail(f"PIN-MISMATCH link to {path} ({label}, line {lineno}) is pinned at {link_commit[:12]}, "
                         f"the table at {pin[:12]}")

    # Lean repository at the pin
    if args.lean_repo:
        if not pin:
            fail("BAD-LOCATION cannot check files and lines without a pinned commit")
        else:
            r = subprocess.run(["git", "-C", args.lean_repo, "cat-file", "-e", f"{pin}^{{commit}}"], capture_output=True)
            if r.returncode != 0:
                fail(f"BAD-LOCATION commit {pin} is not in {args.lean_repo}")
            else:
                cache = {}
                for lineno, label, _, where in row_names:
                    for path, a, b, _ in where:
                        if a is None:
                            fail(f"BAD-LOCATION {path!r} ({label}, line {lineno}) is not file:line")
                            continue
                        n = git_lines(args.lean_repo, pin, path, cache)
                        if n is None:
                            fail(f"BAD-LOCATION {path} ({label}, line {lineno}) does not exist at {pin[:12]}")
                        elif a < 1 or b > n or a > b:
                            fail(f"BAD-LOCATION {path}:{a}-{b} ({label}, line {lineno}) outside the file ({n} lines)")

    # TeX labels
    covered = None
    if args.tex:
        all_labels, statement_labels, envs, nfiles = tex_labels(args.tex, args.envs, args.displays)
        for label, lineno in sorted(table_labels.items(), key=lambda x: x[1]):
            if label and label not in all_labels:
                fail(f"LABEL-NOT-IN-TEX {label} (line {lineno})")
        needed = {k: v for k, v in statement_labels.items() if not (exclude and exclude.search(k))}
        for label, (env, where) in sorted(needed.items(), key=lambda x: x[1][1]):
            if label not in table_labels:
                fail(f"NOT-IN-TABLE {label} ({env}, {where})")
        covered = (len([k for k in needed if k in table_labels]), len(needed), envs, nfiles)

    for f in failures[:args.max_print]:
        print(f)
    if len(failures) > args.max_print:
        print(f"... and {len(failures) - args.max_print} more")
    bad_names = len(missing) + len(unused)
    if args.tally:
        print("relations: " + ", ".join(f"{k} {v}" for k, v in sorted(tally_rel.items())))
        if has_chain:
            print("chain: " + ", ".join(f"{k} {v}" for k, v in sorted(tally_chain.items())))
        if has_support:
            print("support: " + ", ".join(f"{k} {v}" for k, v in sorted(tally_support.items())))
    parts = [f"{len(rows)} rows, {references} name references ({len(all_names)} distinct project names, "
             f"{len(all_external)} external)"]
    parts.append(f"all {len(all_names)} in the closure" if not bad_names else
                 f"{len(missing)} not in the graph, {len(unused)} not in the closure")
    if covered:
        parts.append(f"{covered[0]} of {covered[1]} statement labels covered ({', '.join(covered[2])}; {covered[3]} TeX files)")
    else:
        parts.append("TeX not checked")
    parts.append(f"pin {pin[:12]}" if pin else "no pin")
    print("check_correspondence: " + "; ".join(parts) + f"; {len(failures)} failure(s) -> " + ("FAILED" if failures else "ok"))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
