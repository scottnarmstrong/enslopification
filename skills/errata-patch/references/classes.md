# Classes, and how each item is decided

Every finding, deviation, audit note and reader point gets exactly one class. The class says what the paper gets.
Decide the class against the base draft, not the draft the ledger cites: a rewrite may already have resolved an
item, or moved it.

## The classes

| class | when | what the paper gets |
|---|---|---|
| STATEMENT | a numbered statement says more than, or other than, what the formalization proves: a constant that depends on more than the statement says, an object left unspecified, a missing hypothesis | the statement says what the formalization proves, exactly or as an immediate consequence |
| FIX | a typo, an index range, a constant's dependence inside a proof, a wrong citation, a false sentence in a proof or an overview, a genuine ambiguity | the error fixed in place, in the fewest words |
| GAP | a step a careful referee would not accept as written: an argument or hypothesis missing, or a citation that does not give what is used | the missing argument at the base draft's level of detail: a sentence or a short paragraph, a new lemma only if nothing shorter is correct; the formal proof's idea may be used, written as a mathematician writes it |
| NONE | a step only a formalization needs (traces agree on common faces, a set is nonempty, a supremum over a countable family, a measurable version, a degenerate case), once the adjudicator has checked that the paper's hypotheses and conventions cover it; or an item the base draft already resolved | no change at all; the reason, with a quote, in the report |
| KEEP-ROUTE | the formalization proves the statement another way and the printed proof is correct and complete at the paper's level of detail | no change; one line of the route and encoding notes |
| ADOPT-ROUTE | the printed route has a gap that the formal route closes more simply than a patch would, or the formal route is clearly shorter on the page for the same statement | the formal route, written as a mathematician writes it; the author decides each one |
| ENCODING | an encoding choice of the formalization (positive-integer indices, the carrier of a probability space, Borel representatives, a result stated for both signs at once), after a checked translation shows that the formal statement, read back, has the paper's hypotheses, quantifiers and conclusion | no change; one line of the route and encoding notes. If the translation loses scope or changes a conclusion (an event that holds almost surely against one that holds everywhere), the item is a STATEMENT and goes to the statement audit |
| WRITING | a reader's comment on the prose | to the writer, under the rulebook of [readable-rewrite](../../readable-rewrite/SKILL.md) |

Expect most items to be NONE, KEEP-ROUTE or ENCODING, and the statement corrections to be small: a constant that
depends on more than the statement says, an object the statement uses without naming it.

## Rules for deciding

- **A deviation is not an error.** A formal proof differs for reasons of formalization: no library source for a
  classical object, the library's function spaces, an estimate already proved elsewhere in the development, a shorter
  formal route. Ask of each deviation whether the printed proof is correct. If it is, the class is KEEP-ROUTE, however
  different the formal route.
- **KEEP-ROUTE is not done until the printed proof is checked.** The adjudicator reads it at the paper's level of
  detail. A printed proof that cites a construction the reference does not make is a GAP, and the fix is often a
  citation of the right construction, which the paper may already contain.
- **Open candidates are decided.** A finding the formalization recorded as suspected but never confirmed is read in
  the base draft: real (a class with a patch) or not (NONE, with the reason).
- **Duplicates are decided once**, with every ID listed, so each ID reaches a status in the ledger.
- **A known, accepted difference is not fixed silently.** When the author keeps a statement stronger than the
  formalization proves (for instance under a weaker regularity hypothesis), it stays a recorded
  deviation, and the correspondence table and the release say so, quoting the clauses that differ.
- **The word limit.** A fix that adds more than about 120 words is flagged LONG and needs one line on why nothing
  shorter is correct.

## Never, in a patch

- Formalization vocabulary: declaration names, file names, "formalized", "node".
- Explicit constants, or the formal proof's smallness conditions, where the paper writes `C(d, …)`.
- A new local definition or symbol where an existing one serves.
- A proof of a cited classical result.
- A retelling of the formal proof where one clause of the printed proof needs fixing.

## The adjudication report

One report per section group, so that each can be checked and applied separately:
1. a table `ID(s) | place in the base draft | class | reason and evidence | words added`, the evidence being a formal
   declaration's location or a quote from the base draft;
2. the patches grouped under `### <file>` headings in the order of the file, each in a fenced block whose first line
   carries the item IDs, then `OLD:` (verbatim, long enough to be unique) and `NEW:`, the format `apply_patches.py`
   reads;
3. `JUDGEMENT`: the items where reasonable authors could decide differently, each with a recommendation;
4. `NOTES`: one line per KEEP-ROUTE, ADOPT-ROUTE and ENCODING item, for the route and encoding notes;
5. totals per class and the words added.

## Tooling that failed

- **Prefix matching of IDs.** A lookup of `DEV-2` by prefix also finds `DEV-21`, `DEV-22`, ... and gives their rows
  the wrong text. Match IDs whole.
- **Bare vertical bars in Markdown tables.** An absolute value written `|x|` inside a cell splits the row. Write
  `\vert` in ledger cells, and parse tables with a split that skips escaped bars.
- **Line numbers across drafts.** The ledger's places cite the pinned draft. Locate items by quoted text, and carry
  places only through `patch_diff.py map`; a place marked `~` must be checked by eye.
