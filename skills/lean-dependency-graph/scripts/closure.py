#!/usr/bin/env python3
"""Mark the closure of the headline roots in the declaration graph (nodes.used = 1), or list a statement closure.

The closure is the union of everything reachable from the roots along `edges` (src uses dst), roots included.
With several roots it is the union of their closures, counted once: do not add the sizes of separate
closures. The roots are recorded in the `roots` table and in `meta` (count, SHA-256 of the sorted list).

Checks: every root must be a node (exit 2 otherwise); a declaration of the set that relies on `sorryAx`
(nodes.sorry = 1; in a statement closure, a definition whose body does), or a project `axiom` (not in a statement
closure), makes the run fail with exit 1 after writing, so that it cannot be overlooked. The output names the
roots (up to 20; the roots table has them all).

--statement-closure lists what is needed to *state* the roots, and never writes the database: from every
declaration reached it follows the statement references (edges with part statement or both), and from a
definition (kinds given by --definition-kinds: def, abbrev, opaque, instance, field, structure, inductive, ctor)
also its proof references, which for a definition are its body; a structure or inductive type also brings its
constructors (nodes whose parent is the type). A theorem reached this way contributes its statement only.
`--parts statement,both` is not the statement closure: it follows only statement references from every node, so a
definition used only inside another definition's body is missed (theorem -> Def -> Inner omits Inner).

--paper-roots-file F computes a second closure from the declarations of a paper-facing layer (modules that restate
a paper's results), after the chain closure has been marked. It writes the table `decl_status` (name, status):
`chain` (used = 1), `paper-only` (reached from the paper roots only) or `dead` (reached from neither), and
`unproved` (1 if the declaration reaches one that relies on `sorryAx` or is an `axiom` node). Reachability from
the paper roots is not proof: a paper root with unproved = 1 is named and the run exits 1 after writing. The
run names the roots it used. It leaves `used` alone; marking the chain closure again drops the table, which
would be stale. It assumes the paper roots are nodes and that the chain closure is already marked; it does not
match paper statements to declarations, and it sees only axioms the project declares (a library axiom beyond
the standard three is not a node).

Usage:
  closure.py --db graph.sqlite --roots-file headlines.txt [--export used.txt]
  closure.py --db graph.sqlite Pkg.Main.theorem --dry-run             (print the size, write nothing)
  closure.py --db graph.sqlite --why Some.Declaration                 (a chain from a root to it)
  closure.py --db graph.sqlite --statement-closure --export statement-closure.txt   (roots from the roots table)
  closure.py --db graph.sqlite --paper-roots-file facade-roots.txt    (status of every declaration)
"""
import argparse
import collections
import datetime
import hashlib
import sqlite3
import sys

ALL_PARTS = ('statement', 'proof', 'both')
DEFINITION_KINDS = 'def,abbrev,opaque,instance,field,structure,inductive,ctor'


def die(msg):
    print(f'closure.py: {msg}', file=sys.stderr)
    sys.exit(2)


def read_roots(path):
    out = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.split('#', 1)[0].strip()
            if line:
                out.append(line.split()[0])
    return out


def name_roots(roots, limit=20):
    """The root names for a one-line report, so that a closure from several headline roots says which."""
    shown = ', '.join(roots[:limit])
    return shown + (f', ... (+{len(roots) - limit} more)' if len(roots) > limit else '')


def unproved_set(con, names):
    """Declarations that rely on sorryAx or are axioms, and everything that reaches one of them."""
    bad = {n for n, k, so in con.execute('SELECT name, kind, sorry FROM nodes') if so or k == 'axiom'}
    pred = collections.defaultdict(list)
    for s, d in con.execute('SELECT src, dst FROM edges'):
        pred[d].append(s)
    tainted, queue = set(bad), collections.deque(bad)
    while queue:
        for y in pred.get(queue.popleft(), ()):
            if y not in tainted and y in names:
                tainted.add(y)
                queue.append(y)
    return bad, tainted


def paper_layer(con, a):
    """Second closure from the paper-facing roots; status of every declaration in `decl_status`."""
    names = {r[0]: r[1] for r in con.execute('SELECT name, kind FROM nodes')}
    chain = {r[0] for r in con.execute('SELECT name FROM nodes WHERE used = 1')}
    if not chain:
        die('no chain closure is marked (used = 1): run closure.py with the headline roots first')
    roots = sorted(set(read_roots(a.paper_roots_file)))
    if not roots:
        die(f'no names in {a.paper_roots_file}')
    missing = [r for r in roots if r not in names]
    if missing:
        die(f'{len(missing)} paper roots are not nodes of the graph: {", ".join(missing[:10])}')
    succ = collections.defaultdict(list)
    for s, d in con.execute('SELECT src, dst FROM edges'):
        succ[s].append(d)
    seen, queue = set(roots), collections.deque(roots)
    while queue:
        for y in succ.get(queue.popleft(), ()):
            if y not in seen and y in names:
                seen.add(y)
                queue.append(y)
    status = {n: 'chain' if n in chain else 'paper-only' if n in seen else 'dead' for n in names}
    bad, tainted = unproved_set(con, names)
    count = collections.Counter(status.values())
    root_count = collections.Counter(status[r] for r in roots)
    digest = hashlib.sha256('\n'.join(roots).encode()).hexdigest()
    print(f'paper roots: {len(roots)} (sha256 {digest[:16]}...): '
          + ', '.join(f'{k} {v}' for k, v in sorted(root_count.items())))
    print('roots used: paper ' + name_roots(roots) + '; chain '
          + (name_roots([r[0] for r in con.execute('SELECT name FROM roots ORDER BY name')]) or '(none recorded)'))
    print('paper closure: %d declarations (distinct names); chain closure: %d' % (len(seen), len(chain)))
    print('status of every declaration: ' + ', '.join(f'{k} {count[k]}' for k in ('chain', 'paper-only', 'dead')))
    if not a.dry_run:
        con.execute('DROP TABLE IF EXISTS decl_status')
        con.execute('CREATE TABLE decl_status(name TEXT PRIMARY KEY, status TEXT, unproved INTEGER)')
        con.executemany('INSERT INTO decl_status VALUES (?,?,?)',
                        sorted((n, st, int(n in tainted)) for n, st in status.items()))
        con.executemany('INSERT OR REPLACE INTO meta VALUES (?,?)', [
            ('paper_roots', str(len(roots))), ('paper_roots_sha256', digest), ('paper_closure_size', str(len(seen)))])
        con.commit()
    if a.export:
        with open(a.export, 'w', encoding='utf-8') as f:
            f.writelines(n + '\n' for n in sorted(seen))
    print('paper layer: decl_status ' + ('not written (--dry-run)' if a.dry_run else 'written')
          + '; a paper root with status paper-only is used by nothing on the chain')
    bad_roots = [r for r in roots if r in tainted]
    if bad_roots:
        culprits = sorted(n for n in bad if n in seen)
        print(f'NOT PROVED: {len(bad_roots)} paper roots reach a declaration that relies on sorry or is an axiom: '
              f'{name_roots(bad_roots, 10)}' + (f' (e.g. {", ".join(culprits[:5])})' if culprits else ''),
              file=sys.stderr)
        return 1
    return 0


def main():
    ap = argparse.ArgumentParser(
        description='Mark the closure of the roots (used = 1) in a graph built by build_graph_db.py,\n'
                    'or list the statement closure of the roots (--statement-closure, read-only).',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='examples:\n'
               '  closure.py --db graph.sqlite --roots-file headline-roots.txt --export used.txt\n'
               '  closure.py --db graph.sqlite --statement-closure --export statement-closure.txt\n'
               '  closure.py --db graph.sqlite --paper-roots-file facade-roots.txt\n'
               'Campaign A used the 17 names of the release\'s headline list: 74,093 declarations.')
    ap.add_argument('roots', nargs='*', help='root declaration names (default: --roots-file, else the roots table)')
    ap.add_argument('--db', required=True, help='SQLite graph (lean-dependency-graph schema)')
    ap.add_argument('--roots-file', help='file with one root name per line (# starts a comment)')
    ap.add_argument('--parts', default=None,
                    help='edge parts followed from every node (default: all three). A partial list is not the '
                         'statement closure (it misses definitions used inside definition bodies; use '
                         '--statement-closure), and it may not write used = 1: combine it with --dry-run')
    ap.add_argument('--statement-closure', action='store_true',
                    help='list what is needed to state the roots: statement references of every node, and also '
                         'the body (proof references) of definitions; never writes the database')
    ap.add_argument('--definition-kinds', default=DEFINITION_KINDS,
                    help=f'kinds whose body is followed by --statement-closure (default {DEFINITION_KINDS})')
    ap.add_argument('--paper-roots-file',
                    help='file with the roots of a paper-facing layer: compute their closure and write decl_status '
                         '(chain, paper-only, dead); needs the chain closure already marked')
    ap.add_argument('--export', help='write the names of the set, one per line, sorted')
    ap.add_argument('--why', help='print one shortest chain of references from a root to this declaration')
    ap.add_argument('--dry-run', action='store_true', help='compute and print; do not write the database')
    a = ap.parse_args()

    if a.statement_closure and a.parts is not None:
        die('--statement-closure chooses the edges itself; do not combine it with --parts')
    roots = list(a.roots)
    if a.roots_file:
        roots += read_roots(a.roots_file)
    con = sqlite3.connect(a.db)
    if a.paper_roots_file:
        if roots or a.roots_file or a.why or a.statement_closure or a.parts is not None:
            die('--paper-roots-file stands alone: mark the chain closure first, then run it by itself')
        return paper_layer(con, a)
    if not roots:
        roots = [r[0] for r in con.execute('SELECT name FROM roots ORDER BY name')]
    if not roots:
        die('no roots given (arguments, --roots-file, or the roots table)')
    roots = sorted(set(roots))
    names = {r[0]: r[1] for r in con.execute('SELECT name, kind FROM nodes')}
    missing = [r for r in roots if r not in names]
    if missing:
        die(f'{len(missing)} roots are not nodes of the graph: {", ".join(missing[:10])}')
    parts = ALL_PARTS if a.parts is None else tuple(p.strip() for p in a.parts.split(',') if p.strip())
    bad = set(parts) - set(ALL_PARTS)
    if bad:
        die(f'unknown parts: {", ".join(sorted(bad))}')
    partial = set(parts) != set(ALL_PARTS)
    writes = not (a.dry_run or a.statement_closure or a.why)
    if partial and writes:
        die(f'--parts {",".join(parts)} would set used = 1 on a partial closure; add --dry-run (with --export), '
            f'or use --statement-closure for what the statements need')

    succ = collections.defaultdict(list)
    def_kinds = {k.strip() for k in a.definition_kinds.split(',') if k.strip()}
    if a.statement_closure:
        for s, d, part in con.execute('SELECT src, dst, part FROM edges'):
            if part != 'proof' or names.get(s) in def_kinds:
                succ[s].append(d)
        ctors = collections.defaultdict(list)
        cols = {r[1] for r in con.execute('PRAGMA table_info(nodes)')}
        if 'parent' in cols:
            for n, par in con.execute("SELECT name, parent FROM nodes WHERE kind = 'ctor' AND parent IS NOT NULL"):
                ctors[par].append(n)
        for t, cs in ctors.items():
            if names.get(t) in def_kinds:
                succ[t].extend(cs)
        mode = (f'followed: statement references of every declaration, bodies of kinds '
                f'{",".join(sorted(def_kinds))}, constructors of reached types')
    else:
        q = 'SELECT src, dst FROM edges WHERE part IN (%s)' % ','.join('?' * len(parts))
        for s, d in con.execute(q, parts):
            succ[s].append(d)
        mode = f'parts {",".join(parts)}'
    seen = set(roots)
    parent = {r: None for r in roots}
    queue = collections.deque(roots)
    while queue:
        x = queue.popleft()
        for y in succ.get(x, ()):
            if y not in seen and y in names:
                seen.add(y)
                parent[y] = x
                queue.append(y)
    if a.why:
        if a.why not in seen:
            print(f'{a.why} is not in the {"statement closure" if a.statement_closure else "closure"} of these roots')
        else:
            chain, x = [], a.why
            while x is not None:
                chain.append(x)
                x = parent[x]
            print(' -> '.join(reversed(chain)))
        return 0

    kinds = collections.Counter(names[n] for n in seen)
    lines = 0
    sorry = []
    for n, ln, so in con.execute('SELECT name, lines, sorry FROM nodes'):
        if n in seen:
            lines += ln or 0
            # in a statement closure a theorem contributes its statement only, so its proof's sorry is not counted
            if so and not (a.statement_closure and names[n] not in def_kinds):
                sorry.append(n)
            elif names[n] == 'axiom' and not a.statement_closure:
                sorry.append(n)     # a project axiom is an unproved assumption of the chain
    digest = hashlib.sha256('\n'.join(roots).encode()).hexdigest()
    print(f'roots: {len(roots)} (sha256 of sorted list {digest[:16]}...): {name_roots(roots)}')
    print('by kind: ' + ', '.join(f'{k} {v}' for k, v in kinds.most_common()))
    if writes:
        con.execute('DROP TABLE IF EXISTS decl_status')     # a status computed from another chain would be stale
        con.execute("DELETE FROM meta WHERE key LIKE 'paper_%'")
        con.execute('UPDATE nodes SET used = 0')
        con.executemany('UPDATE nodes SET used = 1 WHERE name = ?', ((n,) for n in seen))
        con.execute('DELETE FROM roots')
        con.executemany('INSERT INTO roots VALUES (?)', ((r,) for r in roots))
        now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        con.executemany('INSERT OR REPLACE INTO meta VALUES (?,?)', [
            ('closure_roots', str(len(roots))), ('closure_roots_sha256', digest), ('closure_parts', ','.join(parts)),
            ('closure_size', str(len(seen))), ('closure_created_utc', now)])
        con.commit()
    if a.export:
        with open(a.export, 'w', encoding='utf-8') as f:
            f.writelines(n + '\n' for n in sorted(seen))
    if sorry:
        print(f'WARNING: {len(sorry)} declarations of this set rely on sorry or are axioms: '
              f'{", ".join(sorted(sorry)[:10])}', file=sys.stderr)
    what = 'statement closure' if a.statement_closure else 'closure'
    if a.statement_closure:
        unused = [n for n, u in con.execute('SELECT name, used FROM nodes') if n in seen and not u]
        if len(unused) < len(seen):     # used = 1 is set: report members outside the closure
            print(f'note: {len(unused)} of these have used = 0 (e.g. constructors, and the types of their fields, '
                  f'that no proof reaches; build_graph_db.py --link-ctors counts them in the closure)'
                  + (f': {", ".join(sorted(unused)[:5])}' if unused else ''))
    print(f'{what}: {len(seen)} declarations (distinct names) from {len(roots)} roots, {lines} lines in their '
          f'source ranges; {mode}' + ('' if writes else '; database unchanged'))
    return 1 if sorry else 0


if __name__ == '__main__':
    sys.exit(main())
