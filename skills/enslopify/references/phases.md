# Phases of the campaign

Each phase lists what it delivers, how it is checked, and the failure to watch. Times and sizes come from the
[worked examples](worked-examples.md). Use them to plan, not as targets.

## 0. Brief

- **Do:** choose the route ([routes](routes.md)). Measure the input: Lean files and lines, or manuscript pages,
  sections and numbered statements. Read the top-level statement, the verification record or the errata, and any
  heuristic notes by the author. Propose the decisions of [author decisions](author-decisions.md).
- **Deliver:** `BRIEF.md` (decisions only, each dated, with who approved it) and a **statement page**: the main
  theorem in words and in ordinary mathematics, with explicit nonclaims. Routes L and LS also give the formal
  statement verbatim, compared definition by definition (format: `honest-publication`).
- **Watch:** an unpinned source. Every later count, link and audit refers to one commit or one revision.

## 1. Map

- **Route L, LS:** compiled dependency graph, the closure of the headline results, comparison with the authors' record.
  In LS, match the paper's statements to declarations by content first; then record the chain status of the matched
  declarations, adding a second closure if a paper-facing layer exists, and record unmatched statements
  ([lean-dependency-graph](../../lean-dependency-graph/SKILL.md)). Then parts, units, key statements and unit outlines
  ([coarse-graining](../../coarse-graining/SKILL.md)).
- **Route S, LS:** the toy picture, then disjoint reading dossiers on the template, then the statement graph
  ([proof-skeleton](../../proof-skeleton/SKILL.md), steps 1–3). In LS, match the paper's statements to declarations
  by content, with a closed list of relations.
- **Check:** closures against the authors' record ([L4](lessons-learned.md#l4)). Dossier and outline lengths are
  measured on landing ([L7](lessons-learned.md#l7)).

## 2. Skeleton and architecture

- **Do:** diagnose the length and the tangle; write the minimal state and the induction hypothesis as interface; cut
  the modules by toy term; classify the departures; put the design choices to the author
  ([proof-skeleton](../../proof-skeleton/SKILL.md), steps 4–7). In LS, build the skeleton Lean-first
  ([L46](lessons-learned.md#l46)).
- **Gate:** ★ the author rules on the decisions. Trades of quantitative information are the author's
  ([L39](lessons-learned.md#l39)).

## 3. Pilot and simplify

- **Do:** write the pilot of the whole argument (the state, the hypothesis, the step by toy term, the endgame;
  [proof-skeleton](../../proof-skeleton/SKILL.md), step 8). Then targeted research questions and rounds of open search
  with two independent audits, adoption by rule and a yield curve
  ([simplification-search](../../simplification-search/SKILL.md)). The pilot absorbs each adopted change.
- **Gate:** ★ the author agrees the pilot. The comments become binding style the same day
  ([L24](lessons-learned.md#l24)).

## 4. Fix the standards

- **Do,** before the frozen statements are drafted, since their writers need the notation:
  - choose the exemplar, and the notation authority with a frozen table of symbols
    ([L48](lessons-learned.md#l48));
  - write `STYLE.md` and `DETAIL-STANDARD.md`, and the two-part structure;
  - install the shape, vocabulary, trace-gate and compile checks
    ([exposition-standards](../../exposition-standards/SKILL.md)).
- **Watch:** rules that are written and not measured ([L1](lessons-learned.md#l1)). Page allowances stay provisional
  until the two pilot sections of phase 6 are measured.

## 5. Freeze the statements

- **Do:** write the frozen statements in natural form, in groups that follow the architecture, and audit each group
  alone. Then audit the handoffs between groups against contracts the orchestrator writes, and then the closure: the
  deduction of each main theorem from the frozen text. Routes L and LS add the clause map against the Lean
  ([statement-spine](../../statement-spine/SKILL.md)).
- **Gate:** ★ the author approves. From then on, every change is drift.

## 6. Write and assemble

- **Do:** Part I first: setting, main theorems, heuristics, principal statements with their proof ideas, the
  deduction. Then two pilot sections on different sides of the proof, whose measured length sets the allowances;
  then the roll-out of the rest in parallel. Assemble continuously from the
  frozen files, so that frozen text is copied and never retyped ([L51](lessons-learned.md#l51)). Every section
  passes an owner review per principal statement, the mathematical review against the authority, a fresh reader, a
  prose-truth check and a delivery review ([writing-workflow](../../writing-workflow/SKILL.md)). Reconcile the
  citations between sections until a targeted re-check confirms every item
  ([cross-section-consistency](../../cross-section-consistency/SKILL.md)).
- **Watch:** allowances below what a complete proof needs ([L23](lessons-learned.md#l23)); collisions of notation
  ([L48](lessons-learned.md#l48)); integration errors ([L18](lessons-learned.md#l18)).

## 7. Draft milestones

- **Do,** at each complete draft:
  - a referee read of the whole paper and an author-persona read of Part I, by agents of another family;
  - adjudication of every suggestion against the text and the authority;
  - fixes through the section writers;
  - a diff audit of every revision;
  - a typographic pass over the rendered pages
    ([referee-adjudication](../../referee-adjudication/SKILL.md)).

  The stopping rule of each review loop is in referee-adjudication ([L49](lessons-learned.md#l49)).
- **Check:** the main theorems are compared byte for byte with the approved text after every pass.
- **Gate:** ★ the author reads each draft, rules on the editorial plan, and decides when the loop stops.

## 8. Publication

- **Do:** a status table with defined meanings, a process page, a changelog, markers until the author removes them.
  Routes L and LS add a correspondence table pinned to the commit. Route S adds the list of departures and audits
  ([honest-publication](../../honest-publication/SKILL.md)).
- **Before "finished":** every frozen statement matches its approved text (scripted); the register has no open
  finding and every statement a mathematical status; the disclosure matches the record; the author has read every
  part and removes the markers. With `math-paper-campaign` installed, also its final audit and completion test.

## Sizing the campaign

A smaller input needs fewer agents and fewer levels, not weaker checks.

| | small | medium | large |
|---|---|---|---|
| input | closure up to about 50,000 lines, or a manuscript up to about 60 pages | 50,000–300,000 lines, or 60–150 pages | more (A: about 410,000 attributed lines; C: 213 pages) |
| map (defaults) | units are the planned sections; 3–4 dossiers | units of 5,000–40,000 lines; 6 dossiers | parts and units; 8–10 dossiers |
| skeleton | toy picture, interface, decisions | full | full, with measured tangle |
| simplification | one round with paired audits | two or three | until the yield is small (C: five) |
| statements | one draft and one independent audit | groups with audits, handoffs, closure | the same, with drift log |
| roll-out | sections one at a time | the driver, two writer and three reviewer slots | more slots |
| referees | one, adjudication, confirmation | two | three, and a full read by another family |

**Never drop, whatever the size:** the list in [routes](routes.md#what-changes-skill-by-skill).

**Time.** Estimate by the throughput of a comparable finished phase ([L44](lessons-learned.md#l44)); the measured
timelines are in the [worked examples](worked-examples.md).

## The working repository

`scripts/init_campaign.py DIR --route {L,S,LS}` creates this tree (private), next to the public manuscript:

```
BRIEF.md                decisions, dated, with who approved them
STYLE.md                binding style; the author's calibration comments become rules here
DETAIL-STANDARD.md      what is written out, what is cited, what never appears, for a named reader
NOTATION.md             symbols: one meaning each, where defined, reserved letters
TERMINOLOGY.tsv         source nicknames and the literature terms that replace them
MORNING.md              morning list and overnight log
REGISTER.md             one row per numbered statement (statuses, owner, proof address, open findings)
statement.md            the statement page
DISCLOSURE.md           the one disclosure wording, used everywhere
map/                    (S, LS) TOY.md, dossiers/, MAP.md, NEW-MATH.md, DEAD-ENDS.md
search/                 (S, LS) round briefs, reports, audits, the yield table
spine/                  frozen statements, DRIFT-LOG.md; (L, LS) SPINE.md and CLAUSE-MAP.tsv against the Lean
prompts/                writer and reviewer prompts; prompts/superseded/ is never reused
proposals/<section>/    writers' proposals
reviews/<round>/        frozen packets with manifests, reports, response tables
rollout/                driver state
snapshots/              dated snapshots before every integration and publication
correspondence/         (L, LS) the correspondence table pinned to the commit
```

Keep the canonical manuscript in one place, edited by the orchestrator only. Old drafts are sources to check, never
competing authorities.
