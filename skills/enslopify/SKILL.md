---
name: enslopify
description: Run the whole campaign that takes a mathematical proof to a beautiful, checked paper, from a completed Lean development with no usable paper (route L), a long messy manuscript with no Lean (route S), or both (route LS) — choose the route, brief the author, map the proof, find its skeleton and force a modular architecture on it, search for simplifications, freeze a small surface of natural statements, write with writers, one editor and independent reviewers, reconcile, run referee and author-persona reads, and publish with exact claims. Start here when planning, resuming or supervising such a campaign, setting budgets, deciding what to put to the author, or running overnight.
---

# Enslopify: from Lean or slop to a beautiful paper

A long proof produced by agents, whether as a formal development or as a manuscript grown through repair rounds, is
correct at best and unreadable as a rule. This campaign produces the paper a mathematician wants to read: a short
heuristic part that states the main theorems and explains the proof, and a proof part built from modules with exact
interfaces, every claim checked by someone other than its writer. **The architecture of the paper is chosen, not
inherited: find the skeleton of the proof, force modularity on it, freeze a small surface of natural statements with
the author, and write against them.** Three failures dominate:
- text takes the shape of its source, whether code or tangle
  ([L9](references/lessons-learned.md#l9), [L37](references/lessons-learned.md#l37));
- text grows because nobody measures it ([L1](references/lessons-learned.md#l1),
  [L7](references/lessons-learned.md#l7));
- a statement changes in one place and not in its consumers ([L21](references/lessons-learned.md#l21),
  [L41](references/lessons-learned.md#l41)).

Everything learned in earlier campaigns is in the [lessons](references/lessons-learned.md) and the
[worked examples](references/worked-examples.md); no memory of them is needed.

## Choose the route

| route | input | the authority | the skeleton comes from | details |
|---|---|---|---|---|
| **L** | a completed Lean development, no usable paper | the Lean | the compiled dependency graph, coarse-grained | [lean-to-manuscript](../lean-to-manuscript/SKILL.md) |
| **S** | a manuscript (any quality), no Lean | nothing until audited: the source is evidence, refute-first audits decide | reading dossiers and the statement graph | [proof-skeleton](../proof-skeleton/SKILL.md) |
| **LS** | both | the Lean for what was proved; the paper for ideas | the Lean closure; paper labels are annotations only ([L46](references/lessons-learned.md#l46)) | [routes](references/routes.md) |

Partial Lean (part of a manuscript formalized) is route LS on the formalized part and route S on the rest. Say
which in the brief.

## Roles

| role | who | does | never |
|---|---|---|---|
| **author** | a person | sets goals; approves the brief, the architecture, the frozen statements and every change to them; reads the pilot and drafts; rules on scope, length, authorship | — |
| **orchestrator** (editor) | the agent running the campaign | writes briefs and contracts, integrates (the only one who edits the paper), runs checks, keeps records, decides findings, writes the morning list | writes sections itself instead of integrating; applies unadjudicated review text |
| **readers, explorers** | strong research agents | read packets once; propose and try to break simplifications | edit the paper |
| **writers** | agents of one family | write proposals for one section or group in their own directory | edit the paper or another section |
| **reviewers, auditors** | agents of another family, fresh context | read a frozen snapshot, refute first, report | edit anything; audit their own work |

**The writer and the reviewer of a packet come from different model families (if only one is available, see D8 in
[author decisions](references/author-decisions.md)), and the consumer of a statement is its best auditor**
([L42](references/lessons-learned.md#l42)).

## The campaign

Each phase ends with a deliverable; ★ marks an author decision. Details: [phases](references/phases.md).

0. **Brief.** Choose the route; measure the input; propose the decisions of
   [author decisions](references/author-decisions.md): principal results, authority, reader, exemplar paper,
   two-part structure, page target, workers, visibility, authorship. ★ Deliverables: `BRIEF.md`, a statement page.
1. **Map.** Route L, LS: [lean-dependency-graph](../lean-dependency-graph/SKILL.md), then
   [coarse-graining](../coarse-graining/SKILL.md). Route S, LS: reading dossiers and the statement graph
   ([proof-skeleton](../proof-skeleton/SKILL.md), steps 1–3).
2. **Skeleton and architecture.** The toy picture, the tangle diagnosis, the state and the induction hypothesis as
   interface, modules by toy term, departures classified ([proof-skeleton](../proof-skeleton/SKILL.md)). ★ The author
   rules on the design decisions.
3. **Pilot and simplify.** An 8–25 page pilot of the whole argument; then search rounds with paired audits until the
   stopping rule of [simplification-search](../simplification-search/SKILL.md) is met, each adopted change absorbed into
   the pilot. ★ The author agrees the pilot; the comments become binding style the same day
   ([L24](references/lessons-learned.md#l24)).
4. **Fix the standards** before the frozen statements are drafted: exemplar, two-part structure, notation authority and
   symbol table, style, detail standard, checks ([exposition-standards](../exposition-standards/SKILL.md)).
5. **Freeze the statements** in groups, each audited alone, then the handoffs between groups, then closure
   ([statement-spine](../statement-spine/SKILL.md)). ★ The author approves; later changes are drift.
6. **Write and assemble.** Part I and two pilot sections first, then the roll-out, assembled continuously from the
   frozen text ([writing-workflow](../writing-workflow/SKILL.md)). Reconcile citations between sections
   ([cross-section-consistency](../cross-section-consistency/SKILL.md)).
7. **Draft milestones.** Referee reads, an author-persona read of Part I, adjudication, a diff audit of every revision,
   typography ([referee-adjudication](../referee-adjudication/SKILL.md)). Repeat until the rounds converge. ★
8. **Publish honestly** ([honest-publication](../honest-publication/SKILL.md)).

Adding a theorem after a draft exists: [extensions](references/extensions.md). A correct draft that reads badly:
[readable-rewrite](../readable-rewrite/SKILL.md). Findings of a formalization made after the paper:
[errata-patch](../errata-patch/SKILL.md). Running agents, launches, backups,
pushes: [operations](references/operations.md). Size the campaign by
[sizing](references/phases.md#sizing-the-campaign).

Do not stop after a plan or a review when the next step is ready. Stop only for an author decision, a question
the authority does not settle, missing sources, or authority you have not been given.

## Budgets: measure, never estimate

- **Pages:** a total from measured density, allowances per section, measured after every round; over the allowance
  means not done ([L23](references/lessons-learned.md#l23)).
- **Shape:** words and references per statement, forbidden vocabulary, checked by script after every integration.
- **Passes:** done when the measured target is met and the response table is complete
  ([L2](references/lessons-learned.md#l2)).
- **Time:** by throughput of a comparable finished phase ([L44](references/lessons-learned.md#l44)).

## Overnight mode

When the author is away, continue through reversible steps, take provisional defaults, and write the morning list as
you go ([author decisions](references/author-decisions.md#overnight-mode-and-the-morning-list)). Never change a
frozen statement, publish a new kind of claim or adopt a class-2 departure overnight unless pre-approved.

## Scripts

- `scripts/init_campaign.py DIR --route {L,S,LS}`: creates the working tree of
  [phases](references/phases.md#the-working-repository) from the templates of all the skills. It writes only
  templates; it decides nothing.
- Drivers and assembler: [writing-workflow](../writing-workflow/SKILL.md). Checks:
  [exposition-standards](../exposition-standards/SKILL.md). Graphs: `statement_graph.py`
  ([proof-skeleton](../proof-skeleton/SKILL.md)), the Lean graph scripts.

## What this establishes and what it does not

The campaign produces a record: for every numbered statement, a review by an agent of another family than its writer;
for every revision, a diff audit; a decision for every finding; measured shape and length. Scripts verify what they
can count.

- **Route L:** the theorem's correctness rests on the Lean kernel check; the paper's faithfulness to the Lean rests
  on agent reviews.
- **Route S:** nothing is kernel-checked. Correctness rests on the recorded judgments of refute-first agent audits and
  on the author's reading; say so on the title page and in the introduction.
- **Route LS:** the formalized part as in route L, the rest as in route S, with the boundary stated.

No agent review replaces a human referee. Say this, in these terms, wherever the work is published.

## References

[routes](references/routes.md), [phases](references/phases.md), [author decisions](references/author-decisions.md),
[extensions](references/extensions.md), [operations](references/operations.md),
[worked examples](references/worked-examples.md), [lessons learned](references/lessons-learned.md).

## Related skills

This collection: all the skills linked above. Elsewhere: `math-paper-campaign` (packets, drift protocol, final
audit), `latex-math-writing` (prose), `manuscript-audit` (audits), `lean-statement-audit`, `math-figures`,
`visual-paper`.
