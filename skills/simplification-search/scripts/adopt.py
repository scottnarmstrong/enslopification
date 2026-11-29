#!/usr/bin/env python3
"""adopt.py: apply the adoption rule to two independent audits of a simplification round.

Usage:
  adopt.py AUDIT_A AUDIT_B [--round N] [--accept ID,ID] [--estimate PAGES] [--history YIELD.tsv]
            [--stop-fraction 0.05]

Each audit is either a TSV file with the header `id  verdict  pages  [note]`, or an audit report containing such a
table between the lines `BEGIN VERDICTS` and `END VERDICTS`. Verdicts per candidate:
- ADOPTED: both audits give CONFIRMED;
- TO RECONCILE: both accept something, but at least one gives CONFIRMED WITH REPAIR or PARTIAL. The script cannot
  tell whether two repairs, or two surviving parts, are the same: it prints both notes. The orchestrator compares
  them and adopts the candidate with --accept only when both audits approve the same exact repaired text or part;
- REFUTED: both refute it; DISPUTED: anything else.
The saving credited is the smaller of the two recounts, for adopted and accepted candidates only; the ledger entry of
an accepted candidate records the reconciled text and, if it saves less, its own recount.

With --history and --estimate, the round is appended to a yield table (`round  adopted  saving  estimate_after`),
and the script prints the curve. From the second recorded round on, it names a STOP CANDIDATE when the round's
saving is below --stop-fraction of the estimate before the round, or has halved twice in a row; stopping also needs
the explorers to report a floor, which the script cannot see.

Assumes each audit lists each candidate once. Does not read the notes' content. Exit codes: 0 ok, 2 usage or input
error (missing table, duplicate id, a page count that is blank or not a non-negative number, --accept of an id that is not to
be reconciled).
"""
import argparse
import csv
import os
import sys

ACCEPTS = {'CONFIRMED', 'CONFIRMED WITH REPAIR', 'PARTIAL'}


def norm(v):
    v = ' '.join(v.strip().upper().replace('_', ' ').split())
    return v.rstrip('.').replace('*', '')


def read_table(path):
    with open(path) as fh:
        text = fh.read()
    if 'BEGIN VERDICTS' in text:
        text = text.split('BEGIN VERDICTS', 1)[1].split('END VERDICTS', 1)[0]
    rows = [r for r in csv.reader(text.strip().splitlines(), delimiter='\t') if r and r[0].strip()]
    if not rows or [h.strip().lower() for h in rows[0][:3]] != ['id', 'verdict', 'pages']:
        raise ValueError(f'{path}: no table with header id, verdict, pages')
    out = {}
    for r in rows[1:]:
        if r[0].startswith('#'):
            continue
        try:
            pages = float(r[2])
        except (IndexError, ValueError):
            pages = -1.0
        if not pages >= 0 or pages == float('inf'):
            raise ValueError(f'{path}: pages not a non-negative number for {r[0]}: {(r[2:3] or [""])[0]!r}')
        i = r[0].strip()
        if i in out:
            raise ValueError(f'{path}: candidate {i} listed twice')
        out[i] = (norm(r[1]) if len(r) > 1 else '', pages, r[3].strip() if len(r) > 3 else '')
    return out


def main():
    ap = argparse.ArgumentParser(
        description='Adopt only what two independent audits both confirm; track the yield of search rounds.',
        epilog='Example: adopt.py AUDIT-R4-A-report.md AUDIT-R4-B-report.md --round 4 --estimate 124 --history yield.tsv')
    ap.add_argument('audit_a')
    ap.add_argument('audit_b')
    ap.add_argument('--round', default='?')
    ap.add_argument('--accept', default='', help='comma-separated ids to reconcile that the orchestrator adopts')
    ap.add_argument('--estimate', type=float, help='page estimate before this round')
    ap.add_argument('--history', help='yield table to append to (created if missing)')
    ap.add_argument('--stop-fraction', type=float, default=0.05)
    a = ap.parse_args()
    try:
        A, B = read_table(a.audit_a), read_table(a.audit_b)
    except (OSError, ValueError) as e:
        print(f'error: {e}', file=sys.stderr)
        return 2

    accept = {x.strip() for x in a.accept.split(',') if x.strip()}
    ids = sorted(set(A) | set(B))
    adopted, reconcile, refuted, disputed, agree = [], [], [], [], 0
    for i in ids:
        va, pa, na = A.get(i, ('MISSING', 0.0, ''))
        vb, pb, nb = B.get(i, ('MISSING', 0.0, ''))
        agree += va == vb
        if va == vb == 'CONFIRMED':
            adopted.append((i, min(pa, pb), va, vb))
        elif va in ACCEPTS and vb in ACCEPTS:
            if i in accept:
                adopted.append((i, min(pa, pb), va, vb))
            else:
                reconcile.append((i, va, vb, na, nb))
        elif va == vb == 'REFUTED':
            refuted.append(i)
        else:
            disputed.append((i, va, vb))
    bad = accept - {i for i, *_ in adopted}
    if bad:
        print(f'error: --accept names ids that are not to be reconciled: {", ".join(sorted(bad))}', file=sys.stderr)
        return 2
    saving = sum(p for _, p, _, _ in adopted)
    print(f'round {a.round}: {len(ids)} candidates; the audits give the same verdict on {agree} '
          f'({100 * agree / max(1, len(ids)):.0f}%)')
    print('\nADOPTED (saving = smaller recount):')
    for i, p, va, vb in adopted:
        print(f'  {i}\t{p:g} pp\t[{va} / {vb}]')
    print('\nTO RECONCILE (not adopted until both approve the same repaired text or part; then --accept):')
    for i, va, vb, na, nb in reconcile:
        print(f'  {i}\t[{va} / {vb}]\n      A: {na or "(no note)"}\n      B: {nb or "(no note)"}')
    print('\nDISPUTED (not adopted; next round\'s open list):')
    for i, va, vb in disputed:
        print(f'  {i}\t[{va} / {vb}]')
    print('\nREFUTED (ledger and dead-ends catalog): ' + (', '.join(refuted) if refuted else 'none'))

    if a.history and a.estimate is not None:
        after = a.estimate - saving
        new = not os.path.exists(a.history)
        with open(a.history, 'a') as fh:
            if new:
                fh.write('round\tadopted\tsaving\testimate_after\n')
            fh.write(f'{a.round}\t{len(adopted)}\t{saving:g}\t{after:g}\n')
        with open(a.history) as fh:
            hist = list(csv.DictReader(fh, delimiter='\t'))
        print('\nyield curve:')
        for h in hist:
            print(f"  round {h['round']}: {h['saving']} pp adopted -> estimate {h['estimate_after']}")
        s = [float(h['saving']) for h in hist]
        small = len(s) >= 2 and saving < a.stop_fraction * a.estimate
        halving = len(s) >= 3 and s[-1] <= s[-2] / 2 and s[-2] <= s[-3] / 2
        if small or halving:
            why = (f'saving below {100 * a.stop_fraction:g}% of the estimate' if small
                   else 'saving has halved twice in a row')
            print(f'\nrecommendation: STOP CANDIDATE ({why}); stop if the explorers report a floor, and put the '
                  'curve to the author')
        else:
            print('\nrecommendation: another round is likely worth running')
    print(f'\nsummary: {len(adopted)} adopted ({saving:g} pp), {len(reconcile)} to reconcile, {len(disputed)} disputed, '
          f'{len(refuted)} refuted')
    return 0


if __name__ == '__main__':
    sys.exit(main())
