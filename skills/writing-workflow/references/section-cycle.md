# The cycle for each section

What each step delivers, how pilots and allowances are set, how the assembler and the editor integrate, how a
revision round is composed, and which records the cycle keeps. The driver config is
[`rollout.section-cycle.example.json`](../assets/rollout.section-cycle.example.json); the review kinds are in
[reviews](reviews.md).

## Before the first section

These exist and are approved ([`statement-spine`](../../statement-spine/SKILL.md)): the natural spine
`SPINE-NATURAL.md`, the authority for statements; on routes L and LS the frozen contracts `SPINE.md` (clauses tagged
`[clause:ID]`) and the clause map; on route S `CONTRACTS.md` and `GROUPS.tsv`, the manifest of the approved group
files, in the clause map's place (both written to `spine/` when the groups are approved), and a register whose
provenance column names the source lines and the audits. Also: `STYLE.md`, `DETAIL-STANDARD.md` and the automatic
checks, clean on the skeleton ([`exposition-standards`](../../exposition-standards/SKILL.md)); one register row per
numbered statement; agent profiles that pass the preflight and are approved for quota
([agent profiles](agent-profiles.md)); and a placeholder file per section holding its `\section` line and the labels
of its statements, so that every section can cite every other from the start.

## Allowances and their history

Derive each allowance from measurement, never from a total divided by the number of sections: the section's frozen
statements typeset alone, plus the pilots' ratio of proof to statement. Keep a table: section, first allowance,
length at delivery, revised allowance, who decided, why (`page_report.py` of `exposition-standards` measures pages).

Allowances fixed before the pilots were too small for the hardest sections, and drafts came back incomplete. For
such a section the author can make the page figure a guide: complete at the detail standard, no padding, measured
length reported with reasons ([L23](../../enslopify/references/lessons-learned.md#l23)); the check then only
reports (`--report-only`). Elsewhere **over the allowance means not done**
([L2](../../enslopify/references/lessons-learned.md#l2)), with one retry quoting the overrun. A projected overrun of
a whole part goes to the author with measured options before the roll-out continues.

## The steps

| step | who | delivers | done when |
|---|---|---|---|
| 1. task | editor | the prompt: spine statements, sources, allowance, common rules, inbox | the dry run renders it |
| 2. proposal (`w1`) | writer, own directory | the section, `standalone.pdf`, `correspondence.tsv` (L, LS), `NOTES.md`, `REQUESTS.md`, `partI-edits.md` | the files exist and the checks pass |
| 3. frozen snapshot | driver | the packet, with a SHA-256 manifest | `manifest.json` written |
| 4. reviews (`r1`) | reviewers, fresh contexts | mathematical review, fresh reader, prose truth, one owner card per principal statement, each a job | every report saved with its closing block |
| 5. revision (`w2`) | writer | the new version and `response-w2.tsv` | every finding has a row |
| 6. re-check (`r2`) | the same reviewers | RESOLVED or NOT RESOLVED per finding, declined reasons judged, new problems | every report saved |
| 7. last fixes (`w3`) | writer | `response-w3.tsv` | every open item has a row |
| 8. delivery (`d`) | driver, reviewer | the driver recompiles, measures and lists the labels no report names (`build.txt`); then DELIVER or NOT YET | STATUS written |
| 9. fix-up (`w4`, `d2`) | writer, reviewer | for NOT YET only: the required items, then confirmation | STATUS is DELIVER |
| 10. integration | editor, assembler | the section in the manuscript | see below |
| 11. reading | author | comments on level and length | comments are rules in `STYLE.md` |

`NOTES.md` carries what the writer changed relative to the spine and why, every statement it could not typeset as
given, what it could not do, **its least certain sentence** (quoted, with the reason; a writer that names none is
asked again), the measured pages and shape, and "Uses beyond the statement" (below).

**Response tables** have one row per finding: finding (report and id), decision (applied, or declined with a
mathematical reason), exact edit (old and new text located by quotation), how it was checked. Findings are never
deleted or rewritten; a later round adds rows. A finding that needs a frozen statement changed goes to the author
through the drift protocol (`math-paper-campaign`; [L11](../../enslopify/references/lessons-learned.md#l11)).

**Requests, and consumers as auditors.** A writer who needs a result no section states proves it as a short lemma
(under a page) or writes a request addressed to a unit key, which reaches the owner's next writer through its inbox
([`cross-section-consistency`](../../cross-section-consistency/SKILL.md)); an input with neither a label nor a
request is a blocker ([L19](../../enslopify/references/lessons-learned.md#l19)). When a cited statement does not
give what the proof needs, the writer records it in NOTES.md ("Uses beyond the statement") and **the editor copies it
to the drift log as evidence, never as a silent fix**
([L42](../../enslopify/references/lessons-learned.md#l42)).

## The opening part and the introduction

Both are units of the same config, run through the same cycle with the unit variables `w1_task`
([`w1-opening.md`](../assets/prompts/w1-opening.md) or [`w1-introduction.md`](../assets/prompts/w1-introduction.md)),
`part_dir` (`part1`) and `unit_checks`. The unit holding the main theorems checks them against the natural spine
with `compare_statements.py` of [`referee-adjudication`](../../referee-adjudication/SKILL.md). The introduction comes
last: the disclosure wording of [`honest-publication`](../../honest-publication/SKILL.md) goes between the
vocabulary check's exception markers, a unit check requires `abstract.tex`, and the owners of the main theorems check
the informal statements.

## Pilots

Run two pilot sections on different sides of the proof through the whole cycle before any other section, and give
them to the author with measured pages (in campaign A the first reviews found two unstated inputs and a dropped
hypothesis, [L19](../../enslopify/references/lessons-learned.md#l19)). **Turn the author's comments into binding
rules in `STYLE.md` the same day**, each a general rule with its example, and review every later draft against them
([L24](../../enslopify/references/lessons-learned.md#l24)).

## Continuous assembly and integration

**The assembler places frozen text; writers never retype it**
([L51](../../enslopify/references/lessons-learned.md#l51)). In campaign C an assembler built the whole paper at every
integration: 5–7 printed statements had drifted each time.

1. **Same day.** Integrate each delivered section the day it is delivered, between roll-out runs (the manuscript is
   protected while one runs); a backlog of sections is a backlog of drift.
2. **Snapshot first:** `snapshot.sh` copies the drafts, the assembled TeX and the PDF with a manifest, refusing to
   overwrite.
3. **Place the section** in its draft file (editor only; read it in context, never paste unread text). **Placement
   convention:** at each frozen statement's place the draft holds an environment with its label, a copy of the
   spine's text or an empty one; the assembler replaces the body, so nobody retypes a frozen statement, and a bare
   `\label` elsewhere does not count as the statement.
4. **`assemble.py --check`** lists every draft statement that differs from the frozen text and every frozen statement
   that is missing. Decide each: the draft is repaired, or the frozen text changes through the drift protocol. Then
   `assemble.py` (which writes nothing while a statement is missing or a label duplicated) writes the manuscript (frozen
   text verbatim; principal statements stated once, in Part I, with the proof in Part II headed "Proof of
   Theorem~\ref{...}") and `--drift-log` records what it resynced.
5. **`check_labels.py --frozen`** reports duplicate and undefined labels, frozen labels missing from the text and
   numbers typed by hand ([L17](../../enslopify/references/lessons-learned.md#l17)); `--inventory` writes the
   citations between sections for the routed-inputs check.
6. Compile, run the shape, vocabulary and page checks, and compare the main theorems byte for byte with the approved
   text. Integrated text goes through the next frozen-packet review like a proposal.

Also: keep reader-facing tags in statement titles; never redefine counters; locate every edit by quoted content, not
line number; re-apply each `partI-edits.md` item against the current text and record it applied, already met or
obsolete.
**After a polishing pass, hash every statement and proof body** (`assemble.py --hashes` before and after) and require
a written reason for every changed hash (`--compare-hashes OLD --reasons FILE`;
[L18](../../enslopify/references/lessons-learned.md#l18)).

## Revision rounds

After reviews or a referee round, compose each writer's prompt **mechanically** from the base template, a route
addendum (the author's decisions, the ranking of the reviews, growth caps) and a numbered item list for that writer,
each item with its source ([`rollout.revision.example.json`](../assets/rollout.revision.example.json)). Measure the
caps at integration. A writer–audit loop runs at most three rounds; the editor then decides what remains and
broadcasts it as drift entries to every writer ([L56](../../enslopify/references/lessons-learned.md#l56)).

## Records

- **The statement register**, one row per numbered statement: owner card, mathematical, exposition and rendered
  status, proof address, open findings, and the provenance (template: `REGISTER.template.md` of `enslopify`).
  "Checked" is written only after the author's reading; every status word has one published meaning
  ([L32](../../enslopify/references/lessons-learned.md#l32)).
- **The correspondence table** (routes L and LS only; each row has a `support`), merged from the writers'
  `correspondence.tsv` and checked with `check_correspondence.py` of
  [`honest-publication`](../../honest-publication/SKILL.md); campaign A's opening part had 657 rows and 807 names, every
  one in the closure of the main theorem.
- **The response tables** of every round, **the drift log** of every change to a frozen statement, and the
  snapshot manifests. `progress.log` and `STATUS` record what ran, not the mathematics.
