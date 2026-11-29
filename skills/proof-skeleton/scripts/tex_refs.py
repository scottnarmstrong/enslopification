#!/usr/bin/env python3
"""tex_refs.py: extract the numbered layer of a LaTeX proof (labels and references) as an edge table.

Usage:
  tex_refs.py FILE.tex [FILE2.tex ...] [--edges EDGES.tsv] [--sections MAP.tsv] [--envs theorem,lemma,...]

Each file is one section (its name without .tex is the section name); give the sections in reading order. A
reference belongs to the statement whose environment or proof it occurs in: the last label defined inside one of the
statement environments (--envs) of the same file, until the next \\end{proof}. References outside every statement and
proof belong to the node `<section>:prose`. Labels of equations and other environments are targets only. Nodes are
the source's own labels, so readers' edge tables join on them when they name labelled items by their label and
unnumbered claims `<section>:L<line>` (placed by `statement_graph.py --section-regex '^([^:]+):L\\d+$'`).
Comments are dropped. Recognized references: \\ref,
\\eqref, \\cref, \\Cref, \\autoref, \\labelcref, with comma-separated lists.

Writes the edges as a TSV `source  target  kind  location` (kind `cites`, location `file:line`; default stdout) and,
with --sections, a TSV `label  section` for every label and `<section>:prose` node, ready for
`statement_graph.py EDGES.tsv --sections MAP.tsv`. Reports on stderr references to labels that no file defines, and
labels defined twice. This is the numbered layer only: the unnumbered steps come from the readers' edge tables.
Exit codes: 0 ok, 2 usage or input error.
"""
import argparse
import csv
import os
import re
import sys

DEFAULT_ENVS = ('theorem,lemma,proposition,corollary,definition,claim,conjecture,hypothesis,assumption,'
                'remark,example,step')
BEGIN = re.compile(r'\\begin\{([A-Za-z*]+)\}')
END_PROOF = re.compile(r'\\end\{proof\}')
LABEL = re.compile(r'\\label\{([^}]+)\}')
REF = re.compile(r'\\(?:eq|c|C|auto|labelc)?ref\{([^}]+)\}')


def strip_comment(line):
    return re.sub(r'(?<!\\)%.*', '', line)


def main():
    ap = argparse.ArgumentParser(description='Labels and references of LaTeX sections as an edge table.')
    ap.add_argument('files', nargs='+')
    ap.add_argument('--edges', help='output TSV of edges (default stdout)')
    ap.add_argument('--sections', help='output TSV label <tab> section')
    ap.add_argument('--envs', default=DEFAULT_ENVS, help='statement environments (comma-separated, star optional)')
    a = ap.parse_args()
    envs = {e.strip().rstrip('*') for e in a.envs.split(',') if e.strip()}
    edges, where, dup = [], {}, []
    for path in a.files:
        if not os.path.isfile(path):
            sys.exit(f'tex_refs: no such file {path}')
        sec = os.path.splitext(os.path.basename(path))[0]
        prose = f'{sec}:prose'
        where.setdefault(prose, sec)
        current, in_statement = prose, False
        with open(path, encoding='utf-8', errors='replace') as fh:
            for n, raw in enumerate(fh, 1):
                line = strip_comment(raw)
                for m in BEGIN.finditer(line):
                    if m.group(1).rstrip('*') in envs:
                        in_statement = True
                for m in LABEL.finditer(line):
                    lab = m.group(1).strip()
                    if lab in where and lab != prose:
                        dup.append(f'{lab} ({path}:{n})')
                    where[lab] = sec
                    if in_statement:
                        current, in_statement = lab, False
                end = END_PROOF.search(line)
                for m in REF.finditer(line):
                    owner = prose if end and m.start() > end.start() else current
                    for t in m.group(1).split(','):
                        if t.strip():
                            edges.append((owner, t.strip(), 'cites', f'{os.path.basename(path)}:{n}'))
                if end:
                    current = prose
    out = open(a.edges, 'w', newline='') if a.edges else sys.stdout
    w = csv.writer(out, delimiter='\t', lineterminator='\n')
    w.writerow(['source', 'target', 'kind', 'location'])
    w.writerows(edges)
    if a.edges:
        out.close()
    if a.sections:
        with open(a.sections, 'w', newline='') as fh:
            s = csv.writer(fh, delimiter='\t', lineterminator='\n')
            s.writerow(['label', 'section'])
            s.writerows(sorted(where.items()))
    undefined = sorted({t for _, t, _, _ in edges if t not in where})
    if undefined:
        print(f'tex_refs: {len(undefined)} referenced label(s) defined in no file: ' + ', '.join(undefined[:10]),
              file=sys.stderr)
    if dup:
        print(f'tex_refs: {len(dup)} label(s) defined twice: ' + ', '.join(dup[:10]), file=sys.stderr)
    print(f'tex_refs: {len(edges)} references, {len(where)} labels in {len(a.files)} file(s)', file=sys.stderr)


if __name__ == '__main__':
    main()
