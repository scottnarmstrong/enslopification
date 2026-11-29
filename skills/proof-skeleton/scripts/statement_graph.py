#!/usr/bin/env python3
"""statement_graph.py: measure the statement-level structure of a proof from readers' edge tables.

Usage:
  statement_graph.py EDGES.tsv [EDGES2.tsv ...] [--sections MAP.tsv] [--section-regex REGEX]
                     [--numbered REGEX] [--kinds cites,uses-unnumbered,...] [--fail-on-cycle] [--fail-on-unplaced]
                     [--top N]

Each edge file is a TSV with the header `source  target  kind  location` (extra columns are ignored); one row is
one use of `target` in the proof of `source`. Several files (tex_refs.py output and readers' tables) are merged, and
a dependency given by several rows counts once in
the topology, and once per distinct kind in the breakdown by kind. Section membership comes from a TSV `label  section` (every label in
it also counts as a node, cited or not), from a regex whose first group extracts the section from a label (for
example '^([^:]+):L\\d+$' for unnumbered claims named '<file>:L<line>'), or from both: the map first, then the regex.

Prints: the number of distinct nodes and edges by kind; how many nodes are numbered statements (labels matching
--numbered) against all nodes; the section cross-citation matrix; strongly connected components of the section
graph (cycles between sections); the sections that cite most other sections and are cited by most. Exit codes:
0 ok, 1 a cycle exists and --fail-on-cycle was given, or a node other than an `external` target has no section and
--fail-on-unplaced was given, 2 usage or input error.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict


def read_edges(paths):
    edges = []
    for p in paths:
        with open(p, newline='') as fh:
            rows = list(csv.reader(fh, delimiter='\t'))
        if not rows:
            continue
        head = [h.strip().lower() for h in rows[0]]
        if 'source' not in head or 'target' not in head:
            sys.exit(f'{p}: header must contain source and target')
        i_s, i_t = head.index('source'), head.index('target')
        i_k = head.index('kind') if 'kind' in head else None
        for r in rows[1:]:
            if len(r) <= max(i_s, i_t) or not r[i_s].strip() or r[i_s].startswith('#'):
                continue
            kind = r[i_k].strip() if i_k is not None and len(r) > i_k else 'cites'
            edges.append((r[i_s].strip(), r[i_t].strip(), kind or 'cites'))
    return edges


def natural(x):
    """Sort key: '2' before '10', '02-a' before '11b-b' before '11-c' as numbers then text."""
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', x)]


def tarjan(nodes, adj):
    index, low, on, stack, out, counter = {}, {}, set(), [], [], [0]
    sys.setrecursionlimit(max(10000, 4 * len(nodes)))

    def visit(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on.add(v)
        for w in adj.get(v, ()):
            if w not in index:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on.discard(w)
                comp.append(w)
                if w == v:
                    break
            out.append(sorted(comp))

    for v in sorted(nodes):
        if v not in index:
            visit(v)
    return out


def main():
    ap = argparse.ArgumentParser(
        description='Measure numbered statements against dependency nodes, and find cycles between sections.',
        epilog="Example: statement_graph.py map/*.edges.tsv --section-regex '^(\\d+)[.:]' --numbered '^\\d+\\.\\d+$'")
    ap.add_argument('edges', nargs='+')
    ap.add_argument('--sections', help='TSV: label <tab> section')
    ap.add_argument('--section-regex', help='regex whose first group is the section of a label')
    ap.add_argument('--numbered', help='regex matching labels of numbered statements')
    ap.add_argument('--kinds', help='comma-separated edge kinds to keep (default: all)')
    ap.add_argument('--fail-on-cycle', action='store_true')
    ap.add_argument('--fail-on-unplaced', action='store_true')
    ap.add_argument('--top', type=int, default=5)
    a = ap.parse_args()
    if not a.sections and not a.section_regex:
        ap.error('give --sections, --section-regex or both')

    try:
        edges = read_edges(a.edges)
    except OSError as e:
        print(f'error: {e}', file=sys.stderr)
        return 2
    if a.kinds:
        keep = {k.strip() for k in a.kinds.split(',')}
        edges = [e for e in edges if e[2] in keep]
    if not edges:
        print('error: no edges read', file=sys.stderr)
        return 2
    rows = len(edges)
    kinds = defaultdict(int)
    for k in {(e[0], e[1], e[2]) for e in edges}:
        kinds[k[2]] += 1
    seen, unique = set(), []
    for e in edges:
        if (e[0], e[1]) not in seen:
            seen.add((e[0], e[1]))
            unique.append(e)
    edges = unique

    sec = {}
    if a.sections:
        try:
            with open(a.sections, newline='') as fh:
                for r in csv.reader(fh, delimiter='\t'):
                    if len(r) >= 2 and r[0].strip() and not r[0].startswith('#') and r[0].strip() != 'label':
                        sec[r[0].strip()] = r[1].strip()
        except OSError as e:
            print(f'error: {e}', file=sys.stderr)
            return 2
    rx = re.compile(a.section_regex) if a.section_regex else None

    def section_of(lab):
        if lab in sec:
            return sec[lab]
        m = rx.search(lab) if rx else None
        return m.group(1) if m else None

    nodes = {s for s, _, _ in edges} | {t for _, t, _ in edges} | set(sec)
    print(f'nodes: {len(nodes)}   edges: {len(edges)} ({rows} rows)   by kind: ' +
          ', '.join(f'{k}={n}' for k, n in sorted(kinds.items())))
    if a.numbered:
        rn = re.compile(a.numbered)
        nn = sum(1 for v in nodes if rn.search(v))
        print(f'numbered statements: {nn} of {len(nodes)} nodes ({100 * nn / len(nodes):.0f}%)')

    external = {t for _, t, k in edges if k == 'external'}
    unplaced = sorted(v for v in nodes if section_of(v) is None and v not in external)
    if unplaced:
        print(f'nodes without a section: {len(unplaced)} (first: {", ".join(unplaced[:5])})')
    mat = defaultdict(int)
    for s, t, _ in edges:
        a_s, a_t = section_of(s), section_of(t)
        if a_s and a_t and a_s != a_t:
            mat[(a_s, a_t)] += 1
    secs = sorted({x for pair in mat for x in pair} | {section_of(v) for v in nodes if section_of(v)},
                  key=natural)
    print('\ncross-citation matrix (row cites column):')
    print('\t' + '\t'.join(secs))
    for r in secs:
        print(r + '\t' + '\t'.join(str(mat.get((r, c), '')) for c in secs))

    adj = defaultdict(set)
    for (r, c) in mat:
        adj[r].add(c)
    comps = [c for c in tarjan(set(secs), adj) if len(c) > 1]
    print('\ncycles between sections (strongly connected components):')
    print('\n'.join('  ' + ' <-> '.join(sorted(c, key=natural)) for c in comps) if comps else '  none')

    cites = {r: len(adj[r]) for r in secs}
    cited = defaultdict(int)
    for (r, c) in mat:
        cited[c] += 1
    print(f'\nmost-citing sections: ' + ', '.join(f'{s} ({n})' for s, n in
                                             sorted(cites.items(), key=lambda x: -x[1])[:a.top]))
    print(f'most-cited sections: ' + ', '.join(f'{s} ({n})' for s, n in
                                            sorted(cited.items(), key=lambda x: -x[1])[:a.top]))
    print(f'\nsummary: {len(nodes)} nodes, {len(edges)} edges, {len(secs)} sections, {len(comps)} cycle(s)')
    return 1 if (comps and a.fail_on_cycle) or (unplaced and a.fail_on_unplaced) else 0


if __name__ == '__main__':
    sys.exit(main())
