# Draft milestones: reads, convergence, handoff, comprehension

What runs at every complete draft, when same-family rounds stop, what a polisher of another family receives, and how
an editorial pass ends. Lessons: [L49](../../enslopify/references/lessons-learned.md#l49),
[L57](../../enslopify/references/lessons-learned.md#l57), [L61](../../enslopify/references/lessons-learned.md#l61),
[L27](../../enslopify/references/lessons-learned.md#l27).

## 1. The five steps of a milestone

1. **Referee read** of the whole paper by a family other than the writers'
   ([adjudication](adjudication.md)).
2. **Author-persona read of Part I** (`assets/prompts/author-persona.md`). An agent is briefed with what the author
   values: the exemplar paper, the notation authority, the style rules and the author's recorded comments on the
   pilot and earlier drafts. It reads Part I as the author would and reports what the author will object to, with
   a verdict READY, READY AFTER LISTED CHANGES or NOT READY. Part II is open to it, to check that a proof idea in
   Part I is the actual idea.
3. **Adjudication** of every suggestion of steps 1 and 2.
4. **Fixes** through the section writers, confirmed before integration.
5. **Diff audit of every revision** (`assets/prompts/diff-audit.md`). A reviewer of another family reads the changed
   passages only, each against the previous snapshot and every place that cites it, and reports defects. The
   driver runs `compare_statements.py --strict` before the packet is frozen (statements and labels equal, nothing
   added); the auditor confirms that the frozen statements are unchanged and that the deduction of each main
   theorem still holds from them. For a deleted hypothesis or clause it searches the whole text for a use. Route S:
   it also confirms that each departure from the source is still covered by its audit.

Campaign C ran four drafts (103, 106, 108 and 113 pages). Each got a full read and each revision a diff audit; the
author fixed the sequence of final reads. **On what Part I should contain, the persona read ranked above agent
audits: where it conflicted with earlier audits, it won.** A mathematical defect an audit found still stood, and the
author overrules the persona. A full read of the next draft by a third family found different things again, so a
milestone is not repeated until nothing is left; it ends by the stopping rules below, one per loop.

Put the detail standard in every reviewer's brief. Sketches in Part I carry no constants and need not be complete:
report one only if it says something false or names a mechanism the proof does not use
([L61](../../enslopify/references/lessons-learned.md#l61)).

## 2. Convergence and stopping (L49)

One rule per loop; no loop stands in for another.

- **The same-family loop** runs only between complete drafts, on the fixes of the last draft, never in place of
  the other-family read. Each referee re-checks the previous round's items and marks new defects `[new]`. Sort
  findings into GAPS, ERRORS, STYLE and PEDANTRY, and count gaps and errors per half of the paper. **It stops** when
  those counts reach single digits and at least half the new findings are regressions from the last fixes. Campaign
  B, gaps/errors on one half over four rounds: 24/32, 7/25, 3/5, 1/6; in round 4, four of seven came from round-3
  edits. Count only completed rounds.
- **The other-family read** is required at every complete draft (step 1 above) and once more when the same-family loop
  has stopped (unless the snapshot is unchanged since the last such read), with explicit criteria: consistency with the
  authority, mathematical correctness, excess detail, missing detail, explanation of ideas, prose. It also runs scripted
  checks of displayed identities and exponent inequalities, and audits of deletions. In campaign B it made seven groups
  of principal repairs, checked 132 identities and 71 inequalities by script, found no necessary step lost in three
  deletion audits, and cut the text by 10.3%. **Count principal repairs separately from editorial ones.** It is not
  repeated within a draft.
- **The author's stop is explicit.** The counts, the passes' verdicts and a recommendation go to the author; only the
  author calls a draft final, orders another draft or releases the handoff of section 3. No count or script stops a
  campaign.

## 3. Handoff package for a polisher of another family

Send, as one pinned snapshot that passes its gate:
- the commit and its hashes;
- the build log and the gate output;
- the correspondence index (routes L and LS);
- the open findings;
- the author's criteria;
- what the polisher may change (prose, notation by counted sweeps, local proof steps with a written reason) and
  what it may not (a frozen statement, a label, a main theorem, the correspondence).

After each pass compare the statement environments with `compare_statements.py --strict`, and require a written reason
for every body whose text changed. In campaign B a reorganization moved three appendices into the main text, and 253 of
254 statement and proof bodies stayed byte-identical.

## 4. Every finding is a class

A flagged instance stands for a class ([L27](../../enslopify/references/lessons-learned.md#l27)). Each row of a
response table records the search used and the number of instances found and fixed. Renames are scripted with
`rename_sweep.py`: before and after counts per file, and a protected list (the terms a human reader uses) that no
rename may touch.

## 5. The comprehension test ends an editorial pass (L57)

Fresh readers, who have not seen the plan, explain named mechanisms from the text alone
(`assets/prompts/comprehension-test.md`). Choose the mechanisms from the hardest seams of the statements and from
where human readers struggled. Use several readers, one of another family; each reports every guess and every
figure it misread. **The pass is done when every explanation is right with no guessing**; a wrong or incomplete one
sends the packet back.
