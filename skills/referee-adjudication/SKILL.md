---
name: referee-adjudication
description: Run the reads of every complete draft of a mathematical paper written by agents (a referee read by another model family, an author-persona read of Part I, a diff audit of every revision), adjudicate every suggestion against the text and the authority (the Lean, or on route S the frozen statements, the source and the audits) before anything is applied, apply accepted changes through section writers with a confirmation review, decide when to stop and hand off to a polisher, and run the later passes (typography, exposition reviews, editorial plans, comparison with another draft). Use once a complete draft exists, whenever referee, reader or reviewer comments arrive, and before any release.
---

# Referee adjudication

A complete draft needs readers who did not write it: referees, later human readers, agent reviewers of the
exposition. Their diagnoses are often right and their proposed fixes often wrong in detail
([L25](../enslopify/references/lessons-learned.md#l25)). **Never apply review text directly: adjudicate every
suggestion against the text and the authority, apply it through the writer who owns the section, and confirm the
result before integration.** The same discipline governs the other passes: each produces a table of findings with
exact fixes, and nothing changes an approved statement without the author.

**The authority** is the Lean at the pinned commit (routes L and LS: only declarations with `used = 1`,
[L5](../enslopify/references/lessons-learned.md#l5)). On route S it is the frozen statements, the source lines of
the provenance column and the audits that confirmed each departure; on route LS a statement tagged
`[support: audited]` has that authority, and `both` needs each part's own. In every case a change may never claim
more than the authority supports, and an audited argument is audited, never "verified".

## When to use, and when not

Use this skill once a draft has been through the section cycle and the cross-section rounds, when comments arrive, and
before every release. Use instead: `writing-workflow` for the cycle of a section while it is written and for the driver;
`cross-section-consistency` for citations between sections; [errata-patch](../errata-patch/SKILL.md) for a
formalization's findings against an approved draft; `lean-statement-audit` for one statement against one declaration;
`latex-math-writing` for prose style; `math-paper-campaign` for the final audit.

## Procedure

### The referee round

1. **Freeze and assign scopes.** Freeze the whole draft (PDF and sources) with `make_packet.py`. Cut it into scopes
   a referee can read completely (campaign A used three: Part I and two halves of the proofs); each referee reads
   the whole snapshot and reports on its scope, in a model family other than the writers'. *Deliverable:* one
   report per scope: sources and coverage first, numbered suggestions, the last line `Suggestions: N`.
2. **Adjudicate every suggestion.** One adjudicator per report, fresh and separate from referee and writers, reads
   the snapshot and the authority. For each suggestion: is the diagnosis true of the text (quote it)? Does the
   change say exactly what the authority supports, never more? Does it break a cross-reference, a main theorem or
   another section? Verdict `ACCEPT`, `ACCEPT MODIFIED` (exact corrected change), `REJECT` (reason) or `AUTHOR` (it
   changes a main theorem or the scope of the result, removes a proved result, or touches authorship). Run
   `adjudication_summary.py --expect NAME=N`: no suggestion may lack a verdict. *Deliverable:* one adjudication per
   report, and the summary.
3. **Send AUTHOR items to the morning list** with a recommendation and the provisional default "not applied"
   ([L35](../enslopify/references/lessons-learned.md#l35)), and how to revert it.
4. **Apply by section.** One writer per section applies every `ACCEPT` as proposed and every `ACCEPT MODIFIED`
   exactly as adjudicated, never a `REJECT` or `AUTHOR` item; an item for another section is a proposal to its
   owner. A repair that needs an argument is written from the authority's own argument. *Deliverable:* proposals,
   one response row per item, cross-section proposals.
5. **Confirm before integration.** A separate reviewer compares each proposal with the live text: edits against the
   adjudication; statements against the authority, including **hypotheses moved out of a statement to meet a word
   cap** ([L13](../enslopify/references/lessons-learned.md#l13)); new sentences true or false; references.
   *Deliverable:* `Verdict: INTEGRATE` or `Verdict: NOT YET` per section; for every NOT YET a fix-up and a
   re-confirmation.
6. **Integrate and check.** The editor integrates (`writing-workflow`), compiles, runs the shape and vocabulary
   checks, and compares the main theorems byte for byte with the approved text
   (`compare_statements.py --labels`, [L18](../enslopify/references/lessons-learned.md#l18)). *Deliverable:* the
   text, a status line and a changelog entry worded as `honest-publication` requires.

Details: [adjudication](references/adjudication.md).

### Draft milestones, stopping and handoff

7. **At each complete draft** ([L49](../enslopify/references/lessons-learned.md#l49),
   [L57](../enslopify/references/lessons-learned.md#l57)) run: a referee read of the whole paper by another family;
   an **author-persona read of Part I** (an agent briefed with the exemplar, the notation authority and the author's
   recorded comments, reporting what the author will object to); adjudication of every suggestion; fixes through
   the section writers; and a **diff audit of every revision** (changed passages only, by another family; statements
   and labels equal under `compare_statements.py --strict`, deduction still holds). The persona wins over earlier
   audits on what Part I should contain; the author overrules it (campaign C: four drafts, 103 to 113 pages).
8. **One stopping rule per loop** ([draft milestones](references/draft-milestones.md#2-convergence-and-stopping-l49)).
   Same-family rounds run only between drafts, on the last fixes, and stop at single-digit gaps and errors per half
   with half the new findings regressions (campaign B: 24/32, 7/25, 3/5, 1/6). The other-family read is required at
   every draft and once more after that loop stops. **The author calls the stop** and the handoff of a pinned
   snapshot to a polisher; no count does.
9. **Treat every finding as a class** ([L27](../enslopify/references/lessons-learned.md#l27)): each response row
   records the search used and the instances found and fixed; renames are scripted, counted and checked against a
   protected list.

### Later passes

10. **Typography, before any release** ([L29](../enslopify/references/lessons-learned.md#l29)). Render every page
    (`render_pages.sh`); reviewers take page ranges and return a defects table and a last line `Clean pages: …`;
    `check_coverage.py --pages` of `writing-workflow` lists any missing page; one writer fixes; `compare_statements.py
    --strict` confirms that no statement or label changed. [Typography](references/typography.md).
11. **Exposition reviews and the editorial plan** ([L26](../enslopify/references/lessons-learned.md#l26)). Agent
    reviewers apply the checklist; merge their findings with the human readers' in a plan with a source key per
    reviewer, human readers winning conflicts, no claim stronger than the authority, approved-statement changes
    listed, decisions for the author with options, page budgets. ★ The author rules before writing starts. **The
    pass ends with a comprehension test:** fresh readers explain the named mechanisms from the text alone, and it is
    done when every explanation is right with no guessing. [Editorial pass](references/editorial-pass.md).
12. **Comparison with another draft**, if one exists: adopt its devices, import none of its statements.

## Scripts and assets

- `scripts/adjudication_summary.py ADJ.md ... --expect NAME=N`: counts verdicts, lists AUTHOR items and accepted items
  by file; exit 1 if a suggestion lacks a verdict, a verdict is unknown or an item has two. It reads the
  adjudicator's table only; it does not read the edits, the authority or judge a verdict.
- `scripts/render_pages.sh -f FIRST -l LAST -r DPI -o DIR PDF`: page images with `pdftoppm` (poppler-utils).
- `scripts/compare_statements.py OLD NEW [--labels L1,L2 | --strict]`: compares statement environments by label,
  byte for byte, and the set of labels; exit 1 if a statement changed or a label disappeared, and with `--strict`
  also if a statement or label was added. It says nothing about prose or about whether a change is right.
- `scripts/rename_sweep.py RENAMES FILES --protect LIST [--apply]`: counted whole-word renames; refuses a rename of a
  protected term and fails if any protected count would change. It does not judge a rename or inflected forms.
- `assets/prompts/`: referee, adjudicator, application writer, confirmation reviewer, fix-up and re-confirmation,
  author-persona, diff audit, comprehension test, typography, exposition and comparison reviewers. Every reviewer
  prompt asks for the sources consulted first ([L22](../enslopify/references/lessons-learned.md#l22)).
- `assets/rollout.*.example.json`: configs for the shared driver of `writing-workflow` (referees, adjudications,
  apply and confirm, milestone reads, typography). Replace every `SET-ME` value and dry-run first.
  `assets/editorial-plan.template.md`: the plan's skeleton.

## What this establishes and what it does not

On record: a verdict with a reason for every suggestion; the adjudicator's report of the facts it relied on; the
confirmation reviewer's report that the applied edits match the adjudication; a diff audit of each revision. The
driver verifies only that each report is long enough and has its verdict line; no script verifies that an agent made
the comparison it reports. None of this is a human referee's report. Referees, adjudicators, confirmers and the
persona are AI models, independent of the writers but not of each other's training: agreement is agreement, not
correctness, and **the persona read is an agent's model of the author, not the author's approval.** A referee round
samples: text every referee only spot-checked was read closely by nobody. A diff audit covers changed passages, not
the rest. `check_coverage.py --pages` shows that no page is missing from the reports, not that a page was looked at;
typography checks no mathematics. `compare_statements.py --strict` establishes byte equality of statements and
equality of the label set. A
passed comprehension test shows that these readers explained these mechanisms. Plan page figures are estimates until
measured.

## Related skills

`writing-workflow` (driver, review cycle, integration), `cross-section-consistency`, `exposition-standards`,
`honest-publication`, [enslopify](../enslopify/SKILL.md) (the campaign, overnight mode, the morning list).
Elsewhere: `math-paper-campaign`, `latex-math-writing`, `math-figures`, `manuscript-audit`, `lean-statement-audit`.
