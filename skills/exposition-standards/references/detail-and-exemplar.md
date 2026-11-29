# The exemplar, the notation authority and the detail standard

All three are fixed before the first section is written, and all three go into every writing and review task. The
order matters: the exemplar fixes the shape of the opening part, the notation authority fixes the symbols, and the
detail standard fixes what is written out. Pilots then calibrate them with the author
([L24](../../enslopify/references/lessons-learned.md#l24)).

## The exemplar

Choose one or two published papers whose exposition the manuscript should imitate, and record what to copy in
`EXEMPLAR.md` (at most about 120 lines): each pattern with a line or page reference into the exemplar, then the
features not to copy. In campaign A the model was a standard monograph's presentation of the method; it fixed the
order of the opening part: the objects, the inductive step, the multiscale theorem, the deduction of the main
theorem, the constructions.

Patterns worth recording are concrete:

- the object is introduced by its formula before any theorem about it;
- a transformation is displayed as an operation that a reader could compute;
- a sentence explains why new coordinates are needed before they are introduced;
- each scale or parameter gets one sentence on its job;
- exact identities are kept apart from estimates;
- norms are defined by explicit sums and suprema;
- the inductive step states its input, its output and the recursion of the parameters;
- the base case comes before the iteration;
- constants and the order of their choice are recorded once, in order;
- the gain or cancellation that drives each estimate is named.

**Copy patterns, never statements.** The exemplar is an expository precedent, not a mathematical input; no estimate
of the manuscript may rest on it. Measure the exemplar with the manuscript's own shape checker before calling it a
model of length: a good exemplar can still have statements far over the caps, and those go under "not to copy". Check
every bibliographic detail of the exemplar (chapter, theorem number, edition) against the source before the notes cite
it. Writers read `EXEMPLAR.md` and the exemplar itself; reviewers compare passages with it.

## The notation authority

Name one authority for symbols, often the exemplar or an earlier paper by the same authors, and freeze a table of
symbols from it in `NOTATION.md` (template in [enslopify](../../enslopify/SKILL.md)): symbol, meaning, defining
section, and **reserved letters** for named constants, scales and indices
([L48](../../enslopify/references/lessons-learned.md#l48)). It goes into every writer's brief. In campaign B seven
sections drafted in parallel produced 23 symbols with two or more meanings (one letter had four), 8 used before
definition and 5 objects defined twice, and a later pass made 19 renames across 358 occurrences. Each shared object has
one owner; a new symbol is checked free in every file before it is used or a rename is proposed. A symbol is a finding
when it has two meanings, or when two symbols name one object.

## The detail standard

`math-paper-campaign` (reference `from-formalization.md`, "Write a detail standard before writing") gives the general
form: what is one line or a citation, what is written out, what never appears, and representative cases. Start from
`assets/DETAIL-STANDARD-template.md` and add the following.

- **Name the reader.** Not "an expert" but a kind of reader: their field, the standard tools they know, and that they
  check each step with pen and paper in reasonable time. Every list below is decided against that reader.
- **The authority proves everything; the paper does not.** A formal development proves Gaussian integration, expansion
  criteria or a reconstruction theorem from scratch; a messy manuscript reproves textbook facts at length. The paper
  cites them, with the exact statement used, checked against the source. The detail standard says so in one sentence.
- **Written out: what the construction owns.** List the steps specific to this proof by name, so that a writer cannot
  treat one as routine: every estimate specific to the construction with its mechanism (what is small, why, which loss
  it pays for); the order of choices whenever a later choice depends on an earlier one; every claimed uniformity; the
  exact identities on which cancellations rest; every place where the authority or an audit showed the source wrong.
- **Never: the source's packaging.** Routes L and LS: structures that bundle a construction with its properties, the
  code's bookkeeping objects (receipts, ledgers, certificates, records), case splits that exist for the proof
  assistant, several variants of one lemma for different users, hedges that the Lean settles. Route S: the
  nicknames and repair traces of the source.
- **Representative cases point to the check.** Where the Lean (or the source) repeats one pattern for every degree,
  axis or block type, the paper proves one case and says why the others are identical. Never for a main estimate.
- **Counts.** About one numbered lemma per page in the proofs; a proof longer than three pages is split at a genuine
  intermediate statement or its allowance is renegotiated before drafting.

<a id="definition-chains"></a>
### Definition chains

([L14](../../enslopify/references/lessons-learned.md#l14).) In campaign B a revision and its reviews missed gaps in the
definitions of the central objects for four rounds; a fresh reader then found a sum without its index set, a
remainder without its initialization and directional derivatives whose coordinate was not specified.

- Trace every principal object through its definitions, down to objects the reader knows.
- A sum needs its index set and its summands.
- An equation needs its data and its normalization.
- A remainder used recursively needs an initialization and an update.
- **"Produced by the construction" does not close a chain**: references may defer existence and estimates, never
  meaning.

A reviewer traces the chains first; then a fresh reader reads the text with nothing else.

### Sketches in Part I

([L61](../../enslopify/references/lessons-learned.md#l61).) Template: one sentence of role; three to six sentences
naming the mechanism; one pointer to the proof; no constants; no undefined noun. **A sketch must be true, not
complete.** In campaign C an auditor read the proof ideas of Part I as claims, asked for literal events and constants,
stayed open for four rounds and turned Part I into a compressed Part II. One sentence in the brief settled it:
sketches carry no constants and need not be complete; report only a sketch that says something false or names a
mechanism the proof does not use. Put this sentence, and the detail standard, into every reviewer's brief.

### A detail critic

A fresh reviewer whose only job is the detail standard finds what the mathematical reviews do not: passages that spend
a page on measurability while the key estimate gets one line. Give it the detail standard, the section and its
allowance, and ask for dispositions (keep, shorten to a sentence, expand) with exact replacement text.
