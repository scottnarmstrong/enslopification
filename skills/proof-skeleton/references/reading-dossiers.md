# Reading the source in dossiers

The map rests on one complete reading of the source. Do it once, in parallel, with a template that forces each reader
to say what every mechanism is for. Never ask an agent to "summarize the paper": a summary repeats the source's
packaging and hides where its length comes from.

## Before the readers start

- **The toy picture** (`assets/toy-template.md`), written by the orchestrator or taken from the author's heuristic.
  Readers place every section against it. In campaign C the author's two-page toy picture framed all eight dossiers.
  The pilot and the paper's heuristic section were later written around it.
- **The shared context.** The statement of the main result, the assumptions, the hypotheses of the main step, and the
  dead-ends catalog if one exists. Keep it to what every reader needs: a few files, read in a fixed order.
- **Mechanical aids, never authorities.** These can include per-packet node lists with line ranges, cross-dependency
  lists, and the errata and findings that mention the packet. In route LS, add the Lean status of each node.
  Extract them by script.

## Packets

- Cut along the source's own section boundaries, into 6–10 packets of roughly 900–2,900 lines each. Campaign C used 8
  packets for 213 pages. With fewer agents allowed at once than packets, run waves, largest packet first; do not
  enlarge packets to fit the cap, since the cap on a packet is what one reader can hold.
- Group sections that share a mechanism even when they are far apart. In campaign C, a section proving an estimate and
  the distant section bounding how often it fails went to one reader.
- **Disjoint and complete.** No section is read twice, so no reader can lean on another's dossier. Every section is
  read. When readers run in waves, forward questions to a later reader, never another dossier's conclusions, and
  record each forwarded question in the dossier.
- One strong reader per packet, at the highest reasoning effort available, with no subagents. Readers may consult
  other sections for context, but only statements and only as needed.

## The dossier

Use `assets/dossier-template.md` and the brief `assets/prompts/reader.md`. Its rules, each answering a failure:

- **Natural form.** State results with the hypotheses really used and the conclusion a mathematician would state.
  Source packaging ("the following section specifies which earlier data give each assertion") is exactly the
  structure being replaced ([L9](../../enslopify/references/lessons-learned.md#l9)).
- **Source, interpretation, conjecture.** Mark everything (S), (I) or (C), so that the orchestrator knows what the
  source says and what the reader thinks.
- **Diagnosis is at least 30% of the dossier.** Ask, for each mechanism: what fails without it (a scenario), whether
  it is genuine or scar tissue, and what simpler mechanism might replace it. This section produced most of the
  simplification candidates that later survived audit.
- **State and history.** Which objects are carried across steps, why, and whether they could be recomputed locally.
  In campaign C one genuine delay (a defect could be repaired only several steps after it was found) generated two
  record families, three pending sets, nine special initial steps and re-tests at nine dates. The lag was genuine; the
  bookkeeping was not.
- **Interfaces by content.** Record what is used from elsewhere as the estimate actually used, not the label. Flag
  every use stronger than what the cited place proves.
- **Edges.** Every dependency, including claims made in prose, goes into the edge table for `statement_graph.py`.
- **Caps.** 3,000–4,500 words, hard cap 5,000, measured on landing. A dossier over the cap goes back once with the
  overrun quoted ([L7](../../enslopify/references/lessons-learned.md#l7)).

## What to measure from the dossiers

Run `statement_graph.py` on the merged edge tables and report:
- **Numbered statements against dependency nodes.** When most nodes are unnumbered, the logic lives in prose, and the
  new architecture must give those claims names ([L37](../../enslopify/references/lessons-learned.md#l37)).
- **The cross-citation matrix between sections.** Find the most-citing section (in campaign C, one section cited 14
  others) and the strongly connected components (a two-section cycle there).
- **The tangle.** The union of the components and the heavy citers. Compare it with where earlier readers, referees or
  a formalization stalled; in campaign C they coincided
  ([L38](../../enslopify/references/lessons-learned.md#l38)).

## Time and cost

In campaign C, eight readers took about an hour of wall-clock in parallel, and the orchestrator's map about an hour
more. While the readers run, measure the numbered layer (`tex_refs.py`) and write the brief and the statement page. The
dossiers totalled about 37,000 words. Budget the reading by the source's length; this is the cheapest phase that decides
the most.
