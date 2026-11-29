# Reader brief: one packet of the source, read once

## The project

The source `{{source}}` proves {{main_result}}. The author wants it replaced by a **much better, modular proof**. The
first milestone is a short pilot of the whole argument, organized around the toy picture in `{{toy}}`. The pilot will
depart from the literal text wherever that buys real simplicity, so it is essential to understand what each mechanism
is really for.

You are one of {{n_readers}} readers. Each reads a disjoint packet of sections, **once**. No one else will read your
sections in this phase, so your dossier is the orchestrator's only view of them. Read them completely and carefully.

## Read first, in this order

1. `{{toy}}`: the toy picture. It frames everything.
2. {{shared_context}}: the statement of the main result, the assumptions, the main step's hypotheses.
3. `{{dead_ends}}`: approaches known to fail, if the file exists. It shows which difficulties are real.

## Your packet

Sections {{sections}} ({{lines}} lines). Aids, if present, are mechanically extracted and never authorities over the
source: {{aids}}. These may include a node list, cross-dependencies, and known errata and findings.

You may read other sections for context, but only what you need, and statements rather than proofs: other readers own
them.

## Rules

- Write exactly one file, your dossier, `{{out}}`. Edit nothing else. Run no git write command, no build and no
  subagent.
- Follow `{{template}}`. **Target 3,000–4,500 words, hard cap 5,000** (as `wc -w` counts). Be quantitative: exponents,
  scales, sizes, counts. Give line references as `file:start-end`.
- Mark what you write:
  - **(S)** what the source states;
  - **(I)** your interpretation;
  - **(C)** your conjecture or suggestion.

  Never paper over a step you cannot follow: give the line and say what is missing.
- State results in **natural form**: the hypotheses really used, and the conclusion a mathematician would state. Do
  not copy the source's packaging, which often lists or defers.
- Record every dependency edge you find in the edge table of the template, including claims made in unnumbered prose
  that a proof relies on.
- The most valuable part is the **difficulty diagnosis**. For each complicated mechanism, say:
  - what genuine difficulty it handles, and what goes wrong without it;
  - whether it is real, or scar tissue: patches from repair rounds, needless generality, bookkeeping, duplicated
    arguments, statements stronger than their consumers need;
  - what simpler mechanism might replace it.

## Final message

Keep it short:
1. the dossier path and its word count;
2. five lines summarizing your sections;
3. your three most important simplification candidates, one line each;
4. anything blocking, or any suspected serious error.
