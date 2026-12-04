---
name: errata-patch
description: Bring an approved draft of a paper into line with a later formalization (or audit) of it that found errors, by a minimal patch - the formal statements are the authority for what is true, the approved draft for how the paper proves it; classify every finding and deviation, keep each printed proof that is correct, patch statements, errors and real gaps in the fewest words, record route and encoding differences in notes beside the correspondence table, check by a diff audit, then move the formalization's pin to the new draft with its ledgers carried over. Use when a formalization's errata or deviations must reach the paper, when a reader says the paper and its Lean disagree, or when a formalization must be re-pinned to a newer draft.
---

# Errata patch

A paper formalized after it was written collects two ledgers against the draft it pinned: **findings** (errors and
gaps the formalization met) and **deviations** (places where the formal proof goes another way). Meanwhile the paper
has usually moved on: a rewrite for readers, a polish. **When the two are brought into line, the formalization is the
authority for what is true (statements, hypotheses, what each constant depends on) and the approved draft is the
authority for how the paper proves it. The new draft is the approved draft plus a minimal patch, never a rewrite
toward the formal proof** ([L64](../enslopify/references/lessons-learned.md#l64)).

A formal proof usually differs from the printed one for reasons of formalization (no library source for a classical
object, the library's function spaces, an estimate already proved elsewhere in the development), not because the
printed proof is wrong. A sync that replaces printed proofs by the formal routes, imports the formal constants and
fills every suspected gap the formal way makes the paper longer and harder to read, removes correct arguments the
author chose, and tends to retire the ledgers, which erases the trace of each finding. A minimal patch fixes the same
errors, keeps every correct printed proof, and leaves the remaining differences to notes beside the paper.

## When to use, and when not

Use it when a formalization (or, on route S, an audit campaign) has findings against a draft the author has otherwise
approved, when a reader reports that the paper and the formalization disagree, and before a formalization's pin
moves to a newer draft. Use instead: [readable-rewrite](../readable-rewrite/SKILL.md) when the prose is the problem;
[referee-adjudication](../referee-adjudication/SKILL.md) for a referee's or reader's suggestions (this skill applies
its discipline to a formal ledger); [statement-spine](../statement-spine/SKILL.md) when a frozen statement must change;
`lean-statement-audit` for one declaration against one statement.

## Procedure

1. **Freeze the inputs.** The approved draft (sources and PDF), the formalization and its ledgers at a commit, the
   draft the ledgers cite, any earlier attempt at the sync (a source of candidate wording only), open reader comments.
   ★ The author confirms the base draft and the rule above. *Deliverable:* a pinned list of inputs.
2. **Inventory** (orchestrator). One table per section group: every finding, deviation, audit note and reader point;
   its place in the base draft, found by quoted text (the ledger cites an older draft, and a rewrite moved or removed
   passages); a proposed class ([classes](references/classes.md)). `patch_diff.py map` carries line places from one
   draft to the next. *Deliverable:* `inventory/<group>.md`.
3. **Adjudicate**, by section group, read-only, a reader of another model family with the formal source, the base
   draft and the inventory ([prompt](assets/prompts/adjudicator.md)). Each item gets a class with evidence; an open
   candidate is decided real or not in the base draft; each KEEP-ROUTE gets a check that the printed proof is correct
   at the paper's level of detail, or becomes a GAP; each change gets an exact `OLD → NEW` and its word count.
   *Deliverable:* one report per group in which every item has a class.
4. **Author decisions:** only the judgement calls (every ADOPT-ROUTE, every change to a main theorem, a fix over the
   word limit, a gap the adjudicator doubts), each with a recommendation. ★ A change to any frozen or approved
   statement or definition goes through the drift protocol of [statement-spine](../statement-spine/SKILL.md), with
   its consumers listed.
5. **Patch.** Apply the exact patches with `apply_patches.py`: all or nothing, each old text unique, each patch
   logged with its item IDs. Use a writer only where a patch needs judgement. **Patch, never rewrite**: a writer who
   reads the formal proof is tempted to retell it. A length cut the author ordered separately is its own diff, with its
   own check and approval.
6. **Check**, per group, by a reader who did not adjudicate ([prompt](assets/prompts/checker.md)): every decided item
   applied and right against the formalization; **a diff audit showing nothing else changed in meaning**, with no step a
   referee needs removed, no cited label lost, and every consumer of a changed statement still true; no trace of the
   formalization. Then a confirmation round on the fixes, and a full build of the integrated draft. A length cut drops
   steps, including measurability arguments that a global convention does not cover; restore them from the base draft.
   *Deliverable:* `Verdict: INTEGRATE` per group.
7. **Measure** with `patch_diff.py measure BASE NEW`, and the taste measures with `measure_taste.py` of
   [readable-rewrite](../readable-rewrite/SKILL.md). Each section stays as long as before plus its fixes; explain
   each increase by the items that caused it. *Deliverable:* the table for the reading guide.
8. **Statement audit and re-pin** ([pin and ledgers](references/pin-and-ledgers.md)). A refute-first audit of every
   frozen statement against the new draft ([prompt](assets/prompts/statement-audit.md)). The pin moves only when no
   MISMATCH remains and each PAPER STRONGER is an author-approved deviation, re-audited and disclosed. Keep the old
   pinned draft beside the new one, carry the ledgers over, write the route and encoding notes, and re-check the full
   correspondence table at the new pin (`honest-publication`). Protected files of the formalization go through its
   own landing route and its orchestrator, never a direct push. ★ The author approves the re-pin.
9. **Release** ([honest-publication](../honest-publication/SKILL.md)). The reading guide lists the errata fixed, by
   ledger ID, and the proofs kept; it never says that the mathematics had no error
   ([L65](../enslopify/references/lessons-learned.md#l65)). If the release is timestamped, hash the PDF and the
   formalization at the commit that carries the pin.

**On route S** (an audit campaign instead of a formalization) the confirmed audits are the authority for what is true.
Steps 1-7 apply; step 8 becomes a re-audit of every changed statement and its consumers, an update of the list of
departures from the source, and a new frozen revision. There is no kernel claim, no correspondence table and no pin.

## Scripts and assets

- `scripts/patch_diff.py measure OLD_DIR NEW_DIR [--glob '*.tex']`: per file, the old lines changed or deleted, the
  new lines changed, and words removed, added and net; then totals. It counts; it does not judge a change.
- `scripts/patch_diff.py map OLD_DIR NEW_DIR PLACE...`: carries `file:N` or `file:N-M` from one draft to the next
  through a line alignment, marking with `~` a line that changed. A mapped place is a pointer, not evidence that the
  passage says the same.
- `scripts/apply_patches.py TREE REPORT... [--only IDS] [--skip IDS] [--dry]`: applies the `OLD:`/`NEW:` blocks of
  adjudication reports, each only if its old text occurs exactly once, and appends a row per patch to
  `PATCHLOG.md`. IDs match whole (`DEV-2` does not select `DEV-21`). It checks that the text matched, not that the patch
  is right.
- `assets/prompts/`: adjudicator, checker and statement auditor. Fill the bracketed parts.

## What this establishes and what it does not

On record: a class with evidence for every ledger item; the patch log; a check that each decided item was applied and
that nothing else changed in meaning; a refute-first audit of the frozen statements against the new draft; the measured
size of the patch. Readers and auditors are AI models; their agreement is not correctness. The kernel check establishes
the formal statements at the pin, with the listed axioms. That the paper's statements say the same rests on the
statement audit, and **that a kept printed proof is correct rests on the adjudicator's reading, not on the
formalization**, which proved the statement another way. An item classed NONE was left unchanged by judgement, with a
recorded reason. Nothing here is a human referee's report.

## Related skills

[readable-rewrite](../readable-rewrite/SKILL.md), [referee-adjudication](../referee-adjudication/SKILL.md),
[honest-publication](../honest-publication/SKILL.md), [statement-spine](../statement-spine/SKILL.md). Elsewhere:
`lean-statement-audit`, `lean-orchestrator` (the formalization side of a re-pin).
