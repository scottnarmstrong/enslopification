# The writer brief

Copy the template below into the campaign as `BRIEF.md`, fill the bracketed parts once for the paper, and let the
launcher fill the placeholders (`WORKDIR`, `SECFILES`, `SECNAME`, `PART_RULES`, `SECTION_EXTRA`) per section with a
Python `str.replace`, never with `sed` (it turns `\r` of `\ref` into a carriage return).

What each part is for:
- **The situation** tells the writer why the text is bad (the process), so that it does not take the old text as a
  model of what the author wants.
- **The model to imitate** is the approved pilot, once it exists. Before the pilot, name the paper the author admires.
- **Find your interface** makes the writer compute its own contract by grep, so the orchestrator does not have to
  hand-list labels for every section.
- **Write from the plan** forbids sentence-by-sentence editing. Keep this paragraph verbatim.
- **Do all the work yourself** prevents background subagents, which a headless session kills when it ends.
- **The report** feeds the integration editor (changes in other files, with old and new text) and the author (up to
  five questions).

## Template

```markdown
# Rewrite one section of [the paper] for human readers

## The situation

The paper is "[title]" ([N] pages).
- Its mathematics is certified by [the Lean formalization | the independent audits], except for the confirmed errata
  listed in [ledger, at revision], which this rewrite carries as listed in `ERRATA-CARRIED.md`. Report any other error
  you find.
- Agents wrote it under refute-first correctness audits and page budgets, and nothing in that process stood for a
  human reader. The result is dense, formalization-shaped prose: no ideas stated, exact constants everywhere,
  notation introduced in bulk, walls of inline mathematics, and sentences about the document's own logic.
- [Once the pilot exists:] Sections [X] were rewritten by the method below. The author's verdict: "[his words]".
- **You rewrite SECNAME** (`SECFILES`). Other writers rewrite the other sections in parallel.

Write the way a strong mathematician writes for colleagues: someone who has read [the admired paper] should *want* to
read it.

## Files

- **Your working copy** is `WORKDIR/paper/`. Edit only `SECFILES` in its `sections/`.
  - Compile with `bash WORKDIR/paper/build.sh` (errors, pages, undefined references, overfull boxes).
  - Look at your rendered pages before you finish (`pdftoppm -r 80 -f N -l N -png WORKDIR/paper/build/<main>.pdf
    WORKDIR/notes/pg`, then read the PNG). The author reads the PDF, not the source.
- **The model to imitate:** [the approved pilot sections, and their writers' reports].
- **The old paper, read-only:** [path]. [Which sections are approved and do not change.]
- **Style authority:** `[path]/TASTE.md`. Where it conflicts with anything else, TASTE.md wins.
- **Whole-paper tables, binding:** `[path]/LETTERS.md` (one meaning per letter: check it before you choose a letter,
  and report any new one) and `[path]/PARAMETERS.md` (every parameter and smallness condition, fixed once; never
  shrink a parameter inside a proof).
- **The register for proofs:** [the admired paper, path]. Read several of its proofs and notice how they open, what
  they display, what they leave out, and how they name their steps.
- **Your notes and report** go in `WORKDIR/notes/`. Write nothing outside `SECFILES` and `WORKDIR/notes/`.

## The standing decisions (from TASTE.md)

- **D0.** [The certificate] is the certificate of correctness, and the paper is for understanding. The standard of
  detail is [the admired paper]'s: an expert can fill in every omitted step.
- **D1.** Replace exact constants by "suitable constants" wherever their values do not matter.
- **D2.** Merge, split or restructure lemmas freely inside your section.
- **D3.** Leave routine verifications to the reader.
- [The author's newest global rules, one line each.]

## Method

1. **Understand first.** Read your section and everything it cites, until you understand the argument as a
   mathematician would. Then write `notes/UNDERSTANDING.md`, at most one page: what the section does and why the paper
   needs it; the ideas; which steps are the heart of each proof, and which are routine.
2. **Find your interface.** The statements printed elsewhere that your section proves (they must be proved exactly as
   printed), and every label of your section that other files cite (grep each `\label` in the other files; each must
   survive with what its consumers use). Write the list in `notes/PLAN.md`.
3. **Plan.** Continue `notes/PLAN.md`: the new structure, statement by statement; what is merged, split, moved into a
   proof or omitted as routine; how each section-opening and proof-opening paragraph will go.
4. **Write from the plan.** The old text is a correctness reference, not a draft to polish. Do not copy its sentences;
   editing it sentence by sentence keeps its shape, and its shape is the problem. Write each proof as you would
   explain it to a colleague who will check the details: first the idea; then the argument, with the estimates that
   carry it displayed; routine checks compressed to a clause or omitted.
5. **Check.** Compile and look at every page of your section. Reread it as a reader who has just finished Part I. Run
   through the rules of TASTE.md one by one against your text, and run `python3 [path]/measure_taste.py --list
   WORKDIR/paper/sections`; fix every hit in your files or say in the report why it stays. Check that every claim
   you kept is still true.
6. **Report** in `notes/REPORT.md`.

Do all the work yourself, in this session. Do not launch background tasks or subagents: they are killed when the
session ends, and their results are lost.

## What you must preserve

- Statements printed elsewhere that your section proves are proved exactly as printed.
- Labels that other files cite survive, with what their consumers use.
- **Do not edit any other file.** If another file must change to fit yours, say exactly what in the report, quoting
  the old text and giving the new.
- **No new mathematics.** You may drop exact constants (D1), restructure (D2) and omit routine steps (D3). A step that
  an expert would not find routine must stay, briefly if possible. Report any error or gap with its location and
  evidence.
- The paper's macros and notation. Do not edit the macro file; define a new macro in your section and report it.
- **Length:** there is no page budget. Do not pad. Spend words on explanation wherever it helps the reader.

PART_RULES

SECTION_EXTRA

## Report (`notes/REPORT.md`)

- The new structure in a few lines, and the page count before and after.
- Every interface change, label by label, with the consumers checked.
- What you omitted as routine, with a pointer to where the old text has the detail.
- Every change needed in other files, with the file, the old text quoted and the new text.
- Mathematical doubts, errors or gaps you found.
- Up to five places where you were unsure what the author would want.

Take the time the work needs. Quality matters more than speed.
```

## The part rules

For a section of the expository part (outline, heuristics, main statements, proof ideas):

```markdown
## Part I rules
- Part I is read before Part II and must stand on its own. Part II proves its statements.
- Keep the mathematical content of every numbered statement and labeled display exactly (hypotheses, quantifiers,
  conclusions, dependence of constants, labels). You may improve a statement's wording when its content is unchanged;
  list every such change in the report, old and new side by side.
- The text around the statements is yours to rewrite completely.
- [Approved sections] do not change; agree with them and do not repeat them.
- Part II is being rewritten in parallel: describe its proofs by their mathematics and by labels, not step numbers.
```

For a section of the proof part:

```markdown
## Part II rules
- Part II proves the statements of Part I for readers who have read Part I. Do not repeat Part I's heuristics at
  length; recall in a sentence what a cited object is for when that helps.
- [The pilot sections] in your working copy are final: cite their new labels. Other sections are being rewritten in
  parallel: cite their labels, which survive, and not their step numbers.
```

`SECTION_EXTRA` carries what the pilot reports require in this section (a consumer whose label moved, an undefined
symbol a pilot writer found), and for a heuristic section, a line on its role ("the reader's first view of the whole
proof: it must be the most readable section of the paper").
