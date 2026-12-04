#!/usr/bin/env python3
"""Apply the decided OLD -> NEW patches of adjudication reports to a working tree, all or nothing, and log each one.

Usage:
  apply_patches.py TREE REPORT [REPORT ...] [--only ID,...] [--skip ID,...] [--log FILE] [--dry]

A report gives patches under headings `### path/relative/to/TREE` (the path may be in backquotes; no spaces), each in
a fenced block:

    ```text
    E-12 / F-12 - line 140          <- first line: the item IDs (and anything else, for the log)
    OLD:
    <text copied verbatim from the base draft>
    NEW:
    <its replacement>
    ```

`OLD:` and `NEW:` stand alone on their lines. A block closes only at a fence of the same length as the one that
opened it. Every `###` heading resets the target file, so a patch never falls back on an earlier heading. A block that
contains a line `OLD:` but breaks this grammar is an error, reported with its report line.

Before anything is written, every selected patch is checked against the files as they are: its path must stay inside
TREE and name a regular file; its OLD text must occur exactly once (overlapping occurrences count); and no two
patches may touch overlapping text. If any check fails, nothing is written and the exit code is 1. Otherwise all the
patches are applied and one row per patch is appended to the log (default TREE/PATCHLOG.md). Line endings of the
target are kept: report text is matched and written with the target's line ending (LF or CRLF).

--only and --skip select patches by whole ID (`DEV-2` does not match `DEV-21` or `DEV-2-A`); an ID that matches no
patch is an error. --dry checks and reports without writing. The script checks that each patch matches its text; it
does not check that a patch is right.
"""
import argparse
import os
import re
import sys

HEAD = re.compile(r'^###\s')
HEAD_PATH = re.compile(r'^###\s+`?([^`\s]+)`?\s*$')
FENCE = re.compile(r'^(`{3,})')
ID = re.compile(r'[A-Za-z]+-\d+(?:-[A-Za-z0-9]+)*')


def parse(report):
    """Return (patches, errors). Each patch: file, ids, label, old, new, report, line."""
    patches, errors = [], []
    with open(report, encoding='utf-8', newline='') as fh:
        lines = fh.read().replace('\r\n', '\n').split('\n')
    cur, fence, block, start = None, None, [], 0
    for n, line in enumerate(lines, 1):
        if fence is None:
            if HEAD.match(line):
                m = HEAD_PATH.match(line)
                cur = m.group(1) if m else None
                if not m:
                    errors.append(f'{report}:{n}: heading is not a single path: {line.strip()}')
                continue
            m = FENCE.match(line)
            if m:
                fence, block, start = m.group(1), [], n
            continue
        if line.rstrip() == fence:
            fence = None
            if 'OLD:' not in block:
                continue
            where = f'{report}:{start}'
            if block.count('OLD:') != 1 or block.count('NEW:') != 1 or block.index('NEW:') < block.index('OLD:'):
                errors.append(f'{where}: a patch needs one line `OLD:` followed by one line `NEW:`')
                continue
            i, j = block.index('OLD:'), block.index('NEW:')
            head = [x for x in block[:i] if x.strip()]
            if not head:
                errors.append(f'{where}: no ID line before `OLD:`')
                continue
            if cur is None:
                errors.append(f'{where}: no valid `### path` heading before this patch')
                continue
            old, new = '\n'.join(block[i + 1:j]), '\n'.join(block[j + 1:])
            if not old:
                errors.append(f'{where}: empty OLD text')
                continue
            patches.append(dict(file=cur, ids=set(ID.findall(head[0])), label=head[0].strip(), old=old, new=new,
                                report=report, line=start))
            continue
        block.append(line)
    if fence is not None:
        errors.append(f'{report}:{start}: unterminated fenced block')
    return patches, errors


def occurrences(text, sub):
    out, k = [], text.find(sub)
    while k != -1:
        out.append(k)
        k = text.find(sub, k + 1)
    return out


def resolve(tree, rel):
    if os.path.isabs(rel) or '..' in rel.replace('\\', '/').split('/'):
        return None, 'path must be relative to TREE, without ..'
    root = os.path.realpath(tree)
    path = os.path.realpath(os.path.join(root, rel))
    if os.path.commonpath([root, path]) != root:
        return None, 'path resolves outside TREE'
    if not os.path.isfile(path):
        return None, 'no such regular file in TREE'
    return path, None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('tree')
    ap.add_argument('reports', nargs='+')
    ap.add_argument('--only')
    ap.add_argument('--skip')
    ap.add_argument('--log')
    ap.add_argument('--dry', action='store_true')
    a = ap.parse_args(argv)
    if not os.path.isdir(a.tree):
        print('apply_patches: not a directory:', a.tree, file=sys.stderr)
        return 2
    only = {x for x in (a.only or '').split(',') if x}
    skip = {x for x in (a.skip or '').split(',') if x}
    patches, errors = [], []
    for rep in a.reports:
        p, e = parse(rep)
        patches += p
        errors += e
    all_ids = set().union(*(p['ids'] for p in patches)) if patches else set()
    for i in sorted((only | skip) - all_ids):
        errors.append(f'--only/--skip: no patch carries the ID {i}')
    chosen = []
    for p in patches:
        if only and not (p['ids'] & only):
            continue
        if skip and p['ids'] & skip:
            print(f'SKIP {p["file"]}: {p["label"]}')
            continue
        chosen.append(p)

    # preflight against the files as they are
    texts, spans = {}, {}
    for p in chosen:
        path, why = resolve(a.tree, p['file'])
        if why:
            errors.append(f'{p["report"]}:{p["line"]}: {p["file"]}: {why}')
            continue
        if path not in texts:
            with open(path, encoding='utf-8', newline='') as fh:
                texts[path] = fh.read()
        text = texts[path]
        eol = '\r\n' if '\r\n' in text else '\n'
        old, new = p['old'].replace('\n', eol), p['new'].replace('\n', eol)
        occ = occurrences(text, old)
        if len(occ) != 1:
            errors.append(f'{p["report"]}:{p["line"]}: {p["file"]}: OLD occurs {len(occ)} times: {p["label"]}')
            continue
        s, e = occ[0], occ[0] + len(old)
        for (s2, e2, q) in spans.get(path, []):
            if s < e2 and s2 < e:
                errors.append(f'{p["report"]}:{p["line"]}: {p["file"]}: overlaps the patch {q["label"]}')
                break
        else:
            spans.setdefault(path, []).append((s, e, dict(p, old=old, new=new)))
    log = os.path.realpath(a.log or os.path.join(a.tree, 'PATCHLOG.md'))
    if log in texts:
        errors.append('the log file is also a patch target')
    if errors:
        for e in errors:
            print('FAIL ' + e)
        print(f'apply_patches: {len(errors)} error(s); nothing written')
        return 1
    if a.dry:
        for path in spans:
            for _, _, p in spans[path]:
                print(f'OK {p["file"]}: {p["label"]}')
        print(f'apply_patches: {sum(len(v) for v in spans.values())} would apply, 0 failed')
        return 0
    rows, staged = [], []
    try:
        for path, lst in spans.items():          # stage every file first, then replace them together
            text = texts[path]
            for s, e, p in sorted(lst, key=lambda t: t[0], reverse=True):
                text = text[:s] + p['new'] + text[e:]
            with open(path + '.apply-tmp', 'w', encoding='utf-8', newline='') as fh:
                fh.write(text)
            staged.append(path)
    except OSError as err:
        for q in staged + [path]:
            if os.path.exists(q + '.apply-tmp'):
                os.remove(q + '.apply-tmp')
        print(f'FAIL cannot stage {path}: {err.strerror}; nothing written')
        return 1
    for path in staged:
        os.replace(path + '.apply-tmp', path)
    for path, lst in spans.items():
        for s, e, p in sorted(lst, key=lambda t: t[0]):
            print(f'OK {p["file"]}: {p["label"]}')
            added = len(p['new'].split()) - len(p['old'].split())
            rows.append(f'| {p["label"].replace("|", "/")} | {p["file"]} | {added:+d} words | '
                        f'{os.path.basename(p["report"])} |')
    if rows:
        new_log = not os.path.exists(log)
        with open(log, 'a', encoding='utf-8') as fh:
            if new_log:
                fh.write('# Patch log\n\n| Item | File | Words (net) | Decided in |\n|---|---|---|---|\n')
            fh.write('\n'.join(rows) + '\n')
    print(f'apply_patches: {len(rows)} applied, 0 failed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
