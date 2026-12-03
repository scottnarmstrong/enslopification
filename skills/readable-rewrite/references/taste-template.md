# The rulebook (`TASTE.md`)

The rulebook is the author's taste, written down. Every writer, editor and critic reads it, and it wins every conflict
with other style files. Each rule names its source:
- **S**: the author's own words, quoted, with the passage that drew them;
- **L**: a lesson distilled from the author's earlier feedback;
- **H**: the orchestrator's hypothesis from reading the bad text, unconfirmed.

Authority runs S > L > H. A session that contradicts an H rule deletes or rewrites it. Version the file and keep a
changelog: one line per session.

## Template

Seed a new campaign with the rules below. They are the rulebook of campaign C after its pilot (the author
approved the rewrite they produced as a whole), stated generically. Mark them H until the new author confirms them,
except where his own earlier feedback already says the same.

```markdown
# The author's taste in mathematical writing: rulebook v0 ([date])

## Standing decisions (the author, [date])
- D0. [The certificate] is the certificate of correctness, and the paper is for understanding. Standard of detail:
  [the admired paper]; an expert reader can fill in every step left out. Not "a refute-first auditor finds no gap".
- D1. Exact numerical constants may be replaced by "suitable constants" wherever their values do not matter.
  Constants that define objects (radii, windows, thresholds) may keep their values or be rounded.
- D2. Lemmas may be merged, split or restructured.
- D3. Routine verifications may be left to the reader.

## A. Sections and proofs
- A1. The idea comes first. A section opens by saying what it proves and why the paper needs it. A proof of more than
  a few lines opens with one to three sentences saying how it works; a reader who stops there knows its strategy.
- A2. The structure follows the mathematics, not the formal bookkeeping. A lemma exists because it isolates an idea or
  is used more than once. Hypotheses that only make an application formally valid (measurability, covariance, a.e.
  qualifications) are stated once, globally, or left to the reader.
- A3. Short statements: what their users need, in the simplest form that serves them. Bookkeeping goes into the proof
  or disappears.
- A4. The main line is distinguished from routine checks. The key estimate of a proof is displayed, and the text says
  it is the key estimate. Routine checks shrink to a clause ("these balls are disjoint, since their centers are far apart").
- A5. Step headers say what the step achieves ("Step 2: the mean contracts"), never a bare category ("Setting.",
  "Geometry.").
- A6. The text before the first subsection is only the overview: what the section proves, why, and how. Definitions,
  conventions and notation begin inside the first subsection.
- A7. A model computation before the general case, when the general case perturbs a clean identity (campaign C
  opened its hardest section with one step of its construction in a simplified model).

## B. Paragraphs
- B1. Display the mathematics. A paragraph that carries several nontrivial inline formulas is a defect: display the
  key formulas and say the rest in words.
- B2. Introduce notation where it is needed, not in bulk. A paragraph that defines more than about three new symbols
  is a defect.
- B3. No exact constants unless their values matter: "a slightly larger annulus", "a suitable dimensional constant",
  round values chosen for readability.
- B4. One idea per sentence. Chains of "as ..., hence ..., so ..., since ..." are a defect.
- B5. Say in words what a statement says before stating it.

## C. Sentences
- C1. No defensive or ledger-like sentences ("We make no claim that ...", "so the forward reference is not circular",
  "which suffices", "empty sums are zero").
- C1a. No boilerplate about constants ("C and c denote constants which depend only on d and may change from line to
  line"). When the dependence matters, say it in the statement.
- C2. No meta-commentary on the logic of the document or of the formalization: circularity, where something "is
  placed", which proof "fixes" a constant.
- C3. Fixed phrasing for recurring statement shapes ("there exist constants c, C such that ...").
- C4. The notation of [the notation authority].
- C5. Words for simple facts: "far apart compared with their radii", not the inequality, when only that is used.

## D. Calibration
- Good: [the admired paper, with the passages to read]; [the approved parts of this paper].
- Bad: [three passages of the current text, with pages].

## The author's answers to writers' questions
(One line each, quoted, after each session.)

## Changelog
- v0 ([date]): seeded from [sources].
```

## What campaign C's author added after the pilot

These were his specific comments; they show the kind of rule a pilot critique produces. Rules of this kind are
author-specific; do not seed them into another author's rulebook unless he says the same.
- "Please use brackets for the expectation, always": `\E[X]`, never `\E X`.
- The standard name of an object in its field, not a shortened one.
- Move the conventions paragraph from before the first subsection into it (A6).
- Drop the boilerplate about constants (C1a).
- On the writers' questions: the doubled length "seems ok"; constants that define objects "can also be rounded";
  defined nicknames for constructions are fine; a lemma that states each construction, attributes every error term
  to its source and describes a routine iteration in words without carrying it out has "perfect level of detail";
  statements that refer to another statement's hypotheses ("the hypotheses of Proposition X hold in this ball") are
  fine.
