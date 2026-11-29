---
name: exposition-standards
description: Set and enforce the binding style rules of a manuscript written from a Lean development, from a messy manuscript, or from both (the two-part paper, an exemplar and a notation authority chosen first, word and reference caps per statement, definition chains, sketches, the global devices, terminology from the literature, the trace gate against source vocabulary, global numbering, a detail standard), with scripts that check statement shape, vocabulary, standalone compilation and pages per section after every integration. Load when writing a manuscript's style file, notation file or detail standard, briefing writers or reviewers, or checking a drafted or integrated section.
---

# Exposition standards

This skill gives the rules that make a manuscript written from a formal development or a messy source readable, each
with its number and the failure it answers, and the programs that measure them. **Every rule that can be measured is
enforced by a script after every integration; every rule that cannot gets a dedicated
reviewer** ([L1](../enslopify/references/lessons-learned.md#l1)). General prose, statements and typesetting belong to
`latex-math-writing`; this skill adds what a Lean source or a tangled manuscript makes necessary. It serves phase 4 of
[enslopify](../enslopify/SKILL.md) on every route.

## When to use

- At the start of the writing phase: choose the exemplar and the notation authority, write the style file, the
  notation file and the detail standard, configure the checks.
- In every writing and review task: brief writers with these files; run the checks on every draft and after every
  integration.
- Before the editorial pass: build the terminology table.

Not for: prose, notation and display craft (`latex-math-writing`); statement contracts and the clause map
([statement-spine](../statement-spine/SKILL.md)); the review cycle and the roll-out driver
([writing-workflow](../writing-workflow/SKILL.md)); figures (`math-figures`); the typographic pass
([referee-adjudication](../referee-adjudication/SKILL.md)).

## The rules

| Rule | Number | Enforced by | Lesson |
|---|---|---|---|
| words per statement | target 100, cap 150 | `check_shape.py` | [L9](../enslopify/references/lessons-learned.md#l9) |
| words per definition | target 120, cap 200 | `check_shape.py` | [L9](../enslopify/references/lessons-learned.md#l9), [L14](../enslopify/references/lessons-learned.md#l14) |
| main theorems | at most 250 counted tokens, formulas included, and 8 references | `check_shape.py` | [L10](../enslopify/references/lessons-learned.md#l10) |
| references or tags per statement | at most 4 (definitions 6); a range counts once | `check_shape.py` | [L10](../enslopify/references/lessons-learned.md#l10) |
| the trace gate: Lean names, "formalized", declarations, file paths, process words (route S: the source's nicknames) | none, comments included; two disclosure regions of fixed shape (the introduction's subsection on sources, the abstract's last sentences), one per file | `check_vocabulary.py` | [L28](../enslopify/references/lessons-learned.md#l28), [L45](../enslopify/references/lessons-learned.md#l45) |
| banned words, habitual phrasing | none | `check_vocabulary.py` | `latex-math-writing` |
| compilation | no errors, duplicate labels or overfull boxes | `check_section.sh` | mechanical need |
| pages | allowance per section, cap or guide; the page of the main theorem tracked | `page_report.py` | [L7](../enslopify/references/lessons-learned.md#l7), [L14](../enslopify/references/lessons-learned.md#l14), [L23](../enslopify/references/lessons-learned.md#l23) |
| numbering | global, by cross-reference; counters never redefined | review, compile | [L17](../enslopify/references/lessons-learned.md#l17) |
| hypotheses | never moved out of a statement to meet a cap | review | [L13](../enslopify/references/lessons-learned.md#l13) |

Not measurable, so enforced by the exposition review: one idea per statement; definitions by formula, never a
translation of a code structure, and every definition chain closed; dependency sentences ("By Lemma X, which bounds …,
…") instead of reference lists; one interpreting sentence after a dense estimate; sketches true but not complete; the
global devices; about one lemma per page; standard results cited exactly; terminology from the literature
([L28](../enslopify/references/lessons-learned.md#l28)); one idea per figure.

## The two-part paper

**The default structure** ([L50](../enslopify/references/lessons-learned.md#l50)). **Part I states and explains; it
never lists:** the setting, the main theorems in full, a heuristic account of why the proof works (organized by the
toy picture of [proof-skeleton](../proof-skeleton/SKILL.md)), every principal statement with the idea of its proof, and
the deduction. **Part II proves**, module by module, at referee level and not pedantically. Readers and the author
judge the argument from Part I; a referee checks Part II. Track the page of the main theorem as a number
([L14](../enslopify/references/lessons-learned.md#l14)).

## Procedure

1. **Choose the exemplar and the notation authority** before anything is written
   ([L48](../enslopify/references/lessons-learned.md#l48), [L24](../enslopify/references/lessons-learned.md#l24)).
   *Deliverables:* `EXEMPLAR.md` (by default at most about 120 lines: patterns to copy with line references, features
   not to copy; patterns, never statements), and `NOTATION.md`: the frozen table of symbols with reserved letters, a
   section of the source terms that collide with the banned words (with replacements) and the protected list of terms
   human readers use ([detail and exemplar](references/detail-and-exemplar.md),
   [terminology](references/terminology.md)).
2. **Write the style file** from `assets/STYLE-template.md`, with the numbers above, the two-part structure and an
   empty section for the author's calibration. *Deliverable:* `STYLE.md` ([style rules](references/style-rules.md)).
3. **Write the detail standard** from `assets/DETAIL-STANDARD-template.md`: the named reader; one line or a citation,
   written out, never; definition chains; the sketch template; representative cases. *Deliverable:*
   `DETAIL-STANDARD.md`.
4. **Configure and test the checks**, the trace gate first: the namespaces and markers of `check_vocabulary.py` (route
   S: the source's nicknames and process words as a pattern file), the environments and tags of `check_shape.py`, the
   allowances of `page_report.py`; plant one fault of each kind in a scratch file and see each check fail. A listed
   word that is a term of art in the field is allowed only by the author, in the project's allow file.
   *Deliverable:* the configuration files and the test output.
5. **Brief every writer and reviewer** with `STYLE.md`, `DETAIL-STANDARD.md`, `NOTATION.md`, the exemplar and
   `assets/global-devices-checklist.md`; put the sketch sentence of the detail standard into every reviewer's brief
   ([L61](../enslopify/references/lessons-learned.md#l61)).
6. **Calibrate.** Turn every comment of the author on a pilot into a rule in the calibration section of `STYLE.md` the
   same day, with what enforces it. *Deliverable:* the updated style file.
7. **Check after every integration**, and make writers run the same checks before they finish; wire them as `check`
   commands of the roll-out stages. *Deliverable:* clean output, or a guide section's measured overrun with its reason
   ([automatic checks](references/automatic-checks.md)).
8. **Review what is not measured** with a dedicated reviewer (`assets/prompts/exposition-review.md`, whose heading G
   asks the global questions and traces definition chains; set its `{{global_devices}}` variable to the checklist).
   *Deliverable:* findings with exact rewrites, each decided in a response table. End each editorial pass with the
   comprehension test of the checklist ([L57](../enslopify/references/lessons-learned.md#l57)).
9. **Build the terminology table** before the editorial pass, keeping every term a human reader uses, and add the
   retired words to the vocabulary check ([L26](../enslopify/references/lessons-learned.md#l26),
   [terminology](references/terminology.md)). *Deliverable:* `TERMINOLOGY.tsv` and a pattern file.

## Scripts

- `scripts/check_shape.py`: words and references per theorem-like environment against targets and caps (TeX, or
  Markdown with raw LaTeX environments); `--json`, `--list`. Assumes standard `\begin`/`\end` environments. Does not
  judge whether a statement is one idea.
- `scripts/check_vocabulary.py`: the trace gate. Banned words, habitual phrasing, process words, file paths, Lean names
  and project patterns in every active input, comments included, with exception regions of fixed shape (at most two
  paragraphs, no environment or list; one per file, two in all). It scans the visible text of `\href`. Assumes the
  shipped pattern files or yours. Does not see a trace that no pattern names, and does not judge terminology beyond its
  lists.
- `scripts/check_section.sh`: compiles one section with the manuscript's preamble in a temporary directory; reports
  pages, errors, undefined and duplicate labels, overfull boxes; runs the two checks above. Assumes latexmk: without it
  the text checks still run, but the result is SKIPPED (exit 3), never PASS. Does not inspect the pages.
- `scripts/page_report.py`: pages per section from the `.toc` (or `\label` pages from the `.aux`, which also gives the
  page of the main theorem) against caps and guides. Assumes a compiled document with arabic page numbers. Exact to
  within one page per section.

Assets: `STYLE-template.md`, `DETAIL-STANDARD-template.md`, `global-devices-checklist.md`, `terminology-header.tsv`,
`shape-config.example.json`, `allowances.example.tsv`, `wordlists/` (the banned-word list copied from
`latex-math-writing`, with attribution), and `prompts/exposition-review.md`.

## What this establishes and what it does not

- Passing the checks establishes that no measured mechanical fault is present: no environment over its caps under the
  stated counting rule, no listed word or pattern outside a region of the permitted shape, a clean standalone compile,
  no section over a capped allowance.
- It establishes nothing about the mathematics, nor that a statement is faithful, true or one idea, nor that a
  definition chain is closed, nor that an explanatory sentence or a sketch is true, nor that the pages look right. A
  statement under every cap can still be unreadable.
- The vocabulary check finds only what its lists name; an empty report does not mean that the terminology is the
  literature's, nor that the paper carries no trace of its source.
- The exposition review is one AI reader's judgement, not a referee's report. A comprehension test passed by agents
  is not a human reading.

## Related skills

- `latex-math-writing` (collection *math-paper-skills*, which this skill requires): writing rules, statements, proofs,
  the banned-word list, house style.
- [proof-skeleton](../proof-skeleton/SKILL.md): the toy picture that organizes Part I.
- [statement-spine](../statement-spine/SKILL.md): the statements these rules shape.
- [writing-workflow](../writing-workflow/SKILL.md): where the checks run, and the reviews.
- [referee-adjudication](../referee-adjudication/SKILL.md): editorial plans, typographic pass.
- `math-figures`: figures that express one idea. `math-paper-campaign`: the detail standard and the detail critic
  (`from-formalization.md`).
