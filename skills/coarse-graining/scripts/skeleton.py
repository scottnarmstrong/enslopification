#!/usr/bin/env python3
"""Route LS: the skeleton of the proof from the Lean closure, with paper labels as annotations.

Usage:
  skeleton.py --db graph.sqlite --nodes skeleton-nodes-in.tsv --out-dir DIR [--paper-edges paper-citations.tsv]

--nodes is a TSV with a column `declaration` (a chain declaration: used = 1) and optionally `label` (the paper
statement matched to it; several labels may name one declaration, one label per row). The nodes are the chain
declarations matched to paper statements plus the unmatched declarations the chain needs; choosing them is
your decision, not the script's.

The script contracts the closure edges (src uses dst, both used) to the chosen nodes: there is an edge a -> b when
a reaches b through references whose intermediate declarations are not chosen nodes. Strongly connected groups
(small cycles of the graph) are condensed. Heights count dependency levels: a node that uses no other node has
height 0, otherwise 1 + the largest height of what it uses; members of one group share a height. The contracted
edges are then transitively reduced (edges inside a group are kept).

Outputs in --out-dir:
  skeleton-nodes.tsv   declaration, labels (joined by ;), height, group
  skeleton-edges.tsv   src, dst, reduced (1 if the edge survives the transitive reduction), same_group
  comparison.tsv       only with --paper-edges: citing declaration, cited declaration, status
                       (both | lean-only | paper-only), compared on the closure edges contracted to the matched
                       (labelled) nodes alone, before reduction
--paper-edges is a TSV `citing` `cited` of paper labels (a proof of `citing` cites `cited`); labels are mapped to
nodes through --nodes, and a label that is not matched to a node is reported, not dropped silently. Two labels that
name one declaration collapse to one node; an edge from a node to itself is ignored. Order the notes and the
sections by height, bottom up; show the author the three counts of the comparison.

Assumes: a graph from build_graph_db.py with the closure marked (closure.py). Does not check: that a match of a paper
statement to a declaration is right, that a contracted edge is a mathematical prerequisite (a code reference can be a
shared definition), or that the reduction is the argument's real structure. Cost: one search per node over the
closure; fine for thousands of nodes.

Exit codes: 0 ok, 1 a chosen node is not on the chain, 2 usage or input error.
"""
import argparse
import collections
import csv
import os
import sqlite3
import sys


def die(msg, code=2):
    print(f'skeleton.py: {msg}', file=sys.stderr)
    sys.exit(code)


def read_tsv(path):
    csv.field_size_limit(10 ** 9)
    try:
        with open(path, encoding='utf-8', newline='') as f:
            return list(csv.DictReader(f, delimiter='\t'))
    except OSError as e:
        die(str(e))


def sccs(nodes, succ):
    """Iterative Tarjan: returns {node: component index}, components numbered in reverse topological order."""
    index, low, on, stack, comp, counter, ncomp = {}, {}, set(), [], {}, 0, 0
    for root in nodes:
        if root in index:
            continue
        work = [(root, iter(succ.get(root, ())))]
        index[root] = low[root] = counter
        counter += 1
        stack.append(root)
        on.add(root)
        while work:
            v, it = work[-1]
            advanced = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = counter
                    counter += 1
                    stack.append(w)
                    on.add(w)
                    work.append((w, iter(succ.get(w, ()))))
                    advanced = True
                    break
                if w in on:
                    low[v] = min(low[v], index[w])
            if advanced:
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                while True:
                    w = stack.pop()
                    on.discard(w)
                    comp[w] = ncomp
                    if w == v:
                        break
                ncomp += 1
    return comp, ncomp


def main():
    ap = argparse.ArgumentParser(
        description='Contract the closure of a Lean development to chosen nodes: edges, heights, transitive '
                    'reduction, and a comparison with the citations of a paper (route LS).',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='example:\n  skeleton.py --db graph.sqlite --nodes matched.tsv --paper-edges citations.tsv --out-dir skeleton\n'
               'Campaign B: 337 matched + 36 unmatched = 373 nodes, 1,246 reduced edges, height 18; between the matched '
               'statements 125 citations in the paper against 822 Lean dependencies, 60 in both.')
    ap.add_argument('--db', required=True, help='SQLite graph (lean-dependency-graph schema, closure marked); read-only')
    ap.add_argument('--nodes', required=True, help='TSV: declaration[, label]')
    ap.add_argument('--paper-edges', help='TSV: citing, cited (paper labels)')
    ap.add_argument('--out-dir', required=True, help='directory for the outputs')
    ap.add_argument('--name-col', default='declaration')
    ap.add_argument('--label-col', default='label')
    a = ap.parse_args()

    try:
        con = sqlite3.connect(f'file:{a.db}?mode=ro', uri=True)
        used = {n: u for n, u in con.execute('SELECT name, used FROM nodes')}
        edges = [(s, d) for s, d in con.execute('SELECT src, dst FROM edges')]
    except sqlite3.Error as e:
        die(str(e))
    rows = read_tsv(a.nodes)
    if not rows or a.name_col not in rows[0]:
        die(f'{a.nodes} needs a column {a.name_col}')
    labels = collections.defaultdict(list)
    label_node = {}
    chosen = []
    for r in rows:
        n = r[a.name_col].strip()
        if not n:
            continue
        if n not in used:
            die(f'{n} is not a declaration of the graph')
        if n not in labels:
            chosen.append(n)
        lab = (r.get(a.label_col) or '').strip()
        labels[n]
        if lab:
            labels[n].append(lab)
            label_node[lab] = n
    off = [n for n in chosen if not used[n]]
    if off:
        print(f'skeleton.py: {len(off)} chosen nodes are not on the chain (used = 0): {", ".join(off[:10])}',
              file=sys.stderr)
        return 1
    succ = collections.defaultdict(list)
    for s, d in edges:
        if used.get(s) and used.get(d):
            succ[s].append(d)

    def contract(nodes):
        """a -> b if a reaches b through references whose intermediate declarations are not in `nodes`."""
        keep, out = set(nodes), {}
        for start in nodes:
            seen, stack, found = {start}, list(succ.get(start, ())), set()
            while stack:
                x = stack.pop()
                if x in seen:
                    continue
                seen.add(x)
                if x in keep:
                    found.add(x)
                    continue
                stack.extend(succ.get(x, ()))
            out[start] = found
        return out

    contracted = contract(chosen)

    comp, ncomp = sccs(chosen, contracted)
    members = collections.defaultdict(list)
    for n in chosen:
        members[comp[n]].append(n)
    # Tarjan numbers components in reverse topological order: a component only uses components with smaller numbers
    height = {}
    csucc = collections.defaultdict(set)
    for n in chosen:
        for m in contracted[n]:
            if comp[m] != comp[n]:
                csucc[comp[n]].add(comp[m])
    for c in range(ncomp):
        height[c] = 1 + max((height[d] for d in csucc[c]), default=-1)
    reach = {}
    for c in range(ncomp):
        r = 0
        for d in csucc[c]:
            r |= (1 << d) | reach[d]
        reach[c] = r
    def redundant(c, d):
        return any(e != d and (reach[e] >> d) & 1 for e in csucc[c])

    os.makedirs(a.out_dir, exist_ok=True)
    with open(os.path.join(a.out_dir, 'skeleton-nodes.tsv'), 'w', encoding='utf-8') as f:
        f.write('declaration\tlabels\theight\tgroup\n')
        for n in sorted(chosen, key=lambda n: (height[comp[n]], n)):
            f.write(f'{n}\t{";".join(labels[n])}\t{height[comp[n]]}\t{comp[n] if len(members[comp[n]]) > 1 else ""}\n')
    kept = total = 0
    with open(os.path.join(a.out_dir, 'skeleton-edges.tsv'), 'w', encoding='utf-8') as f:
        f.write('src\tdst\treduced\tsame_group\n')
        for n in sorted(chosen):
            for m in sorted(contracted[n]):
                total += 1
                same = comp[n] == comp[m]
                keep = same or not redundant(comp[n], comp[m])
                kept += keep
                f.write(f'{n}\t{m}\t{int(keep)}\t{int(same)}\n')
    cyc = sum(1 for c in members.values() if len(c) > 1)
    print(f'skeleton: {len(chosen)} nodes ({sum(1 for n in chosen if labels[n])} matched), {total} contracted edges, '
          f'{kept} after transitive reduction, height {max(height.values(), default=0)}, '
          f'{cyc} group(s) of mutually dependent nodes')
    if a.paper_edges:
        prow = read_tsv(a.paper_edges)
        if not prow or len(prow[0]) < 2:
            die(f'{a.paper_edges} needs two columns: citing, cited')
        c1, c2 = list(prow[0])[:2]
        paper, unmatched = set(), set()
        for r in prow:
            x, y = r[c1].strip(), r[c2].strip()
            if x not in label_node or y not in label_node:
                unmatched.update(l for l in (x, y) if l not in label_node)
                continue
            if label_node[x] != label_node[y]:
                paper.add((label_node[x], label_node[y]))
        matched = [n for n in chosen if labels[n]]
        lean_c = contract(matched)      # contracted to the matched statements only, as the paper's citations are
        lean = {(n, m) for n in matched for m in lean_c[n]}
        both, lean_only, paper_only = lean & paper, lean - paper, paper - lean
        with open(os.path.join(a.out_dir, 'comparison.tsv'), 'w', encoding='utf-8') as f:
            f.write('citing\tcited\tstatus\n')
            for status, s in (('both', both), ('lean-only', lean_only), ('paper-only', paper_only)):
                for x, y in sorted(s):
                    f.write(f'{x}\t{y}\t{status}\n')
        print(f'comparison (between matched statements): paper citations {len(paper)}, Lean dependencies {len(lean)}; '
              f'in both {len(both)}, Lean only {len(lean_only)}, paper only {len(paper_only)}'
              + (f'; labels without a node: {len(unmatched)}' if unmatched else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
