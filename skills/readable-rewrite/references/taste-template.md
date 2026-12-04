# The rulebook (`TASTE.md`)

The rulebook is the author's taste, written down. Every writer, editor and critic reads it, and it wins every conflict
with other style files. Each rule names its source:
- **S**: the author's own words, quoted, with the passage that drew them;
- **R**: a reader the author designates (a co-author, a referee), quoted, with the passages and counts the reader gave;
- **L**: a lesson distilled from the author's earlier feedback;
- **H**: the orchestrator's hypothesis from reading the bad text, unconfirmed.

Authority runs S > R > L > H, but **an R rule that conflicts with any existing rule goes to the author first**
([second readers](#rules-from-a-second-reader)). During a rewrite the rulebook overrides the presentation defaults of
other style files (word caps, setup outside statements); frozen content, approved interfaces and labels keep their
authority. A session that contradicts an H rule deletes or rewrites it. Version
the file and keep a changelog: one line per session.

## Template

Seed a new campaign with the rules below: the rulebook of campaign C after its pilot, with later rules the author
accepted, stated generically. Mark them H until the new author confirms them,
except where his own earlier feedback already says the same. Rule IDs are stable; later sessions add, never renumber.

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
- A1. The idea comes first. A section opens by saying what it proves and why the paper needs it, not by listing its
  subsections. A subsection opens with its purpose or its main result, not with notation or conventions. A proof of
  more than a few lines opens with one to three sentences saying how it works.
- A2. The structure follows the mathematics, not the formal bookkeeping. A lemma exists because it isolates an idea or
  is used more than once. Shared conventions (measurability, divergent sums, measurable selections) are stated once
  for the whole paper. Every mathematical hypothesis, exceptional set and quantifier stays in its statement; a
  routine verification is omitted only after checking that the hypotheses imply it; a measurability, locality or
  independence fact that a proof uses as an input stays, with its argument when the argument is not routine.
- A3. Short statements: what their users need, in the simplest form that serves them.
- A4. The crux of a long proof is named once, in its opening ("the heart of the proof is Step 2"). After that the text
  says what each display gives; never "this is the key estimate" or "this is the main step". Routine checks shrink
  to a clause ("these balls are disjoint, since their centers are far apart").
- A5. Steps are marked `\emph{Step k.}`, the number only; what the step shows, when it needs saying, is the next
  sentence. A step proves one estimate or one reduction; a step that needs sub-steps is a lemma; a proof shorter than a
  page has no steps.
- A6. The text before the first subsection is only the overview: what the section proves, why, and how.
- A7. A model computation before the general case, when the general case perturbs a clean identity.
- A8. Say how the argument goes once. A proof's opening does not repeat the section's; a result is not announced in
  several places.
- A9. Parameters are fixed before the estimates that use them, in one block, in the order of their quantifiers.
  Smallness conditions are collected in one table, with the statements that use them; no proof shrinks a parameter
  fixed earlier.

## B. Paragraphs and displays
- B1. Prose says what is about to be shown, the display shows it, and the prose after it draws the consequence. A
  paragraph with about fifteen or more inline formulas is rewritten: display the main formula, say the rest in words.
- B2. Introduce notation where it is needed, not in bulk. A paragraph that defines more than about three new symbols
  is a defect.
- B3. No exact constants unless their values matter: "a slightly larger annulus", "a suitable dimensional constant".
- B4. One idea per sentence. Chains of "as ..., hence ..., so ..., since ..." are a defect.
- B5. Say in words what a statement says before stating it.
- B6. One display holds one statement. Separate estimates go in separate displays, never bundled with `gather`,
  `aligned` or "and".
- B7. A display is numbered only if it is cited.
- B8. Inline fractions are slashed (`\nicefrac` or the paper's macro); built-up fractions only in displays.

## N. Names, letters and constants
- N1. Local definitions per page (`\coloneqq` and its relatives), measured, at or below the exemplar's density.
- N2. An object that a formula writes in a few symbols (a translated cube, an index `m-k`) is written out, not named.
- N3. No second name for an object that has one. When a cited result uses other letters, translate at the call site.
- N4. A new name only for an object that an argument of several lines uses at least three times. Never name a number
  or scale used once, a term of a chain (label the display and write "the first term on the right side of (…)"), or a
  quantity bounded once and dropped.
- N5. One letter, one meaning in the whole paper, from a letter table built before the writing.
- N6. A constant is addressed by its dependence, `C(d,λ)`, or by the display it comes from. No serial numbering
  (`C_1, C_2, C_1'`), no role subscripts, no acronym for a class of objects (write its hypotheses into the statements
  that use it). [Whether one sentence "constants may change from line to line" is allowed is the author's decision;
  without it, two constants in one estimate are `C` and `C'`.]
- N7. Each decoration has one meaning in the whole paper (bar, tilde, bold, calligraphic); a temporary object gets
  none.
- N8. An object is introduced where it is first used: an object a statement needs is introduced in the statement
  ("there exist random variables X, Y such that ..."), notation immediately before its first use, never a paragraph
  of definitions before a result. An abbreviation (a short name for an expression) is not introduced inside a
  statement (C6). A definition never refers to a constant "chosen in the proof below": the lemma states existence.

## C. Sentences and words
- C1. No defensive or ledger-like sentences ("We make no claim that ...", "so the forward reference is not circular",
  "which suffices", "empty sums are zero").
- C2. No meta-commentary on the logic of the document or of the formalization.
- C3. Fixed phrasing for recurring statement shapes ("there exist constants c, C such that ...").
- C4. The notation of [the notation authority].
- C5. Words for simple facts: "far apart compared with their radii", not the inequality, when only that is used.
- C6. Every constant's dependence is in the statement. A result adapted from a reference says so in a sentence before
  the statement. No abbreviation is defined inside a statement, and no "Moreover" joins its items.
- C7. Avoid "key", "recall", "already", "cost" for a loss in an estimate, and "put" or "set" to introduce an object
  ("let"). Name an object for its mathematics, not for its role in the proof; check a new term against the literature.

## Calibration
- Good: [the admired paper, with the passages to read]; [the approved parts of this paper].
- Bad: [three passages of the current text, with pages].

## The author's answers to writers' questions
(One line each, quoted, after each session.)

## Changelog
- v0 ([date]): seeded from [sources].
```

`scripts/measure_taste.py` counts what can be counted (N1, B1's threshold, B7, B8, A5's form, C7's words, N6's serial
constants): run it on the old text for the baseline and gate every integrated draft on it
([L62](../../enslopify/references/lessons-learned.md#l62)).

## What campaign C's author added after the pilot

These were his specific comments; they show the kind of rule a pilot critique produces. Rules of this kind are
author-specific; do not seed them into another author's rulebook unless he says the same.
- "Please use brackets for the expectation, always": `\E[X]`, never `\E X`.
- The standard name of an object in its field, not a shortened one.
- Move the conventions paragraph from before the first subsection into it (A6).
- Drop the boilerplate about constants: no sentence that constants may change from line to line.
- On the writers' questions: the doubled length "seems ok"; constants that define objects "can also be rounded";
  defined nicknames for constructions are fine; a lemma that states each construction, attributes every error term
  to its source and describes a routine iteration in words without carrying it out has "perfect level of detail";
  statements that refer to another statement's hypotheses ("the hypotheses of Proposition X hold in this ball") are
  fine.

<a id="rules-from-a-second-reader"></a>
## Rules from a second reader

The author may ask another expert (a co-author, a referee) to critique the writing. Ask for the critique as
instructions for the writers, with line-cited examples and counts, and take it in four parts
([L63](../../enslopify/references/lessons-learned.md#l63)):
1. **Conflicts with the rulebook first**, each with both texts, the rulebook rule's source tag and boxes for the
   author to tick. The author decides each; when he keeps his own rule, record what replaces the practice the reader
   objected to (N6's bracket is an example).
2. **New rules with their evidence**, recorded with source R.
3. **The main point, measured** against the exemplar (for over-definition: local definitions per page, objects named
   by letters, letters with several roles, numbered constants).
4. **Rules already in the rulebook but not applied.** Written rules that no script measures are not followed
   ([L1](../../enslopify/references/lessons-learned.md#l1),
   [L62](../../enslopify/references/lessons-learned.md#l62)).

Then build the whole-paper letter and parameter tables before any writing, run `measure_taste.py` on the old text,
and report the same measures after the rewrite. The reader may recount them, so produce them by script. What a reader
still finds after a rewrite is usually what no script counted.
