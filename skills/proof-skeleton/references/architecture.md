# The architecture: diagnosis, state, modules, contracts

The orchestrator writes `MAP.md` (`assets/map-template.md`) alone, from the dossiers. Part 1 is the proof as it
stands. Part 2 is the proposal. Part 3 holds the decisions for the author.

## Diagnosis

First separate the **genuine complications**, properties of the problem that any proof must face (campaign C found
four), from the **causes of length**, properties of this write-up (it found seven). Only the second are redesigned.
Explain where the length and the tangle come from before proposing anything. A proposal that does not name the cause
it removes usually moves the length elsewhere. Number the causes, give each its cost in lines, and cite the
dossier evidence. The causes found in campaign C recur in long proofs:

| cause | symptom | typical cure |
|---|---|---|
| **history carried as state** | records, pending sets, special initial stages, re-tests at several dates | one dated family; everything else a function of the current state |
| **a hypothesis too weak for its consumers** | consumers recover what they need: older good events, composite objects, extra comparisons | state the hypothesis in the form consumers use, for example at several scales at once |
| **coupled tolerances** | an update whose cost cannot be paid linearly, followed by a long centering argument | hold one error to a smaller tolerance than the other, so the linear bound suffices |
| **one template proved many times** | the same covering, extension or cutoff argument with different constants | one lemma under one geometric hypothesis, cited |
| **statements stronger than any consumer uses** | long proofs of clauses nobody reads | cut to what the deduction reads; record the cut |
| **special cases at the start** | base stages with their own rules | start the general step at stage 0 with empty data |

## The state and the induction hypothesis

- **The minimal state.** List what must be carried from step to step. Everything else (masks, obstacles, pending
  sets, enlargements) is a function of the state and the data, never stored. In campaign C the state shrank to four
  objects.
- **The hypothesis as numbered clauses.** For example: (H1) the rule that builds the next stage, with its structural
  properties; (H2) where the bounds may fail, and the geometry of that set; (H3) the bounds off it; (H4) the tracked
  quantities of the toy picture; (H5) how rare or how small the exceptional part is. Your clauses will differ. Each
  clause names its producer, the module that proves it at the next stage, and its consumers. **This list is the
  interface of the whole paper.** Principal statements read clauses and produce clauses; nothing reads another module's
  internals.
- **State each clause in the strength its consumers need.** If two consumers need the same quantity at different
  scales, the clause carries both scales; this removed several hundred lines of recovery machinery in campaign C.

## Modules and contracts

- **The step as one recipe.** A composition of named operations (for example test, exclude, construct, update). Each
  operation's output is defined by the state, so the step is a single local map.
- **The step theorem by toy term.** Each principal statement supplies one term of the toy picture or handles one
  named departure. Write the list in toy order; it becomes the paper's section order for the proofs.
- **Principal statements are real interfaces.** A large block of proof establishes each one, and the deduction or
  another principal statement consumes it. Statements that are neither become lemmas inside a module.
- **The deterministic/probabilistic split.** In a probabilistic proof, state every estimate as a deterministic
  theorem whose hypotheses are an explicit list of test inequalities, plus a separate lemma bounding the probability
  that the tests fail. In campaign C this split was latent in every section; making it explicit simplified the endgame
  and later made a second main theorem cheap to state (see
  [extensions](../../enslopify/references/extensions.md)).
- **Contracts.** For each principal statement, record the clauses it reads, the clauses or estimates it produces,
  and its consumers. When groups of statements are drafted in parallel, the orchestrator writes these contracts
  itself. Parallel revisions left handoffs open until it did
  ([L41](../../enslopify/references/lessons-learned.md#l41)).
- **Unverified ideas sit behind one clause.** Put every design idea not yet confirmed behind a named clause of the
  hypothesis, with its fallback named, so that a negative verdict changes one module. In campaign C two design
  ideas came back invalid, and the fallback went in without touching any other module.
- **The toolkit once.** Shared lemmas, deterministic unless noted, each stated under one hypothesis.
- **Spend the slack, but name what must stay sharp.** Accept logarithmic and polylogarithmic losses where the bounds
  absorb them. Name the constants that feed the main gain of the step and must stay sharp.

## The endgame

Give the last stage its own short architecture:
- choose where the induction stops, as a function of what the main theorem measures;
- a comparison theorem at that stage, under explicit hypotheses;
- a proposition that those hypotheses hold (with high probability, or beyond a threshold);
- the deduction of the main theorem.

## The module table

One row per module: toy term or departure | module | clauses read | clauses produced | source sections. Every later
brief (search, statements, writers) is written against this table and the hypothesis list.

## What is deleted

List every mechanism the architecture removes, with its lines. The list is the evidence that the architecture is
simpler, and the first thing the author checks. A large deletion that rests on a reader's claim that something is
unused gets a refute-first check (search every use, by label and by content) before it enters the page estimate; in a
dry run such claims carried about 40% of the proposed deletions.
