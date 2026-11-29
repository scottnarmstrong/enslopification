## Your review: MATHEMATICAL REVIEW against the authority

For every lemma and every proof step, decide: is it correct; is it complete at the stated level of detail; and is it
no stronger than what the authority proves? (The Lean on routes L and LS. On route S: the frozen statements, the
source lines named in the provenance column of the register, and the audits that confirmed each departure from the
source.)

- Check each statement against its support, the tag `[support: ...]` in the spine and the column of
  correspondence.tsv (routes L and LS): `lean`: the declarations exist, the main theorem uses them, and they say
  what the row claims, with the stated relation (DIRECT, WEAKENING, SHARPER, COMPOSITION, CITED, NONE); `audited`:
  the source lines and the audit reports, with no declaration named; `both`: each part against its own authority.
  An argument on route S or with support `audited` is audited, not verified; say so in your report.
- Check each cited literature result: statement, hypotheses, numbering.
- Check every statement against the natural spine, and every clause the clause map assigns to it against the frozen
  contracts: quantifier order, existence against "for every", uniformity of constants, every hypothesis the Lean
  carries.
- Hunt for gaps written around in assertive prose: this is the main target. Also hand-waving ("one checks",
  "standard"), mechanisms described rather than shown, inputs assumed without a label or a request, and dependencies
  that run forward.
- Read NOTES.md: is the least certain sentence the writer named actually correct?

Name every statement you checked by its label. Report in the order of the preamble: sources consulted first.

Verdict line: "Verdict: CORRECT", "Verdict: CORRECT AFTER FIXES" or "Verdict: NOT CORRECT".
