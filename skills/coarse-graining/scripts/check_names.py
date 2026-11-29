#!/usr/bin/env python3
"""Check that every Lean name cited in Markdown notes is a declaration of the graph on the chain, or marked DEAD.

Usage:
  check_names.py NOTE.md [NOTE.md ...] --db graph.sqlite [--marker DEAD] [--any-name]

A cited name is a backticked token that contains a dot (a Lean name such as `Foo.bar_lemma`; `--any-name` also takes
undotted tokens that are node names). Each is looked up in `nodes` of a graph built by lean-dependency-graph:
  - not a node: reported as UNKNOWN (a misspelling, a library name or a private name; check by hand);
  - a node with used = 0: reported as UNUSED unless the marker (default DEAD) appears on the same line;
  - a node with used = 1: fine.
Names are matched exactly, then by their last components when the note writes only a suffix (reported as SUFFIX
when that matches several nodes; it never counts as resolved then). The marker is read per line, not per name: a
line that marks one name DEAD excuses every unused name on it.

Assumes: notes cite declarations in backticks; the graph holds the closure flags (`closure.py` ran). Does not
check: that a citation supports its sentence, that a link points to the right lines, or names outside backticks.

Exit codes: 0 all citations resolve, 1 some do not, 2 usage or input error.

Example:
  check_names.py notes/*.md --db graph.sqlite
"""
import argparse
import re
import sqlite3
import sys

TOKEN = re.compile(r'`([^`\n]+)`')
NAME = re.compile(r"[A-Za-z_À-ɏͰ-Ͽ][\w.'À-ɏͰ-Ͽ₀-₉]*")


def main():
    ap = argparse.ArgumentParser(
        description='Check that the Lean names cited in notes are on the chain (used = 1) or marked DEAD.',
        epilog='example:\n  check_names.py notes/*.md --db graph.sqlite',
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='+', help='Markdown notes')
    ap.add_argument('--db', required=True, help='SQLite graph (lean-dependency-graph schema, closure marked)')
    ap.add_argument('--marker', default='DEAD', help='word that marks a cited name as deliberately off the chain')
    ap.add_argument('--any-name', action='store_true', help='also check undotted backticked tokens that are node names')
    a = ap.parse_args()
    try:
        con = sqlite3.connect(f'file:{a.db}?mode=ro', uri=True)
        used = {n: u for n, u in con.execute('SELECT name, used FROM nodes')}
    except sqlite3.Error as e:
        print(f'check_names.py: {e}', file=sys.stderr)
        return 2
    if not any(used.values()):
        print('check_names.py: no declaration has used = 1: run closure.py first', file=sys.stderr)
        return 2
    suffixes = {}
    for n in used:
        parts = n.split('.')
        for i in range(1, len(parts)):
            suffixes.setdefault('.'.join(parts[i:]), []).append(n)
    problems, cited = [], 0
    for path in a.files:
        try:
            lines = open(path, encoding='utf-8').read().split('\n')
        except OSError as e:
            print(f'check_names.py: {e}', file=sys.stderr)
            return 2
        for no, line in enumerate(lines, 1):
            marked = a.marker in line
            for tok in TOKEN.findall(line):
                tok = tok.strip()
                if not NAME.fullmatch(tok) or not (('.' in tok) or (a.any_name and tok in used)):
                    continue
                tok = tok.rstrip('.')
                cited += 1
                if tok in used:
                    hit = tok
                elif len(suffixes.get(tok, [])) == 1:
                    hit = suffixes[tok][0]
                elif tok in suffixes:
                    problems.append(f'{path}:{no}: SUFFIX {tok} matches {len(suffixes[tok])} declarations')
                    continue
                else:
                    problems.append(f'{path}:{no}: UNKNOWN {tok}')
                    continue
                if not used[hit] and not marked:
                    problems.append(f'{path}:{no}: UNUSED {tok} (used = 0; cite a used declaration or mark it {a.marker})')
    for p in problems:
        print(p)
    print(f'check_names: {cited} citations in {len(a.files)} file(s), {len(problems)} problem(s)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
