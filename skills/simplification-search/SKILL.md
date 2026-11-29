---
name: simplification-search
description: Run rounds of simplification search on a mapped proof — explorers each own one area and must both propose and try to break their candidates, two independent refute-first auditors check every candidate against the source, only what both confirm is adopted, refuted ideas go to a dead-ends catalog, and the page estimate and yield curve decide when to stop. Use after the proof's skeleton and architecture exist (proof-skeleton), before the statements are frozen, or whenever a draft seems longer than its mathematics.
---

# Simplification search

Once the architecture is proposed, a long proof still holds many places where a shorter argument exists. Agents find
them quickly, and agents also propose savings that are wrong. This skill gets the first without the second. **A
candidate is adopted only when two independent, refute-first audits both confirm it against the source; the round
stops being worth running when its confirmed yield falls to a few percent of the paper.** In campaign C five rounds
cut the estimate from about 150 pages to about 110, with confirmed yields of 23.5, 9.5 and 4.8 pages in the last three
rounds, against explorer claims about 1.5–2 times larger
([L40](../enslopify/references/lessons-learned.md#l40)).

## When to use

- After [proof-skeleton](../proof-skeleton/SKILL.md) has produced the map, the ledger and a pilot, and before
  [statement-spine](../statement-spine/SKILL.md) freezes statements: every adopted change is cheaper before freezing.
- On a finished draft that a referee or the author finds longer than its mathematics.

Not for: deciding the architecture (proof-skeleton); auditing a whole draft for correctness
([referee-adjudication](../referee-adjudication/SKILL.md)); single research questions on one mechanism (run one
explorer job with the same brief and one audit).

## Procedure

1. **Targeted questions first.** Turn the map's open design questions into one research job each: one question, one
   explorer, who must both find the cleanest valid version and seriously try to break it
   ([rounds](references/rounds.md)). *Deliverable:* reports with a verdict VALID, VALID WITH CHANGES or INVALID.
   Record INVALID results in the ledger; in campaign C three of the first five questions came back INVALID, and that
   was worth knowing.
2. **Open rounds.** Partition the proof into 3 areas (for example the induction step; the analytic toolkit and
   geometry; the endgame and architecture) and give each to one explorer, with the round brief listing what is
   already adopted, what is refuted (re-propose only with a genuinely new mechanism), the open items and what is
   fixed (`assets/round-brief.md`, `assets/explorer-common.md`). *Deliverable:* ranked candidates with claimed savings,
   each labelled VERIFIED, PLAUSIBLE or OPEN.
3. **Two independent audits.** Two auditors of another model family than the explorers, who never see each other's
   work, audit every candidate refute-first: restate, check citations, search every consumer including prose
   references, try to break the mathematics, check interactions with adopted changes, recount the saving
   (`assets/audit-brief.md`, [paired audits](references/paired-audits.md)). *Deliverable:* two verdict tables.
4. **Adopt by rule.** Adopt only candidates both audits CONFIRM. Where one repairs or keeps a part, adopt only when both
   approve the same exact repaired text or part (`adopt.py` lists these to reconcile); disputed candidates are not
   adopted and go to the next round's open list; refuted ones go to the ledger and the dead-ends catalog (`adopt.py`).
   The author may pre-approve "whatever both audits confirm"; otherwise the adopted list goes to the author as one
   decision. *Deliverable:* ledger entries, the updated pilot, the new estimate.
5. **Decide whether to run another round.** Record the round's confirmed yield and the estimate
   ([yield and stopping](references/yield-and-stopping.md)). From the second paired round on, stop when its confirmed
   yield falls below about 5% of the current estimate, or has halved twice in a row, and the explorers report a
   floor; report the curve to the author with a recommendation. *Deliverable:* the yield table and the recommendation.

## References

- [rounds](references/rounds.md): targeted questions, open rounds, partitions, briefs, explorer standards.
- [paired audits](references/paired-audits.md): independence, the audit procedure, verdicts, agreement, repairs.
- [yield and stopping](references/yield-and-stopping.md): the ledger, estimates, the yield curve, when to stop,
  what to do with disputed items.

## Scripts and assets

| Script | What it does | Assumes | Does not |
|---|---|---|---|
| `adopt.py` | Reads two auditors' verdict tables (TSV `id verdict pages`), prints agreement, the adopted list (both CONFIRMED, or reconciled and passed with `--accept`), the repairs and partial verdicts to reconcile with both notes, the disputed and refuted lists, and the conservative saving (the smaller of the two recounts); with `--history`, appends the round to a yield table and prints the curve and names a stop candidate | the auditors filled the tables from their reports | read the reports or judge the mathematics |

Assets: `explorer-common.md` (standards and output format for explorers), `round-brief.md` (one round),
`audit-brief.md` (the refute-first audit), `verdicts-header.tsv`.

## What this establishes and what it does not

- `adopt.py` computes agreement and sums exactly from the tables it is given. Agreement between two auditors is not
  correctness: both are agents, and both may miss the same gap.
- A CONFIRMED verdict records that an auditor reports having checked the candidate against the source; the change is
  established only when the rewritten proof is written and reviewed.
- Page savings are estimates from line counts of the source, not measurements of the final paper; measure the paper
  after it is written.

## Related skills

[proof-skeleton](../proof-skeleton/SKILL.md) (the map, the ledger, the pilot), [enslopify](../enslopify/SKILL.md) (the
campaign and author decisions), [statement-spine](../statement-spine/SKILL.md) (freezing after the search),
`manuscript-audit` (refute-first audits in general).
