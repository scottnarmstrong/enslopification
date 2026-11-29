# Freezing, drift, and the later lemmas

## Freezing

The author approves the spine; agents do not freeze it. Before asking, have ready: the natural spine, the review
that answers to the route (routes L and LS: a clean `clause_map_check.py` run and the clause-map review with its
responses; route S: the group audits, the handoff audit and the closure audit), the measured pages and shape, and
the list of decisions with recommendations. Record the approval in the campaign brief with the date and the SHA-256
of the approved file (route S: of each versioned file r1, r2, …, old versions kept).

**Freeze a small surface**: about 15–25 frozen exports, namely the main theorems, the principal statements and the
public definitions they use ([L56](../../enslopify/references/lessons-learned.md#l56)). A larger frozen set drifted: in
campaign C the assembler logged 5–7 drifted statements at each integration with 53 approved
([L51](../../enslopify/references/lessons-learned.md#l51)); mark the rest editable. In a formalization campaign the
orchestrator had frozen 54 theorem statements and 280 definitions, and one defect set off a cascade of versioned
successors across 14 files. In campaign A the frozen surface was about twenty statements, and only changes that
touched it went to the author (four drift-log entries in three days). From then on the natural spine is the authority
for statements and the frozen contracts remain the record it must cover (routes L, LS). Writers typeset the frozen
statements faithfully; they may improve wording only where the mathematics is unchanged, and they report a problem
instead of fixing it ([writing-workflow](../../writing-workflow/SKILL.md)).

## Changes to a frozen statement

**The drift protocol applies to the frozen surface only.** Follow the drift protocol of `math-paper-campaign`
(reference `shared-controls.md`, in the collection *math-paper-skills*): stop the affected work, record old and
proposed text, find every dependent, route the question to the author, re-review, reintegrate. Reshaping for
readability is drift too. Add the following.

- **Evidence is a declaration** (routes L, LS): the `used = 1` declarations, with file:line at the pinned commit, and
  what each fixes. An outline or a summary is not evidence. In route S the evidence is source lines and the audit
  that confirmed the change.
- **Strength is checked in both directions**
  ([L11](../../enslopify/references/lessons-learned.md#l11)). A statement weaker than the authority breaks the
  author's approval and may starve a consumer. In campaign A the detailed main theorem, as first written, said that
  data with the required properties exist, not that they are the objects constructed; its owner rejected it on
  correctness.
- **The author decides.** The old text, the new text, the reason and the evidence go to the author; nothing changes
  before approval. In overnight mode never change a frozen statement: queue it with the evidence on the morning list
  ([L35](../../enslopify/references/lessons-learned.md#l35)).
- **Every occurrence changes.** Search the spine, the sections, the introduction, the parameter table and the
  deduction for the old wording; a final search finds the lines a first pass missed.
- **The clause map follows** (routes L, LS): update the rows of the changed clauses, re-run `clause_map_check.py`, and
  have the owner re-check. In route S the changed statement's group and its consumers are re-audited.
- **Scope moved is not scope lost, if recorded.** When a main theorem is rewritten so that some conclusions are no
  longer packaged into it, record that they remain separately proved results cited in the deduction, and log the
  change as part of the approved shape.

Keep every entry in the drift log (`assets/drift-log-template.md`): old text, new text, change of content in which
clause, reason, evidence, who found it, dependents re-checked, rows of the clause map changed, status. Entries are
never rewritten; a correction is a new entry. Route S has three kinds: D (author-approved change of substance), T
(technical correction found by a writer or a consumer) and R (reconciliation record or contract).

## Owner reviews

Give every principal statement one owner: a reviewer who reads the manuscript in order up to the statement before
opening any source, then maps each clause to the spine and the authority and tries to break it. It judges (i) correct
against the spine and the authority, in both directions; (ii) understandable from the text before it; (iii) serves
the statements that use it. The review cycle is in [writing-workflow](../../writing-workflow/SKILL.md); the owner
catches drift the writer did not declare.

## The later lemmas are editable targets

Later lemmas can be split, added, removed or reworded as the proofs are written. Each change needs:

- a drift-log entry giving its source and its consumer (no approval, unless it changes a frozen statement or an
  opening definition);
- the clause map updated, if the lemma carries a frozen clause, and the check re-run;
- the users of the lemma in other sections checked against the new text
  ([cross-section-consistency](../../cross-section-consistency/SKILL.md)).

In campaign A one pilot section first used two inputs as hypotheses with no statement to cite; the revision states
them as labelled lemmas matching the Lean ([L19](../../enslopify/references/lessons-learned.md#l19)). Another pilot
omitted a bound on a constant that the Lean carries; the bound was added to the definition and propagated to the
opening part and the parameter table. Every input a proof uses is a labelled statement that exists, or a written
request to the section that must prove it. A writer who needs a lemma that does not exist adds it as a target with
its source, and the log records it.

## Hypotheses do not move to meet caps

A cap is met by splitting a statement or defining objects earlier, never by moving a hypothesis into the surrounding
prose ([L13](../../enslopify/references/lessons-learned.md#l13)). In campaign A, hypotheses moved from lemmas into
prose were restored inside the statements after the referee round. Treat a hypothesis moved into prose as drift: the
clause map must still point to the statement that carries it.
