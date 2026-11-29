---
name: cross-section-consistency
description: Make sections or statement groups written in parallel agree where they cite each other, on every route - write handoff contracts, route requests for missing results between sections, inventory every citation of one section's statements by another, compare what each citing proof uses with what the cited statement says (MATCH or MISMATCH), clear or confirm citation cycles, repair both sides, re-check the repair sites, and finish with one full sweep. Use after parallel sections are integrated, after any round that restates statements, and while sections are being written to route requests through inboxes.
---

# Cross-section consistency

Sections written in parallel cite each other for more than the cited statements say. This skill finds every such
place and closes it. **Compare what the citing proof uses with what the cited statement says, never with what the
cited proof gives; repair both sides in the same round; repairs create new mismatches, so every re-check includes the
repair sites and one full sweep ends the work.**

## When to use it, and when not

Use it while proof sections are being written (requests between sections), after a draft of all sections is
integrated, after every round that restates statements (repairs, referee changes), and before the proof part is
delivered as a whole.

Not for one section's internal correctness: that is the mathematical review of
[`writing-workflow`](../writing-workflow/SKILL.md). Not for comparing a statement with its Lean declarations:
[`statement-spine`](../statement-spine/SKILL.md) and, for one declaration, `lean-statement-audit`. Not for the shape
of statements: [`exposition-standards`](../exposition-standards/SKILL.md).

## Why

A section can pass its own reviews while its proofs use more than the statements they cite from other sections say:
a lemma stated for one class of inputs is cited for a wider class, with an estimate that appears only inside its
proof; a range citation prints a run of statements of which the proof uses a few. Repairs change statements that
other sections also cite, so a round of repairs creates mismatches of its own. In campaign A (ten proof sections
written in parallel) the first audit found 38 items; the targeted re-check resolved 26 and found 14 new mismatches,
12 of them created by the repairs; a full sweep of about 870 citation sites then found about 40 more, 4 of them real
gaps in a step ([L21](../enslopify/references/lessons-learned.md#l21)).

The same holds before the text exists: statement groups drafted in parallel in route S left their handoffs open until
the orchestrator wrote contracts ([L41](../enslopify/references/lessons-learned.md#l41)). In route S, and for a
statement whose support is `audited`, the cited statements are compared with the frozen statements and the audited
source lines; in routes L and LS, with the Lean where the checker can query it.

## Procedure

1. **Route inputs while writing.** A writer who needs a result no section states proves it as a short lemma when the
   proof takes under a page, otherwise writes a request (exact statement, Lean source, owning section) in
   `REQUESTS.md` ([template](assets/REQUESTS.template.md))
   ([L19](../enslopify/references/lessons-learned.md#l19)). The editor lists and decides the requests and
   delivers accepted ones to the owner's `INBOX.md` with `route_requests.py --config` (the rollout config names the
   units, so a section not yet written can receive requests); the driver gives the inbox to the owner's next writer,
   who answers each request in its response table. *Deliverable:* every request delivered, declined with a reason,
   or left to the author.
2. **Inventory.** Compile; enforce numbering only by cross-reference (no typed numbers, no redefined counters:
   [L17](../enslopify/references/lessons-learned.md#l17)); run `cross_refs.py` with one unit per section
   and the opening part as a unit. The run must exit 0: it fails on an undefined or duplicate label, an `\input`
   that was not found and a cycle list cut short by its cap. *Deliverable:* `xref/` with the routed citations (each
   with an id, C1, C2, ...), ranges, the lemma-level graph, its cycles and the per-pair split.
3. **Check, one checker per group.** Group the routed citations by cited section; one read-only checker of another
   model family per group ([`rollout.routed-check.example.json`](assets/rollout.routed-check.example.json)) marks
   every citation MATCH or MISMATCH with the exact repair and its side, decides every candidate cycle (CLEARED or
   CONFIRMED), lists what each range citation actually uses, and states whether it could query the dependency
   database ([L22](../enslopify/references/lessons-learned.md#l22)). The opening part's pointers into the
   proof part are checked the same way, with the crosswalk of the opening part's inputs against the proof part's
   exports. *Deliverable:* one report per group.
4. **Merge.** **The sweep is complete when every citation id of the inventory has one verdict**, not when every
   label is mentioned: one mention can stand for ten uses of a lemma. The editor runs `check_coverage.py` of
   [`writing-workflow`](../writing-workflow/SKILL.md) on each group's report with the group's by-pair files,
   `--column id` and `--row-pattern '\b(MATCH|MISMATCH)\b'`, and with its own cycle ids (`--labels`), and once on
   all reports with `xref/cycles.tsv` (an id or cycle without a verdict goes back to a checker). The editor reads the
   largest findings and every cycle verdict against the text, then merges the reports into one table with stable
   ids ([template](assets/mismatch-table.template.md)). *Deliverable:* the mismatch table; drift items sent to the
   author.
5. **Write contracts before repairs that touch a handoff** (groups or sections written in parallel): a table of
   quantity or statement, owner, consumers, exact form; every such repair cites its contract
   ([repair rounds](references/repair-rounds.md#handoff-contracts)). *Deliverable:* the contract table.
6. **Repair both sides in parallel.** One writer per affected section applies every item that touches its files:
   the cited statement restated to what its proof already gives ("say so"), or the citing sentence changed, or a
   new proof from the Lean, or a request ([`rollout.repair.example.json`](assets/rollout.repair.example.json)). Each
   returns a response table. The editor integrates the round at once and reruns the inventory. *Deliverable:* the
   integrated repairs, a response table per section.
7. **Targeted re-check.** The same groups, new contexts: every item RESOLVED or NOT RESOLVED with both sides quoted,
   then **the repair sites**, for new mismatches the repairs created
   ([`rollout.routed-recheck.example.json`](assets/rollout.routed-recheck.example.json)). *Deliverable:* a STATUS per
   group.
8. **Repeat 6–7, then run one full sweep** (step 3 with fresh groups, a verdict for every citation id). **Stop when a
   full sweep finds no substantive mismatch and the re-check of its repairs finds only local ones.** A routed request is
   closed only when the notes of both sections agree. At integration also run the [notation and sketch
   checks](references/routed-inputs-check.md#notation-and-sketches). *Deliverable:* the closed table, with the last
   sweep's and re-check's verdicts.

The comparison rule, the kinds of mismatch found in practice, grouping, ranges, cycles and the crosswalk:
[routed-inputs check](references/routed-inputs-check.md). Requests, repair rounds, the re-check and what each round
finds: [repair rounds](references/repair-rounds.md).

## Scripts and assets

- `scripts/cross_refs.py` lists every `\ref`-family citation, with an id, whose label lies in another unit (file,
  section, or a unit map), with the citing context, the cited kind, whether the cited label lives inside a proof,
  printed numbers from the `.aux`, range citations with what they span, the lemma-level graph and its cycles.
  Exit 1 on an undefined or duplicate label, a missing active input or a truncated cycle list. Assumes standard
  LaTeX environments; proofs without an explicit "Proof of" are attributed to the closest preceding statement. It
  does not read meaning: typed numbers and prose references are invisible to it.
- `scripts/route_requests.py` lists the requests in a rollout workdir and delivers accepted ones to inboxes, never
  twice, to any unit of the rollout config given with `--config` (without it, only to units that already have a
  directory). It does not judge whether a request is needed.
- Assets: the checker, re-check and repair prompts in [`assets/prompts/`](assets/prompts/), the three rollout
  configs (run with `rollout.py` of [`writing-workflow`](../writing-workflow/SKILL.md), whose
  [driver reference](../writing-workflow/references/driver.md) documents the format), the request and mismatch-table
  templates.

## What this establishes and what it does not

Checkers of another model family than the writers were asked to compare every routed `\ref` citation of their group with
the statement it cites and to decide every candidate cycle, and their reports give a verdict per citation and per cycle;
the reports are the only record of that work. The driver verified only that each report exists, has the minimum length
and the required verdict line, and was written on a frozen, hashed packet. `check_coverage.py` (of `writing-workflow`)
lists the citation ids with no verdict on their row and the cycles that no report names; an id with a verdict row is the
checker's claim, not a verified comparison. It is a text check on ids, not labels. Mismatches, repairs and decisions are
recorded in the merged table and the response tables, and the last targeted re-check reported every item resolved, and a
full sweep preceded it.

It does not establish that the citing proofs are correct, that the cited statements are true, or that either agrees with
the Lean: a MATCH is a checker's comparison of a statement with one use of it. A citation without `\ref` escapes the
inventory. A targeted re-check covers the listed items and the repair sites, not every citation; only a full sweep does,
and it too reads `\ref` citations only. Checkers that could not query the dependency database judged from the text
alone, and say so. Agreement among checkers is not correctness.

## Related skills

[`writing-workflow`](../writing-workflow/SKILL.md) (the driver, the section cycle, requests in writers' notes),
[`enslopify`](../enslopify/SKILL.md) (when this phase runs, overnight mode),
[`statement-spine`](../statement-spine/SKILL.md) (the drift protocol for frozen statements),
[`referee-adjudication`](../referee-adjudication/SKILL.md) (rounds after which a full check is due);
elsewhere `math-paper-campaign` (shared controls).
