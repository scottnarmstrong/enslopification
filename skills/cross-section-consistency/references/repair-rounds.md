# Requests, repair rounds and convergence

How inputs are routed while sections are written, how a repair round runs on both sides, how the targeted re-check
works, and when the rounds stop. The check itself is in [the routed-inputs check](routed-inputs-check.md).

## While writing: requests and inboxes

Every writer cites inputs from other sections by label. A writer who needs a result that no section states proves
it in its own section as a short lemma when the proof takes under a page; otherwise it writes a **request** in
`REQUESTS.md` ([template](../assets/REQUESTS.template.md): the exact statement with every hypothesis, the Lean
source, the owning section, the statement whose proof needs it, the closest existing statement and what it lacks)
and lists it in `NOTES.md` as an open dependency. It never assumes an input silently and never presents it as proved
([L19](../../enslopify/references/lessons-learned.md#l19)).

After each writer stage the editor lists the requests (`route_requests.py WORKDIR --config CONFIG.json --stage w1`:
the units of the rollout config are the valid addresses; without `--config`, only units that already have a
directory are), decides on each (the owner proves it; an existing statement already says it; the requesting section
proves it after all; the author decides), and delivers the accepted ones (`--deliver`, or `--select ID`) to the
owner's `INBOX.md`, creating the unit's directory if needed. The driver appends a unit's inbox to its next writer
prompt, the writer answers each request in its response table, and the driver archives what it delivered. A request
to a section not yet written waits in its inbox for the first draft.

A request answered on one side only is the failure to watch for: the cited section's notes can record that it does
not supply an estimate while the citing section's notes record that it cites the estimate from that section
([L21](../../enslopify/references/lessons-learned.md#l21)). The routed-inputs check reads both sides'
notes.

## Handoff contracts

When groups or sections are written in parallel, each revises its own statements against what it guesses the others
provide. In route S, the round-2 audit of six statement groups returned all six REOPEN, mostly at handoffs, and eleven
contracts closed them ([L41](../../enslopify/references/lessons-learned.md#l41)). Before the revisions the
orchestrator writes a **contract table**, one row per handoff:

| quantity or statement | owner | consumers | exact form |
|---|---|---|---|

The exact form is the statement as the owner will freeze it (quantifiers, uniformities, constants), not a label.
A revision that touches a handoff cites the contract row, and the audit of the handoffs checks both sides against it
([statement-spine](../../statement-spine/SKILL.md#route-s-frozen-groups)). A contract changes only by a new row.

## A repair round

Input: the merged mismatch table, each item with an id, the sites on both sides, the kind, and the exact repair
(and the contract row, if the item is a handoff).
Run one writer per affected section, all in parallel
([`rollout.repair.example.json`](../assets/rollout.repair.example.json), prompt
[`repair-section.md`](../assets/prompts/repair-section.md)). Each writer starts from the current integrated files of
its section and applies every item that touches them, **on both sides at once**:

- where its section is cited, it restates the cited statement to what its proof already gives and records the proof
  line in its notes ("say so"), or proves the missing part from the Lean, or writes a request;
- where its section cites, it changes the citation or the sentence to use exactly what the cited statement says,
  relying on the restated statements the table specifies, under their existing labels.

Each writer returns a response table: item, decision (applied, not applicable here, declined with a reason), exact
edit, check. A section with no response table has done nothing: count all its items as open until it delivers one.
A restatement keeps every hypothesis its users rely on; a hypothesis is never moved into the prose to meet a length
cap ([L13](../../enslopify/references/lessons-learned.md#l13)). A repair that would change a frozen
statement is reported as drift and goes to the author.

The editor integrates all the proposals of the round together, compiles, runs the automatic checks, and runs
`cross_refs.py` again: a restated statement can change what its other users receive.

## The targeted re-check

The same groups, new contexts ([`rollout.routed-recheck.example.json`](../assets/rollout.routed-recheck.example.json),
prompt [`routed-recheck.md`](../assets/prompts/routed-recheck.md)). For every item of the table: RESOLVED or NOT
RESOLVED, quoting the current text on both sides. Then the repair sites, and only those, for new mismatches the
repairs created, each classified substantive or local. A verdict stage turns each group's verdict line into a STATUS
(RESOLVED or OPEN).

**Repairs create mismatches, so every targeted re-check includes the repair sites.** In campaign A the re-check after
the first repair round found 12 items still open and 14 new mismatches, 12 of them created by the repairs: a
restatement reaches every other user of the statement, and a rewritten citing sentence can ask more of another
statement than before.

## Convergence

**One full sweep ends the work.** After the targeted rounds, run a full check with fresh groups
([routed-inputs check](routed-inputs-check.md#groups-and-checkers)), including the repairs of the last round. **Stop
when a full sweep finds no substantive mismatch and the targeted re-check of its repairs finds only local ones**
(a constant fixed twice, a letter with two meanings, a threshold named in one place and not another); the editor
applies and lists those. A **routed request is closed only when the notes of both sections agree**: in campaign A the
supplying section's notes said an input had not been supplied while the consuming section's said it was cited. Run
a full sweep also after any round that changed many statements, such as a referee round.

What successive rounds find ([L21](../../enslopify/references/lessons-learned.md#l21)), campaign A:

| round | what the check finds |
|---|---|
| first check | 38 items, clustered in a few citing sections; the missing content mostly already in the cited proof or in the Lean; candidate cycles, rarely genuine |
| targeted re-check | 26 resolved, 12 open, 14 new mismatches (12 created by the repairs) |
| full sweep, about 870 citation sites by 9 checkers | every open item resolved; about 40 citations still not matching what they cite, 4 of them real gaps, 2 of those from repairs |
| last targeted re-check | 26 of 26 resolved; 4 new small mismatches at repair sites, fixed by the editor |

By direction, the opening part's 149 citations of the proof sections had 2 mismatches; the proof sections' citations of
each other (157 and 88 sites) had 9 and 6. Rounds may run overnight under the rules of overnight mode: only reversible
decisions, no frozen statement changed, and every decision left to the author queued with its provisional choice and how
to revert it ([`enslopify`](../../enslopify/references/author-decisions.md#overnight-mode-and-the-morning-list)).

## Numbering only by cross-reference

Typed numbers go stale and collide; in campaign A the proof sections first used numbers that collided with addresses
in the opening part ([L17](../../enslopify/references/lessons-learned.md#l17)). Every numbered item is referred
to by `\ref`, no writer redefines counters, and range citations are replaced by lists. `cross_refs.py` then sees
every routed citation, and its exit status reports undefined and duplicate labels after each integration.
