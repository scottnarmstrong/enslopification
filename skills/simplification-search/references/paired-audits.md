# Paired audits

## Independence

- Two auditors work on the same task, and neither reads the other's report or log. Name both files in the brief and
  forbid them explicitly.
- Both come from another model family than the explorers, at the highest reasoning effort, read-only.
- In campaign C the two auditors agreed on every verdict of round 3 and on 16 of about 18 in round 4. Agreement is still
  not correctness (both are agents), but disagreement is a strong signal: a disputed candidate is never adopted in the
  round it is disputed ([L8](../../enslopify/references/lessons-learned.md#l8)).

## The audit procedure (`assets/audit-brief.md`)

Assume each candidate is wrong until checked. For each one:

1. **Restate the claim precisely:** what is deleted, what replaces it, and what every consumer needs.
2. **Check the citations.** Open every cited line range and confirm it says what the report claims.
3. **Search every consumer.** Cover labels, equation references, and prose references ("as in", "by the argument of",
   "the same estimate"). A claim of "no consumers" must survive this search.
4. **Try to break the mathematics.** Check geometric claims against the actual hypotheses, every identity, the
   regularity classes, whether each constant is dimensional or depends on the step or the geometry, the
   measurability and locality that consumers require, and the exponent arithmetic at the actual parameters. Give a
   counterexample or the exact failing step where possible.
5. **Check interactions** with adopted changes, including repairs imposed by earlier audits, and with the other
   candidates of the round: conflicts, double counting, changes that only work together.
6. **Recount the saving:** lines actually removed, minus the replacement a careful writer needs, minus anything
   already credited.

Also check that no candidate re-proposes something adopted or refuted, and give it zero credit if it does.

## Verdicts

| verdict | meaning | adoption |
|---|---|---|
| CONFIRMED | correct as stated, checked against the source | adopt if the other audit confirms too |
| CONFIRMED WITH REPAIR | correct after a small repair, stated exactly | adopt once both audits approve the same repaired text |
| PARTIAL | one part survives; say which, and what it saves | adopt that part once both audits approve the same part |
| REFUTED | counterexample or failing step | ledger and dead-ends catalog |
| UNDECIDED | say exactly what would settle it | next round's open list |

Every auditor fills a verdict table (`assets/verdicts-header.tsv`: `id verdict pages note`) at the end of the
report. `adopt.py` reads the two tables.

## Output

A bottom line (the confirmed saving, conservative and realistic, and the updated estimate), the verdict table, one
section per candidate, refutations of closing claims, conflicts and double counting, and suspected source errors.
At most about 8,000 words.

## Repairs

A repair imposed by an audit becomes part of the adopted change: write it into the ledger entry and the pilot the
same day. Later rounds must read the repairs. In campaign C several round-3 changes carried round-3 repairs that the
round-4 explorers had to respect.
