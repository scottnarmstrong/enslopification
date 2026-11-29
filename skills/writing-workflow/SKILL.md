---
name: writing-workflow
description: Write and revise the sections of a manuscript from a frozen statement spine, on every route (a Lean development, a messy manuscript, or both), with several agent families - writers propose in their own directories, one editor integrates through an assembler that places the frozen text, independent reviewers read frozen snapshots (an owner per principal statement, the mathematics against the authority, a fresh reader, prose truth, delivery) - with response tables, re-checks, pilots, measured allowances, launch verification and a resumable roll-out driver. Use when drafting or revising sections, setting up writer and reviewer agents and their quota, running or resuming a parallel roll-out, assembling the manuscript, or writing a config for the shared agent driver.
---

# Writing workflow

Turn a frozen spine into reviewed sections, one at a time or many in parallel, with agents that write and agents
that check. **Writers propose, the assembler places frozen text, one editor integrates, reviewers of another model
family read frozen snapshots; a section is done when its measured allowance is met, every finding has a recorded
decision and the delivery review says DELIVER, not when an agent stops.** The scripts here are also the shared agent
layer of the whole collection: every other skill runs its agents through them.

## When to use it, and when not

Use it after the spine is frozen ([`statement-spine`](../statement-spine/SKILL.md)) and the style rules and checks exist
([`exposition-standards`](../exposition-standards/SKILL.md)): for the opening part, the pilots, the roll-out of the
proof sections, the introduction, and revision rounds. Use instead: [`enslopify`](../enslopify/SKILL.md) for the
campaign; [`cross-section-consistency`](../cross-section-consistency/SKILL.md) once sections cite each other;
[`referee-adjudication`](../referee-adjudication/SKILL.md) for referee reports and editorial passes;
`latex-math-writing` for prose inside a section; `math-paper-campaign` for the drift protocol. A single local edit needs
none of this.

**The authority** for what a section may claim is the Lean on routes L and LS; on route S it is the frozen
statements, the source lines of the register's provenance column and the audits that confirmed each departure
([routes](../enslopify/references/routes.md)). Writers are of one family, the editor orchestrates, reviewers are of
another family and read-only.

## Procedure

1. **Set up the agents and the quota.** Copy [`agents.example.json`](assets/agents.example.json); give every profile
   a model `family`; writers write only in their stage directory, reviewers cannot write. Each role states its model,
   effort and number of concurrent agents, and **the author approves them before the first fan-out**; waves are
   sized to the quota and no agent starts agents ([L55](../enslopify/references/lessons-learned.md#l55)). Run
   `agent_cli.py --preflight` for every profile before every round
   ([L22](../enslopify/references/lessons-learned.md#l22)). *Deliverable:* `agents.json` that passes
   ([agent profiles](references/agent-profiles.md)).
2. **Fix allowances from measurement:** the frozen statements typeset alone, with the history of every allowance
   ([L23](../enslopify/references/lessons-learned.md#l23)). The two pilots (step 4) run with *provisional*
   allowances; their measured length sets the roll-out allowances. Over the allowance means not done
   ([L2](../enslopify/references/lessons-learned.md#l2)) unless the author made the figure a guide. *Deliverable:*
   the allowance table (provisional, then measured); register rows for every numbered statement.
3. **Write the opening part** through the cycle, with [`w1-opening.md`](assets/prompts/w1-opening.md): the
   definitions needed to state the main theorems ([L14](../enslopify/references/lessons-learned.md#l14)), the main
   theorems byte for byte, the principal statements with the idea of each proof, the deduction, the constants.
   *Deliverable:* the opening part delivered and integrated.
4. **Pilots.** Two proof sections on different sides of the proof go through the whole cycle under the provisional
   allowances, then their measured pages replace them; the author's comments
   become binding rules in `STYLE.md` the same day ([L24](../enslopify/references/lessons-learned.md#l24)).
   *Deliverable:* two delivered pilots, the updated style file, the measured allowances.
5. **Roll out the other sections** with `rollout.py` and
   [`rollout.section-cycle.example.json`](assets/rollout.section-cycle.example.json): proposal (`w1`) → reviews
   (`r1`) → revision with a response table (`w2`) → re-check (`r2`) → last fixes (`w3`) → delivery (`d`) → verdict.
   **Before every fan-out run `preflight.py` on the jobs and look at the log heads within a minute**
   ([L47](../enslopify/references/lessons-learned.md#l47)); run `--dry-run` first. On route S the configs take the
   route-S values that `init_campaign.py --route S` installs (`clause_map` is `spine/GROUPS.tsv`; no `SPINE.md`,
   no Lean file). *Deliverable:* every section with STATUS DELIVER or NOT YET.
6. **Fix up** NOT YET sections with [`rollout.fixup.example.json`](assets/rollout.fixup.example.json) (`w4` → `d2`).
7. **Assemble continuously** ([L51](../enslopify/references/lessons-learned.md#l51)): integrate each delivered
   section the same day, between roll-out runs; `snapshot.sh` first; `assemble.py --check`, then `assemble.py`;
   `check_labels.py`; compile; run the checks; compare the main theorems byte for byte (placement convention:
   [section cycle](references/section-cycle.md#continuous-assembly-and-integration)). *Deliverable:* the integrated
   section, checks clean, drift log and register updated.
8. **Reconcile the sections** ([`cross-section-consistency`](../cross-section-consistency/SKILL.md)), which is
   complete only with one verdict per citation ID; the author reads. *Deliverable:* the comments turned into rules.
9. **Write the introduction and the abstract last**, once the statements have stopped moving
   ([`w1-introduction.md`](assets/prompts/w1-introduction.md)), with the disclosure wording approved by the author
   ([`honest-publication`](../honest-publication/SKILL.md)). *Deliverable:* both delivered.
10. **Revise** after reviews with [`rollout.revision.example.json`](assets/rollout.revision.example.json): base
    template, route addendum and numbered items, at most three writer–audit rounds
    ([section cycle](references/section-cycle.md#revision-rounds)).

The cycle, requests, assembly and records: [section cycle](references/section-cycle.md). The five reviews and the
acceptance of reports: [reviews](references/reviews.md).

**Rules that answer failures.**
- The natural spine is the authority for statements. A writer's input is a labelled statement that exists or a
  written request ([L19](../enslopify/references/lessons-learned.md#l19)). Owner reviews check strength in both
  directions ([L11](../enslopify/references/lessons-learned.md#l11)); prose truth checks every explanatory sentence
  ([L20](../enslopify/references/lessons-learned.md#l20)).
- **The mathematical review checks each statement against its support:** `lean` against its declarations,
  `audited` (and all of route S, which has no Lean) against the frozen statements, the source lines and the audits,
  `both` each part against its own. An audited argument is audited, never "verified".
- **A consumer's "the statement I use does not give me this" is evidence for the drift log**, never a silent fix
  ([L42](../enslopify/references/lessons-learned.md#l42)).
- **The driver accepts a report only if its last block has a coverage line and a verdict line**; progress text is cut
  or the report rejected ([L22](../enslopify/references/lessons-learned.md#l22)). A kept report passes the same
  rules. **A finished stage is never rerun: when an authority input or a prompt changes, run it under a new name.**
- **After a polishing pass, hash every statement and proof body** and require a written reason for each changed hash
  ([L18](../enslopify/references/lessons-learned.md#l18)).
- **The detail standard is in every reviewer's brief:** a reviewer of sketches reports only falsehoods and wrong
  mechanisms ([L61](../enslopify/references/lessons-learned.md#l61)). Findings are never deleted; every one gets a
  decision with a reason.

## Scripts

All in [`scripts/`](scripts/); Python 3.10+ standard library (`snapshot.sh` is bash); `--help` gives examples.
Profile and config fields: [driver](references/driver.md). Exit codes: 0 ok, 1 check failed, 2 usage error.

- `agent_cli.py` runs one agent job, or with `--preflight` tests a profile's permissions (read, run, write; no
  report-format rule applies). Retries once, stops on quota messages, checks report length, closing block and
  verdict line, hashes protected paths (change detection, not confinement), adopts a job left by a killed driver.
- `rollout.py` runs write, review and verdict stages for many units, resumably, with semaphores, frozen packets,
  checks with one retry, inboxes and STATUS files. Assumes Unix process groups. Edits no manuscript.
- `make_packet.py`, `verify_packet.py` freeze files with a SHA-256 manifest and git HEADs and report changes: whether
  text changed, not what it says.
- `check_allowance.py` compares pages or words with an allowance; pages per section:
  `page_report.py` of `exposition-standards`. `check_coverage.py` lists labels or pages that no report names (label
  mentions, not citation sites).
- `assemble.py CONFIG [--check]` places frozen statements verbatim, lists drifted statements, states principal
  statements once, and reports duplicate labels and frozen statements missing (the environment with its label must
  be present); it writes nothing while such a problem exists. `--hashes` and `--compare-hashes` list changed
  statement and proof hashes lacking a written reason. Assumes labelled theorem-like environments; does not check
  the mathematics or the proofs.
- `check_labels.py FILES` reports duplicate and undefined labels, hand-typed numbers and missing frozen labels, and
  writes the citation inventory between sections. A typed number may be a legitimate quotation.
- `snapshot.sh` copies sources, assembled TeX and PDF with a manifest; never overwrites.
- `preflight.py` checks jobs before launch (prompt path and text, output and log paths) and logs after; paths and
  sizes only, not permissions (that is `agent_cli.py --preflight`) and not content.

Assets: profiles, the three configs, prompt templates in [`assets/prompts/`](assets/prompts/).

## What this establishes and what it does not

Reviewers of another family than the writer were asked to compare every numbered statement with the natural spine and
the authority, to classify every explanatory sentence, and to check that every finding has a recorded decision; their
reports are the only record of what they did. The scripts verified less: each report exists, has the minimum length and
a closing coverage and verdict line; each packet was frozen with hashes; each write stage ended with the section
compiling, within its allowance, passing the shape and vocabulary checks; the assembled text carries each frozen
statement verbatim as its labelled environment, with no duplicate label; `check_coverage.py` listed the labels no report
names. A label a report names was not thereby reviewed, and a coverage line is the reviewer's claim.

It does not establish correctness in the sense of a human referee's report. Reviewers are AI models, independent of
the writers but not of each other's training; agreement between them is not accuracy; a review is a recorded
judgment, not a proof. A statement with support `lean` rests on the Lean and the faithfulness of its prose on these
reviews; one with support `audited`, and all of route S, has nothing machine-checked behind it, only the audits and
these reviews. DELIVER is a regex on a verdict line.

## Related skills

[`enslopify`](../enslopify/SKILL.md) (the campaign), [`lean-to-manuscript`](../lean-to-manuscript/SKILL.md) (route L),
[`statement-spine`](../statement-spine/SKILL.md), [`exposition-standards`](../exposition-standards/SKILL.md),
[`cross-section-consistency`](../cross-section-consistency/SKILL.md),
[`referee-adjudication`](../referee-adjudication/SKILL.md), [`honest-publication`](../honest-publication/SKILL.md);
elsewhere `math-paper-campaign` and `latex-math-writing`.
