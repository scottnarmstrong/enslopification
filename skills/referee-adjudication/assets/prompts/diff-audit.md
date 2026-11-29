# Audit of the changes between two drafts: {{title}}

Read-only, fresh context. You are an independent auditor who works refute-first. The packet {{packet}} holds the
previous snapshot (`previous/`), the revised snapshot (`manuscript/`) and the list of changes made
(`changes.md`: the response tables of the revision). Authority: {{authority}}.

## Task

1. **Diff every changed file** against its previous copy (`diff`, or Python `difflib` if the shell is restricted).
   For each changed passage decide whether it is correct, and whether it is consistent with every place that cites
   it. Report defects only. Passages not in the diff are out of scope; say which files you did not diff.
2. **Frozen statements.** `build.txt` in the packet holds the driver's `compare_statements.py --strict` run on the
   two snapshots: every CHANGED, REMOVED or ADDED statement and every LABEL-REMOVED or LABEL-ADDED key it lists is a
   defect unless `changes.md` records the change and its reason; an exit status 0 shows only that the statement
   texts and label keys are equal. Check that the main theorems ({{main_theorems}}) and every other frozen statement
   are unchanged, and that the deduction of each main theorem still holds line by line from the statements it cites.
3. **Deletions.** For every deleted hypothesis, clause or step, try to refute the deletion: search the whole text
   for a use, explicit or implicit, and report every use you find, or state that there is none and which places you
   checked.
4. **New or moved material.** Check each new sentence outside the statements: true, false or unsupported, with
   evidence. Check that every new condition on a constant is in the table of constants.

## Report, at most 3000 words

`Sources consulted:` first (files diffed, files not diffed, anything you could not open). Then a verdict, `SETTLED`
(no defect) or `OPEN`, and a numbered list of defects, each marked BLOCKING or MINOR and VERIFIED or SUSPECTED, with
the location, the evidence and the smallest repair; then the list of places checked. Print the report as your final
answer (do not write files). The last line is `Verdict: SETTLED` or `Verdict: OPEN`.
