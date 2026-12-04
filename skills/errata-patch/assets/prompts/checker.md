# Check the patch of [SECTIONS] of [the paper]

The new draft is the base draft plus a minimal patch that corrects the errors and gaps found by the paper's
formalization, without adopting formal proof routes where the printed proofs are correct.
- The base draft (frozen): `[BASE]/sections/`.
- The patched text (frozen snapshot, compiled): `[TREE]/sections/` (`[TREE]/build/[main].pdf`).
- The decisions it implements, with their `OLD → NEW` patches: `[DECISIONS]`. The log of what was applied:
  `[PATCHLOG]`; writer notes, if any: `[NOTES]`.
- The formalization (read only): `[FORMAL]/`; map from labels to declarations: `[MAP]`.

Diff the two trees for your files first. Then:
1. **Every decided item is applied and right.** For each STATEMENT, FIX, GAP or ADOPT-ROUTE item, the patched text
   carries the decided correction (the wording may differ), and the corrected statement or step is true and complete,
   checked against the formalization where it turns on what is true. Report an item missing, applied wrongly, or
   introducing an error.
2. **Nothing else changed in meaning.** Every other changed passage keeps the base draft's mathematics: no statement,
   hypothesis, constant dependence or citation changed; no step a referee needs removed (a cut may leave a routine
   step to the reader, but the sentence must still say what is checked); no cited label lost; every passage that cites
   a changed statement (proofs, the deduction, overviews, parameter tables) still true. Compare each cut with the base
   draft, not only with the formalization. Wording and style are not findings.
3. **No trace of the formalization** in the text, and no new local definition or symbol that an existing one serves.

Rank each finding BLOCKER (wrong or missing mathematics, a changed statement, a lost step or label, a wrong citation)
or GAP (a minor imprecision). You are read-only. Your final message is the report: a verdict line `Verdict: INTEGRATE`
or `Verdict: NOT YET`, the findings with file, line and quote, then one line per decided item, `ID: OK` or
`ID: finding n`.
