# Integration and the mathematical check

After the roll-out, every section has been rewritten against the old versions of its neighbors. Three things remain:
the cross-section changes the writers reported, the author's global rules across the whole paper, and an
independent check that the mathematics did not change.

## Assembly

Build one tree: the old paper with every new section file copied in (the pilot sections in their final, author-fixed
form). Compile. Expect undefined references where a writer renamed a label it believed internal; the reports list
them.

## The integration editor

One writer of the same strength as the section writers, with edit rights to every section file and the appendix, and
a brief like this:

```markdown
# Integrate the rewritten sections of [the paper]

Every section of [the paper] except [approved sections] has just been rewritten for human readers by separate writers,
each against the old versions of the others. The tree [path] holds the new sections. Your job is to make them one
paper. Read TASTE.md first; it is the style authority.

1. Read every writer's report ([paths]/notes/REPORT.md). Collect every item under "Changes needed in other files" into
   `INTEGRATION.md`, one row each: file, old text, new text, source report.
2. Apply each item, unless the target section's new text already made it moot (say so in the row) or it conflicts with
   another item (resolve it by reading both sections; record the choice).
3. Compile. Fix every undefined reference and duplicate label: find where the label went in the new text, and restore
   it or update the citation.
4. Check the author's global rules across the whole paper with grep, and fix every violation: [list, e.g. brackets
   around the argument of the expectation; the standard names of objects; no constants boilerplate]. Run
   `measure_taste.py --gate --list` on the document's sources, with the metrics, words and limits the rulebook adopts
   (`--gate-on`, `--words`, `--max-defs-per-page`); fix every hit, or record in `INTEGRATION.md` why it stays.
5. Read the transitions: the end of each section and the start of the next, and every place where one section
   describes another (overviews, proof ideas, roadmaps). Make them agree with the new text. Fix notation that two
   writers chose differently for the same object, following Part I.
6. Rewrite [the parameter appendix / tables] so that each row cites the new location of its use.
7. Compile until there are no errors and no undefined references, and look at the pages you changed.

Do not rewrite sections beyond what these steps need; the section writers' text is final unless it conflicts with
another section. Do not change mathematics. Do all the work yourself; no background tasks or subagents. Report in
`INTEGRATION.md`: every item and its fate, the label fixes, the global-rule fixes, the transitions changed, and
anything you could not resolve.
```

## The mathematical check

Independent readers (another model family if possible; one per group of sections of about 30 pages), read-only, with
a brief like this:

```markdown
# Check that a rewrite preserved the mathematics

Sections [X] of [the paper] were rewritten for readability. The old text ([path]) is certified by [the certificate];
the new text ([path]) must prove the same statements with the same mathematics, at the standard of detail of
[the admired paper]: an expert can fill in every omitted step. The rewrite was allowed to replace exact constants by
suitable constants, to restructure lemmas and to leave routine verifications to the reader. Those are not findings.

For each section, compare the new text with the old and report:
1. A statement whose content changed (hypotheses, quantifiers, conclusion, dependence of constants), or a statement
   printed elsewhere that the section no longer proves exactly as printed.
2. A step that was left out and that an expert would not find routine, with what is missing.
3. A claim in the new text that is false, or not supported by the old text.
4. A constant or exponent that was rounded in a way that breaks an inequality where it is used.
5. A cited label whose consumers use something it no longer provides.

For each finding: the location in the new text, the quoted sentence, the matching place in the old text, and the
defect. Rank as BLOCKER (a changed or false claim, a broken interface) or GAP (an omitted step that is not routine).
Do not report style. If you find nothing, say so section by section, with what you compared.
```

Route each BLOCKER and GAP to the editor (or to the section's writer, if it is still available); then let the same
checker confirm the fix. A finding the editor disputes goes to the author only if the certificate cannot settle it.
