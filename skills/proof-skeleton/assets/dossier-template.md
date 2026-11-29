# Dossier template (one packet, read once)

Use these headings, in this order. The word guides are in brackets. Target 3,000–4,500 words in total, with a hard
cap of 5,000.

## 0. Header [≤ 60]
The packet, the sections, the line counts, and one sentence on what the sections accomplish.

## 1. Role in the toy picture [≤ 250]
Which terms or ingredients of the toy picture do these sections supply? For example: the main gain of the step, the
new correction and its size, the sensitivity of the tracked quantity under the update, renewal of an error, moment or
probability bounds, locality, the passage from the last stage to the theorem. Which named departures from the toy do
they handle? For example: rare bad events, degenerate regions, weaker bounds than the toy assumes, rough data.

## 2. Main results in natural form [≤ 10 results; ≤ 120 words each]
For each result give:
- its label and lines;
- the statement in natural form (hypotheses ⇒ conclusion);
- its consumers;
- whether it is deterministic or probabilistic;
- whether it is a standard result in disguise, with the reference.

## 3. Proof mechanisms [≤ 120 words per result or group]
The idea: the key estimate, where the gain comes from, and where the exponents come from.

## 4. Objects and nicknames [table]
Columns: object or nickname | definition (a formula or one line) | where defined | where used. Mark with ★ every
object carried from one step to the next.

## 5. State and history [≤ 400]
Which objects do these sections read from earlier steps, and which do they create for later ones? For each:
- why is the history needed?
- could it be recomputed locally from the current state and the data?

What role does each specific number play (lags, special initial stages, counts)?

## 6. Difficulty diagnosis and simplification candidates [≥ 30% of the dossier]
For each complicated mechanism:
- **(a) Difficulty.** What real difficulty does it address? Give a scenario of what goes wrong without it.
- **(b) Genuine or scar tissue?**
- **(c) Simplification candidates.** For each, give its class (0 repackaging, 1 re-proof of the same strategy, 2 new
  mechanism) and its risk. Cite the dead-ends catalog, the errata or the findings where relevant.

Also ask whether the mechanism could become a cleanly stated **deterministic** theorem with explicit hypotheses,
plus a separate **probabilistic** estimate that those hypotheses hold.

## 7. Interfaces [≤ 500]
- What these sections use from other sections: the content actually used (the estimate, not the label).
- What they supply, and to whom.

Flag any use stronger than what the cited place proves, and any forward reference or cycle.

## 8. Parameters and constants [≤ 300]
The parameter conditions these sections need, and where each is used. Which specific numbers are essential, and
which are arbitrary?

## 9. Correctness signals [≤ 400]
- Known errata and findings, one line each, with status.
- Gaps you found yourself: the lines, and what is missing.
- Formalization status, if one exists.

## 10. Summary for the pilot [≤ 600]
The summary of these sections you would put in a short pilot of the whole proof, in the spirit of the toy picture:
what is proved, why it is true, and what makes it hard.

## Edge table [TSV, not counted in the word total]
`source	target	kind	location`. Here `kind` is one of `cites`, `uses-unnumbered`, `forward` or `external`.
Include every use your sections make of a statement elsewhere, and of claims made in prose. Name nodes so that tables
join with each other and with `tex_refs.py`: a labelled statement or equation by its label exactly as in the source;
an unnumbered claim as `<file>:L<line>` (file name without `.tex`, the line where the claim is stated). Locations are
`<file>.tex:<line>`.
