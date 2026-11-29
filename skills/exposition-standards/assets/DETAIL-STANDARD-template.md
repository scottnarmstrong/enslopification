# Detail standard for <manuscript>

Binding for every writer, reviewer and critic.

**Reader:** <a named kind of reader: their field, what they know (list the standard tools), and
"checks each step with pen and paper in reasonable time">.

A page allowance comes with every task: **over the allowance = not done** (for a section marked
as a guide: complete at this standard, no padding, measured length reported with its reason).

## One line, or a citation

- <standard tool of the field> — cite <author, title, theorem number>.
- <standard tool of the field> — cite <...>.
- Geometric series; constant bookkeeping (one sentence on what a constant depends on);
  measurability; passing between equivalent formulations.
- Cases identical by symmetry (axes, signs, orientations, conjugation); a second instance of an
  argument already given.

This holds even where the authority proves these facts from scratch (routes L, LS: the Lean; route
S: the source). Cite the exact statement used (number, hypotheses), checked against the source
before it is written.

## Written out

- Every estimate specific to this construction, with the mechanism that makes it true: what is
  small, why, and which loss it pays for.
- <the construction-specific steps of this proof, one line each>.
- The order in which parameters are chosen whenever a later choice depends on an earlier one;
  every claimed uniformity (in <the parameters of this proof>).
- Exact identities on which cancellations rest.
- Every place where the authority or an audit showed the source wrong or incomplete: the corrected
  statement, without its history.

## Definition chains

- Trace every principal object through its definitions, down to objects the reader knows.
- A sum has its index set and its summands. An equation has its data and its normalization.
- A remainder used recursively has an initialization and an update.
- "Produced by the construction" does not close a chain: references may defer existence and
  estimates, never meaning.

## Sketches (Part I)

One sentence of role; three to six sentences naming the mechanism (what is small, what cancels,
which step carries the weight); one pointer to the proof. No constants, no undefined noun, no
claim the proof does not use. A sketch must be true, not complete; a reviewer reports only a
sketch that says something false or names a mechanism the proof does not use.

## Never

- Lean names, formal artefacts, or the formalization's packaging (routes L, LS: structures bundling
  a construction with its properties, records, tables, case splits that exist for the proof
  assistant); route S: the source's nicknames and the traces of its repair rounds.
- Several variants of one lemma for different users; "for completeness" passages; constants
  whose value is never used.
- History ("it turns out", "the original approach"), process language, hedges that the authority
  settles.

## Representative cases

Where the Lean checks one pattern many times (each degree, channel, axis, block type), or the
source repeats one, prove one case, say why the others are identical, and (routes L, LS) record
the formal check in the correspondence table. Never for a main estimate.

## Statement counts and proof length

About one numbered lemma per page in the proofs. A proof that needs more than three pages is
split at a genuine intermediate statement, or its allowance is renegotiated with the editor
before drafting, not after.
