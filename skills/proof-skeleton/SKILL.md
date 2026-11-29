---
name: proof-skeleton
description: Find the skeleton of a long proof and force a modular architecture on it, from a messy manuscript, a Lean development or both — read it once in capped dossiers against a toy picture of the proof, measure its statement-level graph and locate the tangle, write the minimal state and the induction hypothesis as the interface, cut modules with exact contracts, classify every departure from the source, put the design choices to the author, and agree an 8–25 page pilot before any paper is written. Use at the start of any campaign whose proof is long, tangled or untrusted, and whenever a draft's structure must be redone.
---

# Finding the skeleton of a proof

A long proof written by agents, or grown by repairs, hides a short argument under bookkeeping. The paper you will
write follows the architecture you choose here, so choose it deliberately, from a measured map, before anyone writes
prose. **Every module must supply one term of a toy picture of the proof or handle one named departure from it; a
module that does neither is scar tissue to be deleted or merged.** The induction hypothesis (or the list of
hypotheses the main step preserves) is the interface: each module reads named clauses and produces named clauses, and
no module reads another's internals ([L37](../enslopify/references/lessons-learned.md#l37),
[L38](../enslopify/references/lessons-learned.md#l38)).

## When to use

- Route S (a manuscript, no Lean): always, before any statement is frozen.
- Route LS (both): after the Lean closure exists; build the skeleton from the Lean's dependency structure and use the
  paper's labels only as annotations ([L46](../enslopify/references/lessons-learned.md#l46)).
- Route L (Lean only): [coarse-graining](../coarse-graining/SKILL.md) produces the units; use steps 1, 4–8 here to
  turn them into an architecture with a minimal interface.
- When a finished draft must be restructured.

Not for: extracting a Lean graph ([lean-dependency-graph](../lean-dependency-graph/SKILL.md)); freezing statements
([statement-spine](../statement-spine/SKILL.md), next); searching for simplifications at scale
([simplification-search](../simplification-search/SKILL.md), which runs on this skill's map); prose
(`latex-math-writing`).

## Procedure

1. **Write the toy picture first.** One or two pages: the few quantities the proof tracks, the recursion or inequality
   chain they obey at the idealized level, the endgame that turns the final bounds into the theorem, and the list of
   known departures from the toy (rare bad events, degenerate regions, rough data, weaker bounds than the toy assumes).
   If the proof does not iterate (a reduction, a compactness argument, a construction), the toy is the governing
   argument: its named inputs, its output, and why the one gives the other. Take it from the author's heuristic if one
   exists; otherwise derive it from the introduction and the main step, mark what is unknown, and revise it once after
   the dossiers, telling the author what changed. *Deliverable:* `TOY.md`. The readers will place every section against
   it.
2. **Read once, in disjoint packets.** Split the source along its own section boundaries (defaults: 6–10 packets of
   900–2,900 lines, fewer for a small input; a longer section is split at a subsection); give each to one strong reader
   with the dossier template ([reading dossiers](references/reading-dossiers.md), `assets/dossier-template.md`). No
   section is read twice; at least 30% of each dossier (a default) is the difficulty diagnosis (genuine difficulty or
   scar tissue, with a scenario of what fails without the mechanism). *Deliverable:* capped dossiers (3,000–5,000 words
   each).
3. **Measure the structure.** Record every citation and every unnumbered claim a proof relies on as an edge
   (`statement_graph.py`). On a LaTeX source, `tex_refs.py` gives the numbered layer at once; run it before step 2, to
   cut the packets along the tangle, and add the readers' edge tables for the unnumbered layer. Tabulate each section:
   lines, nodes, numbered statements, outgoing citations, cycles, and any formal or audit status. Find strongly
   connected components between sections and the sections that cite most others; inspect each cycle, since a forward
   pointer in a remark is not a use. In campaign C, 68 numbered statements carried 1,069 nodes, one section cited 14
   others, and a two-section cycle sat in the block where the earlier formalization had stalled. *Deliverable:* the
   counts, the cycles and the cross-citation matrix.
4. **Diagnose the length and the tangle.** Name each source of length with its cost in lines: history carried as
   state, a hypothesis stated too weakly so that consumers rebuild what they need, tolerances coupled that could be
   decoupled, one template proved many times, statements stronger than any consumer uses
   ([architecture](references/architecture.md#diagnosis)). *Deliverable:* the diagnosis section of `MAP.md`.
5. **Propose the architecture.** The minimal state carried from step to step (derived objects are functions of the
   state, never stored); the induction hypothesis as numbered clauses (for a proof that does not iterate, the named
   inputs of the governing argument); the step as one recipe; the step theorem organized by toy term; in a
   probabilistic proof, a deterministic/probabilistic split for every estimate; the toolkit stated once; the endgame;
   what is deleted. Put every unconfirmed idea behind one named clause with its fallback. Mark every
   **principal statement**: a large block of proof establishes it and the
   deduction or another principal statement consumes it. *Deliverable:* the architecture section of `MAP.md`
   (`assets/map-template.md`).
6. **Classify every departure.** Each change from the source is class 0 (repackaging), 1 (re-proof of the same
   strategy) or 2 (new mechanism, needs the author), recorded in the new-mathematics ledger and checked against the
   dead-ends catalog, the errata and known counterexamples ([departures](references/departures.md)).
   *Deliverable:* `NEW-MATH.md`.
7. **Put the design choices to the author.** One entry per genuine choice: the options, what each costs and keeps
   (constants, tails, generality), the recommendation. Never trade away quantitative information the author values
   without asking ([L39](../enslopify/references/lessons-learned.md#l39)). *Deliverable:* the decisions section of
   `MAP.md`, and the rulings.
8. **Write the pilot.** The shortest document that makes the whole argument checkable by the author: the state, the
   induction hypothesis, the step by toy term, the endgame, the strategy paragraph (by default 8–25 pages)
   ([pilot and sizing](references/pilot-and-sizing.md)). It absorbs every change the simplification search adopts,
   and the author agrees its final version. Estimate the paper's length from measured density. *Deliverable:* the
   pilot and a page estimate with a range.

Steps 2–3 can run without the author; step 7 and the pilot wait for the author's rulings (in overnight mode, for
provisional defaults marked as such). Then run
[simplification-search](../simplification-search/SKILL.md) on the map and the pilot, and freeze the interfaces with
[statement-spine](../statement-spine/SKILL.md).

## References

- [reading dossiers](references/reading-dossiers.md): packets, the template, reader briefs, what to measure.
- [architecture](references/architecture.md): diagnosis categories, the state and the hypothesis, modules and
  contracts, the deterministic/probabilistic split, the endgame, worked principles.
- [departures](references/departures.md): classes, the ledger, the dead-ends catalog, errata, author rulings.
- [pilot and sizing](references/pilot-and-sizing.md): what the pilot contains, how the author reads it, page
  estimates.

## Scripts and assets

| Script | What it does | Assumes | Does not |
|---|---|---|---|
| `tex_refs.py` | Reads LaTeX sections (one file each); writes every `\ref` as an edge from the statement whose environment or proof contains it, and a label-to-section map for `statement_graph.py`; reports undefined and duplicate labels | one file per section; statements in theorem-like environments | see unnumbered claims; tell a forward pointer in a remark from a use (inspect every cycle before reporting it) |
| `statement_graph.py` | Reads and merges TSVs of edges (`source target kind location`; a dependency given twice counts once) with labels mapped to sections by a map, a regex or both; counts every mapped label as a node; reports unplaced nodes (exit 1 with `--fail-on-unplaced`); prints counts, strongly connected components of the section graph, the cross-citation matrix and the most-cited and most-citing sections; exit 1 if a cycle exists and `--fail-on-cycle` | the readers recorded edges, including unnumbered claims | check that an edge is a real mathematical use |

Assets: `dossier-template.md`, `map-template.md`, `new-math-template.md`, `toy-template.md`, and the reader brief
`prompts/reader.md`.

## What this establishes and what it does not

- `statement_graph.py` computes exactly what the edge table says: counts, cycles, the citation matrix. It does not
  find edges the readers missed, and a cycle in citations is not necessarily a circular proof.
- The dossiers and the map are agents' and the orchestrator's readings of the source. They are maps for finding
  things, not evidence: a dossier saying a step is sound has not verified it.
- The architecture is an editorial and mathematical choice. Its correctness is established later, by the statement
  audits, the proofs and their reviews; the author's agreement with the pilot records a decision, it proves nothing.

## Related skills

[enslopify](../enslopify/SKILL.md) (the campaign), [simplification-search](../simplification-search/SKILL.md),
[statement-spine](../statement-spine/SKILL.md), [coarse-graining](../coarse-graining/SKILL.md) (the Lean analogue of
steps 2–3), `manuscript-audit` (auditing a manuscript's correctness), `math-paper-campaign` (packets and the drift
protocol).
