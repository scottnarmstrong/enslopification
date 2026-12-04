#!/usr/bin/env python3
"""Measure the patch between two drafts, and map line places from the old draft to the new.

Usage:
  patch_diff.py measure OLD_DIR NEW_DIR [--glob '*.tex']
  patch_diff.py map OLD_DIR NEW_DIR PLACE [PLACE ...]

measure: for every file matching the glob in either tree (searched recursively; paths relative to the tree), the lines
of OLD, the OLD lines changed or deleted, the NEW lines added or changed, and the words removed and added: the
whitespace-separated tokens of each changed block of lines that difflib's SequenceMatcher leaves unmatched between the
two sides (not a minimal edit count). Then the totals. It counts; it does not judge whether a change was needed or
right.

map: PLACE is `path:N` or `path:N-M` (path relative to the trees; a hyphen or an en dash). Each line is carried through
a line alignment of the two files: an unchanged line to its copy; a changed or deleted line to the nearest line of the
block that replaced it. A range is unmarked only if every line in it is unchanged and the lines are still contiguous;
otherwise it is marked `~`. A mapped place is a pointer, not evidence that the passage still says the same: confirm it
by its quoted text before recording it. Exit 1 if a path is missing, a place is outside the old file or the new file is
empty (reported OUT OF RANGE or UNMAPPED); 2 on a malformed place.
"""
import argparse
import difflib
import fnmatch
import os
import re
import sys

PLACE = re.compile(r'^(.+?):(\d+)(?:[-–](\d+))?$')


def tree_files(root, pattern):
    out = set()
    for d, _, fs in os.walk(root):
        for f in fs:
            if fnmatch.fnmatch(f, pattern):
                out.add(os.path.relpath(os.path.join(d, f), root))
    return out


def read_lines(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8', errors='replace') as fh:
        lines = fh.read().split('\n')
    if lines and lines[-1] == '':
        lines.pop()                      # a final newline ends the last line; it does not start a new one
    return lines


def opcodes(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()


def measure(old, new, pattern):
    names = sorted(tree_files(old, pattern) | tree_files(new, pattern))
    if not names:
        print('patch_diff: no files match', pattern, file=sys.stderr)
        return 2
    print('| file | old lines | old lines changed | new lines changed | words removed | words added | net words |')
    print('|---|---|---|---|---|---|---|')
    tot = [0] * 6
    for n in names:
        a, b = read_lines(os.path.join(old, n)), read_lines(os.path.join(new, n))
        oc = nc = wr = wa = 0
        for tag, i1, i2, j1, j2 in opcodes(a, b):
            if tag == 'equal':
                continue
            oc += i2 - i1
            nc += j2 - j1
            ta, tb = ' '.join(a[i1:i2]).split(), ' '.join(b[j1:j2]).split()
            common = sum(m.size for m in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_matching_blocks())
            wr += len(ta) - common
            wa += len(tb) - common
        row = [len(a), oc, nc, wr, wa, wa - wr]
        tot = [x + y for x, y in zip(tot, row)]
        if oc or nc:
            print(f'| {n} | ' + ' | '.join(f'{x:+d}' if k == 5 else str(x) for k, x in enumerate(row)) + ' |')
    print('| **total** | ' + ' | '.join(f'{x:+d}' if k == 5 else str(x) for k, x in enumerate(tot)) + ' |')
    print(f'{tot[1]} of {tot[0]} old lines changed or deleted; {tot[4]} words added, {tot[3]} removed '
          f'({len(names)} files compared)')
    return 0


def line_map(a, b):
    """Old line number -> (new line number or None, unchanged?)."""
    m = {}
    for tag, i1, i2, j1, j2 in opcodes(a, b):
        for k in range(i1, i2):
            if tag == 'equal':
                m[k + 1] = (j1 + (k - i1) + 1, True)
            elif not b:
                m[k + 1] = (None, False)
            else:
                m[k + 1] = (min(min(j1 + (k - i1), max(j2 - 1, j1)) + 1, len(b)), False)
    return m


def map_places(old, new, places):
    cache, rc = {}, 0
    for p in places:
        mt = PLACE.match(p.strip())
        if not mt:
            print(f'patch_diff: malformed place {p!r} (expected path:N or path:N-M)', file=sys.stderr)
            return 2
        path, x, y = mt.group(1), int(mt.group(2)), int(mt.group(3) or mt.group(2))
        if not (os.path.isfile(os.path.join(old, path)) and os.path.isfile(os.path.join(new, path))):
            print(f'{p}\tMISSING (not in both trees)')
            rc = 1
            continue
        if path not in cache:
            a = read_lines(os.path.join(old, path))
            cache[path] = (len(a), line_map(a, read_lines(os.path.join(new, path))))
        n_old, m = cache[path]
        if not 1 <= x <= y <= n_old:
            print(f'{p}\tOUT OF RANGE (the old file has {n_old} lines)')
            rc = 1
            continue
        targets = [m[v] for v in range(x, y + 1)]
        if any(t is None for t, _ in targets):
            print(f'{p}\tUNMAPPED (the new file is empty)')
            rc = 1
            continue
        s, t = targets[0][0], targets[-1][0]
        exact = all(e for _, e in targets) and t - s == y - x   # every line unchanged, and still contiguous
        mapped = f'{path}:{s}' if s == t else f'{path}:{s}-{t}'
        print(f'{p}\t{"" if exact else "~"}{mapped}')
    return rc


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    m = sub.add_parser('measure')
    m.add_argument('old')
    m.add_argument('new')
    m.add_argument('--glob', default='*.tex')
    p = sub.add_parser('map')
    p.add_argument('old')
    p.add_argument('new')
    p.add_argument('places', nargs='+')
    a = ap.parse_args(argv)
    for d in (a.old, a.new):
        if not os.path.isdir(d):
            print('patch_diff: not a directory:', d, file=sys.stderr)
            return 2
    if a.cmd == 'measure':
        return measure(a.old, a.new, a.glob)
    return map_places(a.old, a.new, a.places)


if __name__ == '__main__':
    sys.exit(main())
