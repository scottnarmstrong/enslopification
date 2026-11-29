---
name: coarse-graining
description: Divide the closure of a Lean development's main theorem into parts and units with an owner for every declaration, select key statements with two independent readers, and write unit outlines and proof notes (detailed notes, then condensed outlines within measured word allowances) with pinned Lean links, plus summary and architecture pages, a glossary of the code's nicknames and a provenance analysis; on route LS, build the skeleton from the Lean with the paper's labels as annotations. Use on routes L and LS after the dependency graph exists, when a large formal proof must be mapped and explained before a manuscript is planned, or when such a map must be reviewed, re-cut or republished.
---

# Coarse-graining a formal proof

Reduce the closure of a main theorem, tens of thousands of declarations, to a few parts and a few dozen units that
a mathematician can read, and give each unit an outline whose every statement links to the exact Lean lines. The
map is the skeleton of everything written later. It serves **routes L and LS** of the
[campaign](../enslopify/SKILL.md); route S has no Lean (see [proof-skeleton](../proof-skeleton/SKILL.md)).

**Cut along the mathematics, place every declaration with the graph, and measure every length.** Folders and names
record the history of the code ([L6](../enslopify/references/lessons-learned.md#l6)); outlines that nobody
measured grew 4.4 times past their template ([L7](../enslopify/references/lessons-learned.md#l7)). On route LS the
skeleton comes from the Lean, never from the paper's citation graph
([L46](../enslopify/references/lessons-learned.md#l46)).

## When to use

- After [lean-dependency-graph](../lean-dependency-graph/SKILL.md) has built the graph and marked `used = 1`.
- Before [statement-spine](../statement-spine/SKILL.md) fixes the paper's statements and
  [writing-workflow](../writing-workflow/SKILL.md) writes sections: units become sections.
- When a published map must be re-cut after the graph changes, or its tables republished.

Not for: extracting the graph; natural-form statements (statement-spine); prose style (`latex-math-writing`);
auditing one declaration against a source (`lean-statement-audit`).

## Procedure

0. **Calibrate on a known case.** Run every automatic step first on an earlier formalization whose human paper is
   known, and measure: before campaign A, statement selection matched the human paper about twice as well as graph
   ranking alone, and 14 of 15 sampled summary sentences were accurate. **If none exists, calibrate on a
   hand-checked sample** (about 15 summary sentences and the top of the selection) and call it that. Never present
   an uncalibrated selection as calibrated. *Deliverable:* the comparison or the sample, and the changes it caused.
1. **Ownership and scales.** `own_and_scale.py` computes the dominator tree from the roots, each result's mass
   (its lines plus everything it dominates), and a ladder of retained results at scales M = 100 … 3,200 lines;
   every other declaration is private to one result or shared. State the folding convention with any published
   ladder. *Deliverable:* `dominators.tsv`, `ladder.tsv`, retained lists.
2. **Shared machinery.** Group the toolbox (material used from several regions) by source folder and by similarity
   of use. *Deliverable:* named toolbox groups.
3. **Parts, units, interfaces.** Cut along the mathematics, in dependency order where it allows; reuse any
   decomposition the authors made explicit; never trust a folder name without its graph. **Communities are not
   parts** ([L6](../enslopify/references/lessons-learned.md#l6)): community detection gave strong modularity, but
   every partition had a cyclic piece graph, and two pieces that use each other cannot be consecutive sections. Cut
   from dominators, the authors' work packages and reading. Write what each part hands to the next (campaign A: 8
   parts, 32 units). *Deliverable:* a unit catalogue, `declaration-units.tsv`, an interfaces page.
3b. **Route LS: the skeleton comes from the Lean** ([L46](../enslopify/references/lessons-learned.md#l46)). The
   nodes are the chain declarations matched to paper statements, plus the unmatched declarations the chain needs.
   The edges are the closure edges contracted to those nodes and transitively reduced (`skeleton.py`). Heights
   order the notes and the sections; **paper labels are annotations only.** Show the author the comparison table:
   in both, Lean only, paper only. In campaign B, 373 nodes had 1,246 reduced edges and height 18; between the
   matched statements the paper's proofs cited 125 results against 822 Lean dependencies, 60 in both. Match by
   content, not by docstring citations, and label a statement whose declaration is off the chain
   ([lean-dependency-graph](../lean-dependency-graph/SKILL.md), step 7). *Deliverable:* `skeleton-nodes.tsv`,
   `skeleton-edges.tsv`, the comparison table.
4. **Data tables.** `unit_tables.py` writes `units.tsv` (lines, declarations, `builds_on`/`used_by` at a pair
   threshold, default 25) and lists used declarations without a unit; state the counting scopes
   ([L4](../enslopify/references/lessons-learned.md#l4)). *Deliverable:* tables and a data dictionary.
5. **Key statements.** `inventory.py --candidates` writes the candidates in batches of about 25. Two independent
   readers label each (main, key, technical, bookkeeping) with a one-sentence summary
   (`assets/rollout.key-statements.example.json`); `kappa.py` reports Cohen's κ as agreement, not accuracy
   ([L8](../enslopify/references/lessons-learned.md#l8)); campaign A: 2,424 candidates, κ = 0.72, 989 selected.
   *Deliverable:* `key-statements.tsv`, the κ report.
6. **Glossary.** Translate the code's nicknames, each with a published confidence label. *Deliverable:* the page.
7. **Unit outlines and proof notes: detailed notes.** `inventory.py` writes each unit's source inventory. Pilot two
   units first; then writer → independent checker → editor for every unit (`assets/rollout.outlines.example.json`),
   each statement compared with its linked declaration; publish each unit's status (draft, compared, edited) with its
   meaning ([L32](../enslopify/references/lessons-learned.md#l32)). Notes that feed the paper's writers follow
   `assets/proof-note-template.md`: what is proved, bottom up; why the argument needs each statement; the idea; the
   estimates with their losses; Lean against paper; a vocabulary map; open questions. `check_names.py` requires
   every cited name to be on the chain or marked DEAD. *Deliverable:* inventories, notes, check reports, statuses.
8. **Condensed outlines within an allowance.** One page (about 500 words) per 4,000 Lean lines, at least 3 and at
   most 10 pages, measured **on landing** by `outline_budget.py`, one retry quoting the overrun, then a fidelity
   check against the notes (`assets/rollout.compress.example.json`). Campaign B's eight proof notes all overran
   their 4,000-word cap (4,400 to 6,200 words): cap notes too, and measure. *Deliverable:* outlines within
   allowance, measured counts, fidelity verdicts.
9. **Pages.** Unit pages with the Lean map (inventory, key statements, code dependencies, pinned links), "the proof
   in one reading", the architecture page, the provenance analysis; `gh_math.py --check` on every page.
   *Deliverable:* the published levels of detail, every link pinned to the commit.

## References

- [ownership-and-units.md](references/ownership-and-units.md): dominators, mass, scales, toolbox, cutting units,
  interfaces, the architecture page, and the route LS skeleton.
- [key-statements.md](references/key-statements.md): candidates, two readers, κ, calibration.
- [unit-outlines.md](references/unit-outlines.md): templates, review rounds and statuses, allowances, compression,
  fidelity, Lean maps, summary pages.
- [glossary-and-provenance.md](references/glossary-and-provenance.md): nickname glossaries; where the ideas come from.
- [data-tables.md](references/data-tables.md): the published tables and their counting scopes.

## Scripts and assets

| Script | What it does | Assumes | Does not |
|---|---|---|---|
| `own_and_scale.py` | Dominator tree, mass, ladder of retained results, private/toolbox/concept labels, region edges | graph with `used`; roots | choose units |
| `skeleton.py` | Route LS: contracts closure edges to chosen nodes, condenses cycles, heights, transitive reduction; compares with the paper's citations | graph with the closure marked; nodes you chose, with labels | match statements to declarations, or say an edge is a prerequisite |
| `inventory.py` | Per-unit source inventories (results by mass with pinned links, excerpts, inputs from other units); `--candidates`: key-statement batches | graph with `used`; a declaration → unit TSV; the source at the commit | give the elaborated statement (an excerpt is cut source text) or judge importance |
| `unit_tables.py` | `units.tsv`, unit pairs, unassigned used declarations, counting scopes | a declaration → unit TSV | say what a unit means |
| `lean_links.py` | Pinned links `blob/<commit>/<path>#La-Lb`; refuses branch names | paths and lines in the graph | check that a link supports a sentence |
| `gh_math.py` | Makes Markdown math render on GitHub; `--check` reports only | `$…$` math | check the mathematics |
| `kappa.py` | Cohen's κ, raw agreement, confusion table; checks labels and coverage | two readers' labels | measure accuracy |
| `outline_budget.py` | Words against the allowance from Lean lines; exit 1 if over; a rollout `check` | Markdown outlines | judge content |
| `check_names.py` | Every backticked Lean name in notes is a node on the chain, or its line says DEAD | graph with the closure marked | check that a citation supports its sentence |

Assets: `unit-outline-template.md`, `proof-note-template.md`; prompt templates in `assets/prompts/`; rollout
configurations for the driver of [writing-workflow](../writing-workflow/SKILL.md): outlines, compression,
key-statement readers.

## What this establishes and what it does not

- **Computed by the scripts:** a deterministic placement of every used declaration given the graph and the roots;
  unit tables whose numbers count what their scopes say; the contracted skeleton and its heights for the nodes you
  chose; how often two readers agreed (κ); that cited names resolve.
- **Asked of agents and reported by them:** a checker compares every numbered statement of a unit's notes with its
  linked declaration; a fidelity reviewer lists every statement of the condensed outline that the notes do not
  support. Their reports are the only record of that work.
- **Verified by the driver:** each report exists, has its minimum length and verdict line, on a frozen, hashed
  packet; the notes have the required headings and renderable math; each outline is within its word allowance
  (the example config allows 10%).
- **Verified by nothing here:** that a checker read what it reports; that the units are the right decomposition;
  that a code reference between units is a prerequisite or a reading order; that a paper statement was matched to
  the right declaration; that a "compared" or "edited" outline is correct; that κ measures accuracy; that a
  glossary label certifies correctness; that a provenance analysis shows borrowing or priority.

## Related skills

[lean-dependency-graph](../lean-dependency-graph/SKILL.md) (the graph),
[enslopify](../enslopify/SKILL.md) (the campaign) and [lean-to-manuscript](../lean-to-manuscript/SKILL.md) (route L),
[statement-spine](../statement-spine/SKILL.md) and [writing-workflow](../writing-workflow/SKILL.md) (next steps;
the rollout driver), [honest-publication](../honest-publication/SKILL.md) (status tables, wording of what was
checked); elsewhere `visual-paper`, `math-figures`, `math-paper-campaign` (`from-formalization.md`).
