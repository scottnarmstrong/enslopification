# The referee round: reports, adjudication, application, confirmation

Campaign A ran this round on its complete first draft: three referees, adjudication of every suggestion against the
text and the Lean, application by the section writers, and confirmation before integration. It yielded about 80
suggestions; roughly 5% went to the author and 6–12% were rejected. On route S the same round runs against the
frozen statements, the source lines and the audits (see the authority below).

## 1. Referee reports

- **One frozen snapshot.** Freeze the whole draft, compiled PDF and sources, with `make_packet.py` of
  `writing-workflow` (a manifest of SHA-256 hashes). Every report and adjudication names that snapshot. Writers who
  apply the results locate places by quoted content, not only by line number.
- **Scopes.** Give each referee a scope that one reading can cover completely: in campaign A, Part I and two halves
  of the proofs. Each referee has the whole snapshot, to check what its scope cites, and reports on its scope only.
- **Models.** A family other than the writers' and, where you can, more than one model.
- **Format** (`assets/prompts/referee.md`): sources consulted and coverage first; an overall assessment; numbered
  suggestions, each with category, location, problem, why it matters and the exact change; what the referee
  recomputed and found consistent; the last line `Suggestions: N`, which feeds the completeness check below.
- **Coverage statements matter.** A text that every referee only spot-checked was read closely by nobody.
- **Reviewers print their reports.** Read-only reviewers asked to write a file fail silently; the driver saves
  standard output and checks a minimum length ([L22](../../enslopify/references/lessons-learned.md#l22)). Run with
  `assets/rollout.referee.example.json`.

## 2. Adjudication

Referees find real gaps; their fixes are often wrong in detail
([L25](../../enslopify/references/lessons-learned.md#l25)), so expect many suggestions to be accepted only with
corrections.

**Who.** One adjudicator per report, separate from the referee and the writers, fresh context, read-only, with the
snapshot, the report and the authority. **The authority:** routes L and LS, the Lean at the pinned commit and the
compiled graph; routes S, the frozen statements, the source lines of the provenance column and the audits that
confirmed each departure. Test the profile's permissions before the round: the adjudicator must be able to run its
database queries. On route S, set `lean` to the frozen statements and audit records, `lean_commit` to their
snapshot id and `graph_hint` to the provenance table.

**The questions, for every suggestion and sub-item** (`assets/prompts/adjudicator.md`):

1. Is the diagnosis true of the text? Quote it, by file and line.
2. Does the proposed change say exactly what the authority supports, never more? In routes L and LS only
   declarations with `used = 1` count ([L5](../../enslopify/references/lessons-learned.md#l5)); a stronger
   statement needs a named declaration that proves it.
3. Does it break anything: cross-references, the main theorems, a statement elsewhere that relies on the old
   wording, the shape caps?
4. Verdict.

| verdict | meaning | example |
|---|---|---|
| `ACCEPT` | correct and safe as proposed | a missing citation of a choice made in an earlier lemma |
| `ACCEPT MODIFIED` | the diagnosis is right, the change is not; the adjudication gives the corrected text | a proposition requested in norms that the Lean does not use: stated where the Lean proves it, with the other places that need the same change |
| `REJECT` | the diagnosis is false, or the change claims more than the authority, or breaks something named | moving rows of a table that the text cites by row |
| `AUTHOR` | the change alters a main theorem or another approved statement, the scope of the result, removes a proved result, or touches authorship | deleting a proved lemma; any change inside an approved main theorem, even a grammatical one |

A split verdict goes in one cell: `ACCEPT MODIFIED (a-c); REJECT (d)`. A suggestion that asks for more than the
authority proves, such as a conclusion for every member of a family where the Lean proves it only for the selected
one, is rejected, and the author is told that it was declined.

**Output, in this order.**

1. *Sources consulted*, with every source the adjudicator could not use: a verdict that rests on a blocked query
   says so where the reader starts ([L22](../../enslopify/references/lessons-learned.md#l22)).
2. *Facts the verdicts rely on*: each with declaration names (or source lines), file and line, and whether `used = 1`
   was confirmed by a query. `adjudication_summary.py --strict` enforces this order.
3. *Verdicts*: one table `| # | Verdict | Reason | Where to edit |`, one row per suggestion or sub-item.
4. *Exact edits* for every `ACCEPT` and `ACCEPT MODIFIED` item, located by file, line and quoted phrase.
5. *Interactions*: items that must land together, items owned by another section.

**Completeness check.**

```
adjudication_summary.py adjudication/*/adjudicate/adjudication.md \
    --expect part1=<N> --expect mid=<N> --expect rest=<N> --tsv verdicts.tsv
```

with each N taken from the referee's `Suggestions: N` line; each report is named after its unit. Exit 1 means a
suggestion has no verdict, a verdict is unknown or an item has two. Count numbered suggestions and decided items
separately: sub-items can need many more decisions. Run with `assets/rollout.adjudication.example.json`.

## 3. AUTHOR items

Each `AUTHOR` item goes to the morning list ([L35](../../enslopify/references/lessons-learned.md#l35)): the question
in one sentence, the adjudicator's recommendation, the provisional default (not applied) and how to revert it.
`adjudication_summary.py --part author` prints the list, including the AUTHOR part of a split verdict, and warns
about notes such as "(final wording: author)" that hide one. Never let the text of an accepted item decide an
AUTHOR item in passing.

## 4. Application by section

- **One writer per section**, in its own directory, on copies of the section's files
  (`assets/prompts/apply-adjudication.md`, stage `f1` of `assets/rollout.apply.example.json`).
- **Exactly as adjudicated.** `ACCEPT` as proposed; `ACCEPT MODIFIED` with the adjudication's exact text; never
  `REJECT` or `AUTHOR`. `adjudication_summary.py --part writers` lists each section's items.
- **Other sections' items** are proposals to the owner (a cross-edits file), routed by the editor
  (`cross-section-consistency`). Edits that depend on each other land in one commit.
- **Repairs from the authority's own argument.** In campaign A the round filled five real gaps in the hardest
  sections this way, among them a step map shown to be single-valued, a convergence statement, a comparison between
  two scales and a requirement missing from the table of constants.
- **Word caps never move hypotheses.** Split the statement or define objects earlier
  ([L13](../../enslopify/references/lessons-learned.md#l13)).
- **Response table**: one row per item: applied (exact edit), not in this section, or could not apply (reason). For
  a finding that names a class of defects, the row also records the search used and the instances found and fixed
  ([L27](../../enslopify/references/lessons-learned.md#l27)).

## 5. Confirmation review

A separate reviewer reads a frozen packet of the proposal files and the live files they replace
(`assets/prompts/confirmation-reviewer.md`, stage `c1`), lists its sources first, runs five checks (edits against
the adjudication; statements against the authority; explanatory sentences; references and mechanics; cross-section
proposals) and ends with `Verdict: INTEGRATE` or `Verdict: NOT YET`; a `verdict` stage (`v1`) reads that line.

The problems a confirmation finds compile and read well:

- a lemma stronger than the authority because a hypothesis, a quantifier ("there is N₀") or a clause was moved after
  `\end{lemma}` to meet the word cap ([L13](../../enslopify/references/lessons-learned.md#l13));
- a new definition narrower than the authority's, the narrowing coming from the adjudication's own wording;
- a new sentence claiming that a row of a table gives a bound it does not state, which would settle an AUTHOR item;
- `\input` paths rewritten by the copy step and kept by the writer.

A reviewer whose lookups were blocked says so and confirms `used = 1` only for the names it could; run the remaining
queries before sign-off. **Fix-up and re-check:** for every unit marked NOT YET, `f2` applies the fixes of
`c1/confirm.md` (`apply-fixup.md`); `c2` confirms again, with the first report in its packet and a table of the
required fixes, RESOLVED or NOT RESOLVED (`reconfirmation.md`); `v2` writes the status. A unit still NOT YET goes to
the editor, or to another round under new stage names (a stage with a `.done` marker never runs again).

## 6. Integration

The editor integrates the confirmed proposals (`writing-workflow`), compiles, runs the shape and vocabulary checks
of `exposition-standards`, and compares the main theorems with the approved text:

```
compare_statements.py approved/ manuscript/ --labels thm:main,thm:formal --allow-label-changes
```

Update the status table and the changelog in the words `honest-publication` prescribes: every suggestion was
adjudicated against the text and the authority before being applied, and a separate agent review compared the
applied changes with the adjudication before integration; never that the text was "refereed" in the sense of a
journal. What follows a complete draft is in [draft milestones](draft-milestones.md).
