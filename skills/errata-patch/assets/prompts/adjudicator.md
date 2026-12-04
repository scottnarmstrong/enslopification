# Adjudicate the findings of the formalization for [the paper]: [GROUP] ([SECTIONS])

- **The base draft** ([N] pages, approved by the author): `[BASE]/` (sections in `[BASE]/sections/`, PDF
  `[BASE]/build/[main].pdf`). [What it is: e.g. a rewrite of the pinned draft for human readers, under the rulebook
  `[TASTE]`.]
- **The formalization** proves [what]. It followed **the pinned draft** (`[PINNED]/`); the ledger places cite that
  draft's line numbers. Source, read only: `[FORMAL]/` (frozen statements in `[FROZEN]/`). Map from the paper's labels
  to declarations: `[MAP]`. Ledgers: `[LEDGERS]`.
- [If an earlier attempt exists:] **The earlier sync** (`[EARLIER]/`) followed the formalization everywhere. It is not
  the base: its texts are candidate wording for the fix of a genuine error or gap, used only when they satisfy the
  rules below.

The new draft is **the base draft plus a minimal patch**. You decide, item by item, what the patch is for your
sections. The author has approved these rules:

1. **Statements.** Every numbered statement says what the formalization proves, exactly or as an immediate
   consequence: hypotheses, quantifiers, and what each constant depends on. [Recorded exceptions, never to be "fixed":
   …]
2. **Errors** (typos, index ranges, constant dependence, citations, false sentences in proofs or overviews): fixed in
   place, in the fewest words.
3. **Real gaps** (a step a careful referee would not accept as written): the missing argument at the base draft's
   level of detail, normally one sentence or a short paragraph, a new lemma only if it cannot be avoided. The formal
   proof's idea may be used, written as a mathematician writes.
4. **Steps that only a formalization needs** (a routine verification an expert supplies): no change (NONE), once you
   have checked that the paper's hypotheses and conventions cover the step. A genuine ambiguity is a FIX.
5. **Proof routes.** If the formalization proves a statement another way and the printed proof is correct, the printed
   proof stays (KEEP-ROUTE). Adopt the formal route (ADOPT-ROUTE) only when the printed route has a gap that it closes
   more simply than a patch would, or when it is strictly shorter on the page. A KEEP-ROUTE is not decided until you
   have checked that the printed proof is correct and complete at the paper's level of detail; if it is not, the item
   is a GAP.
6. **Encoding choices** (index sets, carriers, representatives): ENCODING, no change, but only after you have read
   the formal statement back and checked that it has the paper's hypotheses, quantifiers and conclusion; give the
   one-line note. If the translation loses scope or changes a conclusion (almost surely against everywhere), the item
   is a STATEMENT.
7. **Never** write formalization vocabulary (declaration or file names, "formalized", "node"), replace `C(d, …)` by
   explicit numbers, add local definitions where an existing symbol serves, or prove a cited classical result.
8. **Length.** A fix adding more than 120 words is flagged LONG, with one line on why nothing shorter is correct.

## Your input

`[INVENTORY]/[GROUP].md`: for each of your files, the ledger items, audit notes and reader points, with what the
earlier attempt did. Reader comments on the prose are WRITING: record them, do not decide them. Items about another
group's file: decide them anyway and name the file.

## Your task

For every item (decide duplicates once, with all their IDs):
1. Locate it in **the base draft**: `file:line` and a short quote. If the base draft already resolved it, the class is
   NONE; quote how.
2. Decide the class (STATEMENT, FIX, GAP, NONE, KEEP-ROUTE, ADOPT-ROUTE, ENCODING, WRITING) with a one-line
   reason and the evidence: the declaration's location in the formal source, or the base draft's text.
3. For STATEMENT, FIX, GAP and ADOPT-ROUTE: the exact patch, `OLD` (verbatim from the base draft, long enough to be
   unique in its file) and `NEW`, in the paper's notation and voice, correct against the formalization. Count the
   words added.
4. For KEEP-ROUTE: one line on why the printed proof is correct, and the line for the route and encoding notes.
5. For an open candidate: decide first whether the issue is real in the base draft.

Read the formal source wherever an item turns on what is true. You are read-only.

## Your report (your final message)

1. A table `ID(s) | base place | class | reason / evidence | words added`.
2. The patches under `### <file>` headings, in file order, each in a fenced block: first line the item IDs, then a
   line `OLD:`, the old text, a line `NEW:`, the new text.
3. `JUDGEMENT`: items where reasonable authors could decide differently, each with your recommendation.
4. `NOTES`: the lines for the route and encoding notes (KEEP-ROUTE, ADOPT-ROUTE, ENCODING).
5. Totals per class and the total words added.
