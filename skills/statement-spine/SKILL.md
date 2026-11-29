---
name: statement-spine
description: Fix the statements of a manuscript's opening part (definitions, main theorems, principal statements, deduction, later lemmas) in natural form before any prose, on every route - against the Lean with a clause map (routes L and LS), or in audited groups with handoff contracts and a closure audit (route S) - freeze a small surface with the author's approval, and control later changes with a drift log. Load after the skeleton and architecture exist and before any section is drafted, or when a frozen statement or a later lemma must change.
---

# Statement spine

The spine is one document that fixes the statements of the opening part before any prose: the definitions the main
theorems need, the main theorems, the principal statements, the deduction of the main theorems from them, the later
lemmas that prove them, and the measured typeset size. Every section is written against it. **The paper claims nothing
its authority does not support. Route L: the Lean, with weaker or more natural forms allowed and stronger never. Route
S: nothing is trusted until a refute-first audit by another model family has audited it. Route LS: every statement
carries a support, `lean`, `audited` or `both`, and is held to it.** Statements take a natural form, not the source's
shape. **Freeze a small surface**: about 15–25 frozen exports, namely the main theorems, the principal statements and
the public definitions, never every statement ([L56](../enslopify/references/lessons-learned.md#l56)).

## When to use

- Routes L and LS: after the closure of the main theorem is computed
  ([lean-dependency-graph](../lean-dependency-graph/SKILL.md)) and the unit outlines exist
  ([coarse-graining](../coarse-graining/SKILL.md)). Route S: after the skeleton and architecture are chosen
  ([proof-skeleton](../proof-skeleton/SKILL.md)). Always before [writing-workflow](../writing-workflow/SKILL.md)
  drafts.
- When a frozen statement must change, or a later lemma is split, added or reworded.

Not for: one Lean declaration against a source (`lean-statement-audit`); style caps
([exposition-standards](../exposition-standards/SKILL.md), whose `check_shape.py` this skill uses); the general drift
protocol (`math-paper-campaign`); the published table ([honest-publication](../honest-publication/SKILL.md)).

## Procedure, routes L and LS

1. **Fix the authorities.** Pin the commit; name the roots of the main theorem and the dependency database; mark
   outlines and summaries as maps, never evidence; name the reader, detail standard, exemplar. Route LS: also do
   the [intake](references/spine-procedure.md#route-ls-intake). *Deliverable:* a brief section.
2. **Two independent drafts** ([L16](../enslopify/references/lessons-learned.md#l16)), preferably of different
   families (`assets/prompts/spine-drafter.md`). **Write the deduction first and count open inputs, not pages**
   ([L52](../enslopify/references/lessons-learned.md#l52)). *Deliverable:* two draft files.
3. **Reconcile** ([L5](../enslopify/references/lessons-learned.md#l5)): check every cited name against the
   closure, replace each unused one by the used declaration with the same content, map one draft to the other, list
   the author's decisions with a recommendation each (`assets/prompts/reconcile.md`). *Deliverable:*
   `RECONCILE.md`, the rulings.
4. **Write and review the frozen contracts.** Merged statements in full, every clause tagged `[clause:ID]`, with
   conventions, definitions, main theorems, deduction and the **parameter table**
   ([L53](../enslopify/references/lessons-learned.md#l53)) (`assets/SPINE-template.md`). A fresh reviewer checks
   strength both ways and ∃ against ∀
   ([L11](../enslopify/references/lessons-learned.md#l11), [L12](../enslopify/references/lessons-learned.md#l12)).
   *Deliverable:* `SPINE.md`, review, responses.
5. **Restate in natural form** ([L9](../enslopify/references/lessons-learned.md#l9),
   [L10](../enslopify/references/lessons-learned.md#l10), [L13](../enslopify/references/lessons-learned.md#l13),
   [L14](../enslopify/references/lessons-learned.md#l14), [L15](../enslopify/references/lessons-learned.md#l15)): one
   result per statement, quantifiers first, objects set up before, side conditions to later lemmas, no packaging;
   main theorems state, they do not list; the literal formal statement goes to its own section
   (`assets/prompts/natural-form.md`, `assets/SPINE-NATURAL-template.md`). *Deliverable:* `SPINE-NATURAL.md`, each
   statement a raw LaTeX environment, `check_shape.py` clean.
6. **Map every clause.** Every clause of the frozen contracts goes to a statement, a later lemma, a definition or a
   labelled setup passage; the union equals what the Lean proves; scope-sensitive clauses quote the producing
   declaration's ∃ or ∀; clauses that exist only for the formal interface are tagged. Run `clause_map_check.py`, then an
   independent review (`assets/prompts/clause-map-review.md`). *Deliverable:* map, clean check, approving review.
7. **Measure** ([L14](../enslopify/references/lessons-learned.md#l14),
   [L23](../enslopify/references/lessons-learned.md#l23)): typeset the frozen statements alone, before any prose;
   track the main theorem's page as a number with a target. *Deliverable:* pages per block.
8. **Freeze.** The author approves; record the date and SHA-256. *Deliverable:* the approval entry.
9. **Control change.** The drift protocol applies to the frozen surface only; later lemmas are editable targets
   ([freezing and drift](references/freezing-and-drift.md)). *Deliverable:* `DRIFT-LOG.md`
   (`assets/drift-log-template.md`).

Every statement and definition carries a correspondence note: its Lean declarations (`used = 1`) and the
relation DIRECT, WEAKENING, COMPOSITION, CITED or NONE, defined in
[honest-publication](../honest-publication/references/correspondence-and-statement.md#relations). **Route LS:** it
also carries the tag `[support: lean]`, `[support: audited]` or `[support: both]`, set at the intake. An `audited`
statement names no declaration and is audited as in route S; a `both` statement names its formal part and its
audited part (e.g. a sharper bound proved on paper: SHARPER).

## Route S: frozen groups

Route S has no formal contract, so no clause map. The architecture from `proof-skeleton` cuts the statements into
groups (campaign C: six), each frozen in turn (`assets/prompts/group-draft.md`, `group-audit.md`).

1. **Draft each group** in its own directory: a one-page **charter** (what the group supplies and to whom; exports
   and imports "as contracts, not guesses at labels", since other groups draft at the same time; excluded material;
   least certain edge), the statements with source lines and consumers, and a **disposition** for every source
   statement of the group: retain, rewrite, move to a lemma, merge, demote. Fewer statements is better: an auditor's
   cut stands unless the owner names a reader (campaign C: 65 statements became 53). The 15–25 target counts
   frozen exports; a set of 53 drifted at every integration ([L51](../enslopify/references/lessons-learned.md#l51),
   [L56](../enslopify/references/lessons-learned.md#l56)), so mark the group statements that are not exports editable.
2. **Audit each group alone**, refute-first, by another model family: truth and fidelity against the source lines,
   economy, shape. **Each import of the charter is recorded as an obligation**, not assumed supplied. Verdict
   FREEZE, FREEZE WITH REPAIRS or REOPEN. Suspected source errors go to the errata ledger, never repaired silently
   ([L43](../enslopify/references/lessons-learned.md#l43)).
3. **Revise, then audit the handoffs** against contracts the orchestrator writes, one row each: the quantity or
   statement, the owner group, the consumers, the exact form ([L41](../enslopify/references/lessons-learned.md#l41)).
   The handoff audit **discharges each obligation against a contract**, quoting the frozen text of owner and consumer;
   an obligation no contract meets stays open. In campaign C round 2 returned all six groups REOPEN, mostly at handoffs.
   The consumer is the best auditor ([L42](../enslopify/references/lessons-learned.md#l42)).
4. **Closure audit:** the deduction of each main theorem from the frozen text, line by line. It plays the role of
   the clause map and also gives **every premise of the deduction a proof status**: source proof audited, new proof
   written and audited (with the audit's address), or open. **An open load-bearing premise keeps the claim marked
   provisional**, or goes to the author for a repair or a narrower claim. The marker comes off only from this record,
   never because the audits ran.
5. **Version the frozen files** r1, r2, …, keeping the old ones. The author approves the final version.
6. **Hand off.** The orchestrator writes to `spine/`: `SPINE-NATURAL.md`, the approved statements of all groups
   assembled, each a raw LaTeX environment with its label, as on routes L and LS (`assets/SPINE-NATURAL-template.md`,
   Lean-only parts left out); `CONTRACTS.md`, the contracts; and `GROUPS.tsv`, one row per approved group file
   (`assets/GROUPS.template.tsv`). On route S `GROUPS.tsv` takes the place of `CLAUSE-MAP.tsv`: the rollout's
   `clause_map` variable points to it, and the review build runs `clause_map_check.py --rows-only --manifest` on it.
   The source lines and the audit behind each departure go to the register's `provenance` column.

The **drift log** has three kinds of entry: **D**, author-approved changes of substance; **T**, technical
corrections found by writers or consumers ([L42](../enslopify/references/lessons-learned.md#l42)); **R**,
reconciliation records and contracts. Natural form, the parameter table, the measure and the small surface hold
unchanged; the Lean correspondence notes do not apply.

## References and scripts

- [Drafting, reconciling and measuring](references/spine-procedure.md): contents, envelope, drafts, reconciliation,
  the route LS intake, the deduction and standalone reduction, measuring, template placeholders.
- [Natural form](references/natural-form.md): the rules with an example, main theorems, opening definitions.
- [The clause map](references/clause-map.md): ids, table, scope-sensitive and formal-only clauses, notes, review.
- [Freezing and drift](references/freezing-and-drift.md): approval, drift rules, owner reviews, later lemmas.
- `scripts/clause_map_check.py`: every frozen clause id has a row with an existing destination, none is mapped twice
  without a note, no row names an unknown clause; `--used-names`: every cited Lean name is in the closure;
  `--rows-only`: only that a row exists. `--manifest` (route S): each `GROUPS.tsv` row has its file with the stated
  SHA-256, an audit file, a FREEZE verdict. Does not read the destinations' text.
- `scripts/typeset_spine.sh`: pandoc and latexmk with the manuscript's preamble; prints total pages, and start page and
  pages per block; `-m` fails over an allowance; exit 1 on a TeX error or non-zero latexmk status; without the tools
  SKIPPED, exit 3.

Assets: the two spine templates, `clause-map-header.tsv`, `GROUPS.template.tsv`, the drift-log template,
`spine-preamble.tex`, `assets/prompts/`.

## What this establishes and what it does not

- A clean `clause_map_check.py` establishes that every frozen clause is assigned to a destination that exists and,
  with `--used-names`, that every cited Lean name is in the closure; not that the destination says what the clause
  says, nor that the clause is true.
- The clause-map review, the owner reviews, the group audits and the closure audit are recorded judgments of AI
  agents, not proof checks; agreement between drafts or reviewers is not correctness. In route S the closure audit
  checks that the frozen statements imply the main theorems, and records which premises have an audited proof.
- `used = 1` establishes that a declaration is reached from the main theorem, not that it proves the clause cited
  to it.
- Measured pages describe the typeset spine. Freezing records the author's decision; it verifies nothing.

## Related skills

[exposition-standards](../exposition-standards/SKILL.md) (caps, vocabulary),
[writing-workflow](../writing-workflow/SKILL.md) (sections written against the spine),
[cross-section-consistency](../cross-section-consistency/SKILL.md) (users of a changed lemma),
[honest-publication](../honest-publication/SKILL.md) (correspondence table),
[proof-skeleton](../proof-skeleton/SKILL.md) (the architecture the groups follow),
[enslopify](../enslopify/SKILL.md) (the campaign). Elsewhere: `math-paper-campaign`, `latex-math-writing`,
`lean-statement-audit`.
