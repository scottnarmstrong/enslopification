# Author decisions, when to ask, overnight mode

The author owns the mathematics the paper claims, its shape, its length and its name. The orchestrator proposes, with
a recommendation and measured consequences, and records each ruling with its date in `BRIEF.md`. Everything else the
orchestrator decides and records.

## Decisions for the brief

Propose each with a recommended option. The examples come from the three worked campaigns.

| # | decision | examples |
|---|---|---|
| D1 | **Route and authority.** L, S or LS; the pinned commit or revision; what counts as proved. | A: the closure of the headline results at the pinned commit. B: the Lean for what was proved, the paper as a suspect draft. C: no authority; refute-first audits decide. |
| D2 | **Principal results.** Which theorems the paper states, and in which form. | A: the detailed construction first, the formal statement in a section of its own ([L15](lessons-learned.md#l15)). C: one theorem at first; a second, structural one added after the third draft ([extensions](extensions.md)). |
| D3 | **Replace or repackage** (routes S, LS). May the architecture change the mathematics? | C: replace the tangled sections; departures expected; class 2 needs a ruling ([L38](lessons-learned.md#l38)). |
| D4 | **Reader, exemplar and detail.** The named reader; the exemplar paper whose style to copy; the detail standard. | C: an earlier paper by the same group, its notation and statement style binding. B: specialists; every argument complete on the page. |
| D5 | **Structure.** Two parts (Part I: the theorems, the heuristics, the principal statements and proof ideas; Part II: the proofs) or one. | A, C: two parts ([L50](lessons-learned.md#l50)). |
| D6 | **Formal traces** (routes L, LS). Whether Lean names may appear. | A, B: none in the text; one provenance paragraph; a correspondence table kept separately ([L45](lessons-learned.md#l45)). |
| D7 | **Citation policy.** What is cited rather than proved. | Standard results cited exactly, with hypotheses checked against the source. |
| D8 | **Workers and quota.** Models, effort, number running at once, no nested agents. | B: a fan-out of fourteen strong agents exhausted the quota; the author then fixed a cheaper model for subagents and a cap ([L55](lessons-learned.md#l55)). If only one family is available, say so in the brief and the disclosure, and use fresh-context reviewers with different briefs; it is a weaker check. |
| D9 | **Length.** Total pages, share per part, who may exceed. | A: 226 pages, then 265. C: estimated from measured density, about 110; drafts of 103–113. |
| D10 | **Authorship, disclosure, visibility, markers.** | A: author line blank; written in public; markers until the whole text is checked ([L31](lessons-learned.md#l31)). |

## Checkpoints

Agree the plan before any work starts. Then stop for the author at the map and its decisions, the pilot, each search
round (unless pre-approved), the start of writing, each draft, an extension plan, and every publication. In campaign C
the author also fixed standing rules that every brief carried: no section is read twice and no research job is
redundant; details must not grow; the author sets the sequence of final reads; stop before publishing.

## Later decisions that are always the author's

- The architecture and its design decisions; every class-2 departure; anything that trades away quantitative
  information: a sharper tail, a constant, a uniformity ([L39](lessons-learned.md#l39)).
- The pilot, and every change to a frozen statement (drift), including rewordings meant only for readability.
- The wording of the main theorems and the scope of the result.
- Removing a proved result from the text.
- The level of detail and the length after the pilot and each draft; any overrun of an allowance by more than a page,
  with measured options ([L23](lessons-learned.md#l23)).
- Stopping the simplification search, and stopping referee rounds.
- Authorship, disclosure wording, every push of a new draft, publication, removal of markers.
- Expensive resource use: compiling a very large development, long multi-agent runs.

Do not ask about what the authority settles, routine repairs or reversible editorial choices. Make the choice, record
it, and list it in the morning list if the author might disagree.

## How to put a decision

- One entry per decision, standing on its own: the question, the options with their measured consequences, a
  recommendation, and what happens by default.
- Keep the evidence in a file the author can open.
- Ask several independent questions at once.
- **Put every question, and every answer to the author's questions, in the final message of the turn.** Text written
  between tool calls is often not seen ([L54](lessons-learned.md#l54)).

**Pre-approvals.** The author may pre-approve a class of decisions, for example "adopt whatever both audits confirm"
or "fix what the referee finds if it is local". Record the scope word for word in `BRIEF.md`, apply it only within
that scope, and list each use in the morning list.

## The deferred list

Every wish a ruling defers ("not now", "after the outline", "later, if it is cheap") goes on a deferred list in
`BRIEF.md` with an owner, and comes back at each draft milestone. In campaign C one deferred wish was missed, and
returned after publication as a second main theorem ([L39](lessons-learned.md#l39), [extensions](extensions.md)).

## Overnight mode and the morning list

Overnight mode starts when the author says so, or says they will not be available, and ends when the author replies. In
it:

- Work through every step that is reversible: reading, search rounds, audits, reviews, adjudications, repairs on
  proposals, integration, typography, measurements.
- Take a provisional default for each author decision and record how to revert it. Do not apply a decision that
  cannot be reverted.
- Never do any of the following: change a frozen statement or a main theorem; adopt a class-2 departure outside a
  pre-approval; delete a proved result; change the authorship or disclosure; make a repository public; publish a new
  kind of claim.
- Snapshot before every integration. Push only what the author has authorized.
- Write the morning list as you go, not at the end.

`MORNING.md` (template: `assets/MORNING.template.md`) has four parts, in this order:
1. a summary of three to six lines: measured pages, build, checks, what changed;
2. the rulings needed: for each, the question, the options, the provisional choice and how to revert it, and the
   evidence;
3. items for information;
4. a timed log.

When the author replies, record each ruling in `BRIEF.md` with its date, apply it, and archive the list.

## When the author's rule and a check disagree

The author's latest explicit ruling wins over the style file and over any check, and is then written into the style
file so that the checks agree with it. For example, an author may rule that page figures for the hardest sections are
guides, not caps. The style file then records the rule and the reason, and writers report measured length with
reasons instead of cutting ([L23](lessons-learned.md#l23)).
