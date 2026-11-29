---
name: lean-to-manuscript
description: Run route L of an enslopification campaign — a completed Lean development and no usable paper — to a natural-language manuscript that claims nothing the Lean does not prove; map the compiled dependency graph, coarse-grain it, turn the units into a modular architecture, freeze natural statements with a clause map against the Lean, write and review against the declarations, and publish with a pinned correspondence table. Use when the input is a formal development (with or without a draft paper, see route LS), when planning or supervising such a campaign, or when a manuscript must be checked against its Lean.
---

# Route L: from a Lean development to a manuscript

A completed formal proof settles the correctness of its formal theorem. It does not give a reader a proof they can
follow. Route L produces that text: a manuscript a mathematician can read and check by hand, which claims nothing the
Lean does not prove, and which says exactly what was checked, by whom and how. **The Lean is the only authority;
outlines, summaries and the graph are maps for finding things in it, and the paper's architecture is chosen for the
reader, not copied from the code.** The campaign itself, with its phases, roles, budgets and author decisions, is
[enslopify](../enslopify/SKILL.md). This skill says what is specific to the Lean.

## When to use

- The input is a formal development at a pinned commit, with a verification record.
- A draft paper exists as well: use route LS ([routes](../enslopify/references/routes.md#route-ls-both)). The
  skeleton comes from the Lean, and the paper's labels are annotations only
  ([L46](../enslopify/references/lessons-learned.md#l46)).
- A finished manuscript must be checked against its Lean.

Not for: formalizing a paper in Lean (`lean-orchestrator`); auditing one declaration against a source
(`lean-statement-audit`); a manuscript with no Lean ([enslopify](../enslopify/SKILL.md), route S).

## What changes on route L

1. **Brief.** The statement page gives the formal statement verbatim, a commentary in words, and the statement in
   ordinary mathematics compared definition by definition with the Lean, with explicit nonclaims. Publish it first;
   in campaign A it was the first page published, before any outline. *Deliverable:* `statement.md`.
2. **Map from the compiled build, never from source text.** Extract declarations and references from the compiled
   files, attribute auxiliary constants to their owners, mark the closure of the headline results, and compare it with
   any usage record the authors publish ([lean-dependency-graph](../lean-dependency-graph/SKILL.md);
   [L3](../enslopify/references/lessons-learned.md#l3), [L4](../enslopify/references/lessons-learned.md#l4)).
   Routes that the main theorem does not use are not evidence
   ([L5](../enslopify/references/lessons-learned.md#l5)). *Deliverable:* the graph and a report of what it does and
   does not check.
3. **Coarse-grain along the mathematics.** Parts and units owning every declaration in the closure; key statements
   chosen by two independent readers; unit outlines measured on landing
   ([coarse-graining](../coarse-graining/SKILL.md)). Folders and names record the history of the code
   ([L6](../enslopify/references/lessons-learned.md#l6)). *Deliverable:* the map at several levels of detail.
4. **Turn the units into an architecture.** Write the toy picture of the proof; choose the minimal interface (the
   hypotheses the main step preserves); make each principal statement supply one term of the toy picture
   ([proof-skeleton](../proof-skeleton/SKILL.md), steps 1 and 4–8). The Lean's interfaces are often bundled records:
   state the clauses a reader needs, not the record. ★ The author approves the architecture.
5. **Freeze statements in natural form, with a clause map.** Every clause of the formal contracts gets a new home: a
   principal statement, a definition or a later lemma ([statement-spine](../statement-spine/SKILL.md)). The first
   spine of campaign A was faithful and Lean-shaped, and was rejected
   ([L9](../enslopify/references/lessons-learned.md#l9)). A main theorem that lists labels passes faithfulness
   reviews and fails readers ([L10](../enslopify/references/lessons-learned.md#l10)). Quantifiers and strength are
   settled by the Lean, not by the natural reading ([L11](../enslopify/references/lessons-learned.md#l11),
   [L12](../enslopify/references/lessons-learned.md#l12)).
6. **Write and review against the declarations.** Writers keep a correspondence table per section; mathematical
   reviewers compare every statement and proof step with the declarations it rests on, and settle every finding by
   reading the Lean ([writing-workflow](../writing-workflow/SKILL.md)). Take every constant from the Lean, and
   collect every smallness condition in one ordered table ([L53](../enslopify/references/lessons-learned.md#l53)).
7. **No trace of the formalization in the paper.** No declaration names, no file paths, no "formalized as". A gate
   script checks it at every integration; the one exception is a provenance paragraph of fixed shape
   ([exposition-standards](../exposition-standards/SKILL.md);
   [L45](../enslopify/references/lessons-learned.md#l45)). Plan the length for complete arguments: in campaign B,
   removing every pointer to the code took the draft from 86 to 163 pages.
8. **Publish the correspondence separately.** A table pinned to the commit, each row classified as exact,
   specialization, ingredient or sharper on the page, with its status on the chain; association is not equivalence
   ([honest-publication](../honest-publication/SKILL.md)).

Everything else (the pilot, the standards, the roll-out, reconciliation, draft milestones, overnight mode) is as in
[enslopify](../enslopify/SKILL.md).

## Sizing

Choose the column of [sizing](../enslopify/references/phases.md#sizing-the-campaign) by the size of the closure of the
main theorem; the numbers of campaigns A and B are in the [worked examples](../enslopify/references/worked-examples.md).

## Scripts

The graph scripts are in [lean-dependency-graph](../lean-dependency-graph/SKILL.md), the outline checks and the name and
skeleton scripts (`check_names.py`, `skeleton.py` for route LS) in [coarse-graining](../coarse-graining/SKILL.md), the
clause-map check in [statement-spine](../statement-spine/SKILL.md), the correspondence check in
[honest-publication](../honest-publication/SKILL.md). The working tree: `init_campaign.py DIR --route L`
([enslopify](../enslopify/SKILL.md)).

## What this establishes and what it does not

The correctness of the *theorem* rests on the Lean kernel check of the formal development. The faithfulness of the
*manuscript* to the Lean rests on agent reviews, independent of the writers but not of each other's training, and on
the clause map and the correspondence table, whose scripts check names and locations, not truth. Nothing here
replaces a human referee's reading, or checks that the formal statement expresses the intended mathematics
(`lean-statement-audit`). Say this, in these terms, wherever the work is published.

## Related skills

[enslopify](../enslopify/SKILL.md) (the campaign), [lean-dependency-graph](../lean-dependency-graph/SKILL.md),
[coarse-graining](../coarse-graining/SKILL.md), [proof-skeleton](../proof-skeleton/SKILL.md),
[statement-spine](../statement-spine/SKILL.md), [honest-publication](../honest-publication/SKILL.md);
`lean-statement-audit`, `math-paper-campaign` (its `from-formalization.md` is the short version of this route).
