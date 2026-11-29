# Routes: what changes with the input

All three routes run the same campaign: brief, map, skeleton, pilot, frozen statements, writing, draft milestones,
publication. They differ in what is trusted, where the skeleton comes from, and what the reviewers check against.

## Route L: Lean only

- **Input:** a completed formal development at a pinned commit, with its verification record. Any informal text is
  at most a source of ideas.
- **Authority:** the Lean. Outlines, summaries and the graph are maps for finding things in it.
- **Map:** the compiled dependency graph and the closure of the headline theorems
  ([lean-dependency-graph](../../lean-dependency-graph/SKILL.md)). Then parts and units, key statements and unit
  outlines ([coarse-graining](../../coarse-graining/SKILL.md)).
- **Skeleton:** the units become modules. Use [proof-skeleton](../../proof-skeleton/SKILL.md) steps 1 and 4–8 to
  write the toy picture, choose the minimal interface and cut the principal statements. The Lean's file layout
  records its history, not its mathematics ([L6](lessons-learned.md#l6)).
- **Statements:** natural form, with a clause map showing that the frozen statements carry exactly what the Lean
  proves ([statement-spine](../../statement-spine/SKILL.md)).
- **Reviews check against** the Lean declarations each statement rests on.
- **Publication:** a correspondence table pinned to the commit, and the kernel check named separately from the
  agent reviews ([honest-publication](../../honest-publication/SKILL.md)).
- Details: [lean-to-manuscript](../../lean-to-manuscript/SKILL.md). Worked example: campaign A.

## Route S: manuscript only

- **Input:** a manuscript of any quality, often long, written or repaired by agents. Also any errata, earlier audit
  reports, the author's heuristic notes, and a list of approaches known to fail.
- **Authority:** none is given. The source is evidence. Formal results quoted second-hand (in errata or reports)
  are evidence too: route LS needs the development itself. A statement is trusted only after an independent
  refute-first audit has checked it. Record every suspected error in an errata ledger, and never repair one silently
  ([L43](lessons-learned.md#l43)).
- **Map:** one complete reading in disjoint dossiers against the toy picture, and the statement graph built from the
  readers' edge tables ([proof-skeleton](../../proof-skeleton/SKILL.md)).
- **Skeleton:** the full [proof-skeleton](../../proof-skeleton/SKILL.md) procedure, then
  [simplification-search](../../simplification-search/SKILL.md). Expect to change the mathematics. Every departure
  is classified and ledgered, and class 2 needs the author.
- **Statements:** frozen in groups. Each group is audited alone. Then the handoffs between groups are audited, then
  the closure ([statement-spine](../../statement-spine/SKILL.md#route-s-frozen-groups)). There is no clause map
  against a formal contract. The closure audit plays its role: the deduction of each main theorem from the frozen
  statements, checked line by line.
- **Reviews check against** the frozen statements, the source lines named in the provenance column, and the audits
  that confirmed each departure.
- **Publication:** say plainly that nothing is formally verified. Say what was audited and by whom, and keep a list of
  the departures from the source.
- Worked example: campaign C.

## Route LS: both

- **Input:** a formal development and a paper, each suspect: the Lean may prove a different statement, and the paper
  may describe a different proof.
- **Authority:** the Lean for what was proved; the paper for ideas, organization and exposition.
- **Map and skeleton:** **from the Lean first.** Take the closure, the units and the interfaces from the formal
  development, and use the paper's labels only as annotations on that skeleton. In campaign B, a skeleton built from
  the paper's section structure had to be rebuilt from the Lean, because the paper's labels did not match what was
  formalized ([L46](lessons-learned.md#l46)).
- **Mismatches** between the paper and the Lean are evidence. Record each one. Never align the paper with the Lean by
  editing a statement without the drift protocol.
- **The paper carries no trace of the formalization:** no declaration names, no file paths, no "formalized as". A
  script gate checks it before every integration. The correspondence between the paper and the Lean is kept in a
  separate table ([L28](lessons-learned.md#l28), [L45](lessons-learned.md#l45)).
- **Publication:** the formalized part as in route L, the rest as in route S, with the boundary stated in the
  introduction.
- Worked example: campaign B.

## What changes, skill by skill

| skill | route L | route S | route LS |
|---|---|---|---|
| lean-dependency-graph, coarse-graining | yes | no | yes |
| proof-skeleton | steps 1, 4–8 on the units | all steps | all steps, Lean first |
| simplification-search | optional | yes | on the informal part |
| statement-spine | clause map against the Lean | frozen groups with audits | both |
| writing-workflow | reviews against the Lean | reviews against frozen text and source | both |
| honest-publication | kernel check + reviews | audits only, said plainly | both, boundary stated |

**Never drop, on any route or size:**
- the statement page; natural-form statements frozen with the author's approval, and the drift protocol;
- writers and reviewers of different families; for every section the owner, mathematical, fresh-reader and
  prose-truth reviews, with response tables;
- measured length; the shape, vocabulary, trace and compile checks after every integration;
- a routed-inputs check of every citation between sections;
- a disclosure that names each kind of checking separately;
- routes L and LS: the compiled closure and the pinned correspondence table; routes S and LS: the departures ledger
  and the refute-first audits of every adopted change.
