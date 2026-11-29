# AUDIT {{round}}-{{auditor}}: independent refute-first audit of the round-{{round}} candidates

You are one of two auditors working independently on the same task. Do not read the other auditor's report or log:
`{{other_report}}` and `{{other_log}}`.

## Context
We are replacing the proof in `{{source}}` with a modular one. After the adopted departures in `{{ledger}}`, the
estimate is **about {{estimate}} pages**. The explorers {{explorers}} searched these areas: {{areas}}. Their reports
are {{reports}}. Your job is to find out which of their claimed savings are real.

Read first:
- the round brief `{{round_brief}}`, with its adopted, refuted and open lists;
- `{{ledger}}` and `{{map}}`: what is already credited;
- the previous round's audits {{previous_audits}}, with the repairs already imposed;
- `{{pilot}}`, `{{dead_ends}}` and `{{errata}}`.

## Task
Audit **every candidate** in the ranked lists, labelled `<report>-<n>` in the reports' order. Also check every
refutation that closes an open direction, and every claim to have closed an open item. Check that no candidate
re-proposes something adopted or refuted; give it zero credit if it does.

Assume each candidate is wrong until you have checked it. For each one:
1. **Restate the claim precisely:** what is deleted, what replaces it, and what every consumer needs.
2. **Check the citations:** open every cited range and confirm it says what the report claims.
3. **Search every consumer:** labels, equation references, and prose references ("as in", "by the argument of",
   "the same estimate"). A claim of "no consumers" must survive this search.
4. **Try to break the mathematics:**
   - geometric claims against the actual hypotheses;
   - identities;
   - regularity classes;
   - whether each constant is dimensional;
   - measurability and locality;
   - the exponent arithmetic at the actual parameters, `{{parameters}}`.

   Give a counterexample or the failing step where possible.
5. **Check interactions** with the adopted changes and their repairs, and with the other candidates: conflicts,
   double counting, changes that only work together.
6. **Recount the saving:** lines removed, minus the replacement a careful writer needs, minus anything already
   credited.

Verdicts: **CONFIRMED**, **CONFIRMED WITH REPAIR** (state the repair exactly), **PARTIAL** (say what survives),
**REFUTED** (the counterexample or the failing step), **UNDECIDED** (say what would settle it). Mark nothing
CONFIRMED that you have not checked against the source.

## Rules
Read only. Label every supporting claim VERIFIED, PLAUSIBLE or OPEN. Your final message is your report.

## Output (Markdown, at most 8,000 words)
1. **Bottom line,** at most 150 words: the confirmed saving in pages, conservative and realistic, and the updated
   estimate.
2. **Verdict table.**
3. **One section per candidate.**
4. **Refutations of closing claims.**
5. **Conflicts and double counting.**
6. **Suspected source errors.**

End with the machine-readable table, between the lines `BEGIN VERDICTS` and `END VERDICTS`, in TSV with the header
`id	verdict	pages	note`. Give pages as your realistic recount; use 0 for anything not confirmed.
