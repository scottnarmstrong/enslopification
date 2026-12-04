# Lessons learned

The failures met in three campaigns that took long agent-produced proofs to papers, and in later work of the same
kind, and the fix adopted for each.
- **Campaign A** (route L): a formal construction of about one million lines, released with no informal proof, taken
  to a two-part manuscript of 226 pages, then 265.
- **Campaign B** (route LS): a 166-page paper with a formalization of about 429,000 lines, taken to a 176-page rewrite,
  then 162 pages after polishing by another model family.
- **Campaign C** (route S): a 213-page manuscript with no usable formal proof, taken to a modular paper of 103 pages,
  and to 113 pages after a second main theorem was added.

Every skill in this collection cites these lessons by ID. Each entry says what happened, the fix as a rule, and the
skill that carries it.

Three lessons stand above the others:
- rules that nobody measures are not followed ([L1](#l1));
- reviews that check faithfulness do not check readability, and the reverse ([L10](#l10));
- the architecture of a long proof has to be found and imposed, not copied from its source ([L37](#l37)).

## Method

<a id="l1"></a>
### L1. Written rules were not followed until a program measured them

Campaign A repeated two failures of an earlier project of the same kind: statements shaped like the code ([L9](#l9))
and text that grew without limit ([L7](#l7)). The rules against both were already written down. What works is a
program that measures statement length, cross-references, forbidden vocabulary and pages per section after every
round, plus a reviewer whose only job is the rule.
**Fix:** enforce every measurable style rule by a script run after every integration (`exposition-standards`); give
the rest a dedicated reviewer.

<a id="l2"></a>
### L2. An agent's "done" is not evidence of work done

An agent reports a pass complete when it stops, whether or not the pass did its job. A pass meant to shorten a text
can return it longer.
**Fix:** measure pages before and after every pass. A pass is done when its measured allowance is met and its
response table is complete (`writing-workflow`, `enslopify`).

## Mapping the source

<a id="l3"></a>
### L3. A dependency graph read from source text was wrong in bulk

In campaign A the first graph was parsed from source text: 0.96 million references, about 57,000 of them resolved to
the wrong declaration. The graph read from the compiled files added 1.36 million references that the text missed,
nearly all implicit. A validation at 99% recall on explicitly cited edges hid an 8% gap in the closure.
**Fix:** extract references from the compiled files, attribute auxiliary constants to their owners, validate against a
closure ground truth, never only against cited edges, and label any text-derived graph as such
(`lean-dependency-graph`).

<a id="l4"></a>
### L4. The graph was compared with the authors' own record, and every difference explained

The release shipped a usage record for seventeen headline results. The compiled closure from the same roots had
74,093 declarations and the record 74,115. The 50 differences fell into two explained classes.
**Fix:** compare the closure with any record the authors publish, explain each class of difference, and say what the
comparison does not check (`lean-dependency-graph`, `honest-publication`).

<a id="l5"></a>
### L5. The development contains routes that the main theorem does not use

Alternative routes and dead copies sit beside the main proof. In campaign B, 9 of the paper's 78 numbered statements,
including its central reduction theorem, were proved but used by nothing on the chain, and 28 matches pointed to dead
declarations. An audit then reported an estimate "absent" after checking a dead copy, while a live twin proved it.
**Fix:** cite as evidence only declarations in the closure of the main theorem. Compute the closure of the
paper-facing layer separately. Before writing "not proved", search by the form of the statement for live twins
(`lean-dependency-graph`, `statement-spine`).

<a id="l6"></a>
### L6. Folders, names and comments record the history of the source, not its mathematics

In campaign A about three quarters of the code filed under one stage belonged to another, and the code named its
objects by nicknames. Stale comments marked a 41,500-line chapter as conditional; its hypotheses were proved inside
it. Numbered work items that the authors had made explicit did give a ready skeleton for three parts.
**Fix:** cut parts from the graph and the mathematics; translate nicknames in a glossary with confidence labels;
never infer an open input from comments or names, query its producer; reuse explicit decompositions
(`coarse-graining`).

<a id="l7"></a>
### L7. Outlines grew 4.4 times past their template because nobody measured

Each round of review added detail and none measured the total. In campaign B all eight proof notes overran their cap,
at 4,400–6,200 words against 4,000.
**Fix:** an allowance from the size of the unit, measured when a draft lands, with one retry that quotes the overrun;
the long version kept separately as notes (`coarse-graining`, `proof-skeleton`).

<a id="l8"></a>
### L8. Agreement between AI readers is not accuracy

Two independent readers labelled 2,424 candidate statements with Cohen's κ = 0.72. Agreement measures consistency,
not truth. In campaign C three of eight readers independently proposed the same geometric simplification, and a
dedicated research job found it invalid.
**Fix:** publish agreement as agreement; measure accuracy separately; never adopt on one reading, and never treat two
agreeing readings as proof (`coarse-graining`, `simplification-search`, `honest-publication`).

<a id="l36"></a>
### L36. A release can declare its headline theorem twice

A release contained a challenge file stating the main theorem with a placeholder proof, and the solution proving it
under the same name. An extraction that kept the first one would mark the placeholder as the main theorem.
**Fix:** stop on any name declared in two modules; exclude modules the roots do not import; flag every declaration in
the closure whose proof uses `sorry` (`lean-dependency-graph`).

## Skeleton and simplification

<a id="l37"></a>
### L37. The logic of a tangled proof lives in unnumbered prose; its skeleton must be found, not copied

In campaign C, 68 numbered statements carried the 1,069 nodes of the reviewed dependency graph. Most of the argument
sat in prose that no label named. The paper became short and modular only after a toy picture of the proof (two
inequalities for two small quantities) framed the reading. Then the minimal state and the induction hypothesis
became the interface, and each module supplied one term of the toy picture or handled one named departure from it.
**Fix:** toy picture first; read the source once in capped dossiers; write the state and the hypothesis as numbered
clauses with producers and consumers; delete or merge any module that supplies no term (`proof-skeleton`).

<a id="l38"></a>
### L38. The tangle is found by measurement, and replacing it needs the author's ruling

In campaign C one section cited 14 others and two sections cited each other. That block was exactly where an earlier
formalization had stalled. Its causes were history carried as state, a hypothesis weaker than its consumers needed,
and coupled tolerances. The author ruled that the block be replaced, not repackaged, with every departure
classified and class-2 changes approved.
**Fix:** measure the cross-citation matrix and its cycles; name each cause of length with its cost; ask for the
replace-or-repackage ruling with the map in hand (`proof-skeleton`).

<a id="l39"></a>
### L39. Quantitative information the author values is not the orchestrator's to trade

Of eight architecture decisions in campaign C, the author approved seven as recommended, and rejected the one that
would have weakened a sharp quantitative estimate.
The deferred wish behind that ruling was not listed, and came back after publication as a new theorem.
**Fix:** put every trade of a constant, a tail, a uniformity or generality to the author with its cost; check the
factual premise of the author's reason; put every deferred wish on a list that returns at each draft
(`proof-skeleton`, `enslopify`).

<a id="l40"></a>
### L40. Simplification search pays when two independent audits gate adoption, and its yield says when to stop

In campaign C, explorers proposed savings in three areas per round, and two refute-first auditors checked every
candidate against the source. The confirmed yields were 23.5, 9.5 and 4.8 pages, taking the estimate from about 150 to
about 110, within 6% of the first draft (103 pages). Explorers overclaimed by 1.5–2×. The first broad round had found
only 2–4 pages and refuted its own big ideas; three of the first five targeted questions came back INVALID. **Fix:**
adopt only what both audits confirm; ledger every refutation; from the second paired round, stop when a round yields
under about 5% of the estimate and the explorers report a floor (`simplification-search`).

<a id="l41"></a>
### L41. Parallel revisions of frozen groups left handoffs open until the orchestrator wrote the contracts

In campaign C six statement groups were drafted and audited in parallel. Round-1 revisions cut the statement surface
from about 25 to about 17 typeset pages, but the second audit round returned all six groups REOPEN. Most of the
repairs sat at handoffs between groups: a constant fixed in one group and used in another, a reach budget, a
threshold. The orchestrator then wrote eleven exact contracts, each naming its owner, and the closure audit passed.
**Fix:** audit each group alone, then audit the handoffs against contracts the orchestrator writes, then the closure
(`statement-spine`, `cross-section-consistency`).

<a id="l42"></a>
### L42. The consumer of a statement is its best auditor

In campaign C an independent audit froze a new main theorem. The writer of the deduction that used it then found that
one clause held almost surely for each value of a parameter separately, while the deduction needed one event for all
values. In campaign B, reading proofs to write notes found seven facts that matching statements had not shown.
**Fix:** route every writer's "the statement I use does not give me this" to the drift log as evidence; give owner
reviews the task of mapping every consumer (`statement-spine`, `writing-workflow`).

<a id="l43"></a>
### L43. A source with no authority is evidence: audit before reuse, record suspected errors, never repair silently

In routes S and LS the source may be wrong, and a gap between it and what is proved is not always an error in it.
In campaign B, one statement was proved with half its printed exponent. Nothing downstream needed more, and a later
comparison found no error in the original. In campaign C a moment bound the author hoped for was already known to be
false under the assumptions.
**Fix:** audit the source packet by packet before reuse; keep an errata ledger and a dead-ends catalog; state the
proved strength without comment; say "not proved here", never "the paper is wrong", without evidence (`routes`,
`proof-skeleton`, `honest-publication`).

## Statements

<a id="l9"></a>
### L9. Statements took the shape of their source

In campaign A the first drafts copied the Lean's long conjunctions and packaging. Propositions ran to nearly a page,
one section was 92% definitions, and one definition had 776 words. A manuscript's tangle produces the same effect: in
campaign C, statements that "specify which earlier data give each assertion".
**Fix:** natural form (one result per statement, quantifiers first, conclusion displayed, objects set up before it,
side conditions in later lemmas), caps enforced by a program, and a clause map or closure audit showing that nothing
was lost (`statement-spine`, `exposition-standards`).

<a id="l10"></a>
### L10. A main theorem that listed about forty labels passed the faithfulness reviews

The first detailed main theorem of campaign A had a conclusion that listed about forty labels of other results. It
passed the owner and fresh-reader reviews, which judge faithfulness, and was restated as five clauses.
**Fix:** the shape check covers main theorems (at most 250 counted tokens and 8 references; other statements at most
4 references): a statement must state, not list. Ask of every main theorem whether a referee would accept it as the
statement of the result (`statement-spine`, `exposition-standards`).

<a id="l11"></a>
### L11. A principal statement was weaker than the authority

A detailed main theorem first said that data with the required properties exist, not that they are the objects
constructed. Its owner rejected it; the repair changed a frozen statement and went to the author.
**Fix:** owner reviews check strength in both directions; every change to a frozen statement follows the drift
protocol (`statement-spine`, `writing-workflow`).

<a id="l12"></a>
### L12. "There exists" against "for every" is settled by the authority, not by the natural reading

A reconciler with the Lean open judged "for every admissible choice of constants" faithful. The producing declarations
concluded "there exist a run and a choice such that …", and the independent review returned the sentence as a
blocker.
**Fix:** the clause map quotes the quantifier shape of every producing statement. Threshold words ("eventually",
"admissible") are not evidence of universality. The independent review stays mandatory (`statement-spine`).

<a id="l13"></a>
### L13. Hypotheses moved out of statements had to be put back

After a referee round, hypotheses that had been moved from lemmas into the surrounding prose were restored inside the
statements. A statement shortened that way passes a word cap and reads well, while its users silently lose a
condition.
**Fix:** a statement carries every hypothesis its users rely on. Meet a cap by splitting or by defining objects
earlier, never by moving hypotheses out (`exposition-standards`, `statement-spine`).

<a id="l14"></a>
### L14. Definitions crowded out the theorem

In campaign A the main theorem first appeared on page 32; the second draft rebuilt Part I around it and stated it on
page 14. In campaign B a definition still lacked its chain: a sum without its index set, a remainder without its
initialization.
**Fix:** define in the opening part only the public objects needed to state the theorem, each by formula with one
sentence of purpose. Trace every principal object through its definition chain. Track the page of the main theorem
as a number (`statement-spine`, `exposition-standards`).

<a id="l15"></a>
### L15. The formal statement is not the theorem a reader wants

The literal formal statement followed an exported specification, with conventions for junk values, abstract copies
and hypotheses weaker than what is built. The theorem a reader wants is the detailed construction.
**Fix:** state the natural main theorem first. Keep the literal formal statement, and every clause that exists only
for the formal interface, in a separate section (`statement-spine`, `honest-publication`).

<a id="l16"></a>
### L16. One drafter's spine is one opinion

The choice of principal statements fixes the architecture of the whole paper, and a single drafter fixes it on one
reading. In a route-S campaign, an independent spine check reordered the architecture: an object had been used before
the theorem that quantifies over it.
**Fix:** two independent drafts, or one draft and an independent review; a reconciliation listing the structural
decisions; author approval before freezing (`statement-spine`).

<a id="l56"></a>
### L56. Freeze a small surface; later lemmas are editable targets

A formalization campaign froze 54 statements and 280 definitions, and one defect set off a cascade of versioned
successors across 14 files. In campaign A only the main theorems, about fifteen principal statements and the public
definitions were frozen. Lemmas were editable targets logged with their source and consumer, and four drift entries
went to the author in three days.
In campaign C, writer–auditor loops could not settle defects in frozen statements; the orchestrator decided them
as drift entries.
**Fix:** freeze about 15–25 statements (at most a few dozen); log the rest as editable targets; cap revision rounds
at three and route requests for a successor statement to the orchestrator (`statement-spine`).

<a id="l52"></a>
### L52. Write the deduction first, and count open inputs, not pages

Volume hides the absence of a route: in formalization campaigns, tasks closed one conditional lemma and exposed the
next, and one lane wrote 110,000 lines without assembling its target. Campaigns A and C wrote and reviewed the
deduction of the main theorems from the principal statements before any proof section.
**Fix:** write the deduction first and list its inputs; report progress as open inputs (stated, proved in a delivered
section, cited correctly); write no section that feeds no input (`statement-spine`, `writing-workflow`).

<a id="l53"></a>
### L53. Constants come from the authority, and smallness conditions go in one ordered table

In campaign B the paper said "sufficiently small" throughout, while the Lean fixed every parameter. The paper's bound
on the main small parameter was ten times weaker than the Lean's. Two referee gaps came from smallness conditions
imposed piecemeal.
**Fix:** a parameter table (quantity, earlier choices it depends on, choice rule, uniformity, source), ordered so that
the displayed list is a valid order of choice (`statement-spine`, `exposition-standards`).

## Writing

<a id="l17"></a>
### L17. Numbering broke between parallel sections

The proof sections were first lettered and later renumbered to continue the opening part. Numbers collided, and
typed numbers went stale.
**Fix:** writers never redefine counters; numbering is global; every numbered item is referred to by `\ref`
(`writing-workflow`, `exposition-standards`).

<a id="l18"></a>
### L18. The editor's integration introduced errors

Integration stripped reader-facing tags that a main theorem refers to, and a deletion left a sentence broken.
**Fix:** the integrated text goes through the same reviews as proposals; main theorems are compared byte for byte
with the approved text after every pass; after a polishing pass, hash every statement and proof body and require a
reason for each changed hash (`writing-workflow`).

<a id="l19"></a>
### L19. A pilot assumed what it had to prove; another dropped a hypothesis

One pilot used two inputs as hypotheses with no statement to cite. Another omitted a bound that the authority carries,
and without it one of its identities fails.
**Fix:** every input is a labelled statement that exists, or a written request to the section that must prove it; the
mathematical review checks every step against the authority (`writing-workflow`, `cross-section-consistency`).

<a id="l20"></a>
### L20. Fluent explanatory sentences were false

A sentence attributed an extension to the wrong estimate. In a route-S campaign, the first round by another model
family verified every proof and contract, and still returned 12 blockers, all false or overstated explanatory
sentences.
**Fix:** a prose-truth review marks every explanatory sentence true, false or unsupported, with evidence, and traces
every removed condition to its uses (`writing-workflow`).

<a id="l21"></a>
### L21. Parallel sections cited each other for more than the cited statements said

Proofs cited each other's lemmas for what the cited proof gives but its statement omits. In campaign A the targeted
re-checks found new mismatches created by the repairs, and only a full sweep of about 870 citation sites found the
rest.
**Fix:** the routed-inputs check (MATCH or MISMATCH for every citation), repairs on both sides, re-checks that include
the repair sites, and one full sweep before stopping (`cross-section-consistency`).

<a id="l22"></a>
### L22. Reviewer failures are silent

A reviewer with read-only permissions cannot write the report file it was asked for, and a lookup it may not run is
skipped. Saved reports also began with progress messages instead of the report.
**Fix:** reviewers print their report as their final answer; the driver accepts it only if its last block has a
verdict and a coverage line; test a profile's permissions before a round (`writing-workflow`).

<a id="l23"></a>
### L23. Page plans made before the pilots were too small for the hardest sections

In campaign A the plan put the proofs at about 120 pages; drafts had about 190, then 220. In campaign B, removing every
pointer to the code took the draft from 86 to 163 pages. Each quality pass after a complete draft added 2–9%.
**Fix:** derive allowances from the measured frozen statements and the pilots; set the ceiling with the passes still
planned; for the hardest sections make completeness binding and police padding; bring a projected overrun to the
author with measured options (`writing-workflow`, `enslopify`).

<a id="l24"></a>
### L24. The author's calibration of the pilot is the most valuable input

Pilots read by the author before the roll-out set the level and length of everything after. In campaign C the
author's comments on the pilot fixed the notation standard, the style of theorem statements, and the level of
explanation.
**Fix:** pilot first; turn every calibration comment into the binding style file the same day (`writing-workflow`,
`proof-skeleton`).

<a id="l48"></a>
### L48. Parallel drafting collides notation; freeze the symbols before the writers start

In campaign B seven sections were drafted in parallel from separate notes. The first whole-draft review found 23
symbols with two or more meanings (one letter had four), 8 used before definition, and 5 objects defined twice. A
later pass made 19 renames across 358 occurrences.
**Fix:** a notation authority (often an exemplar paper) and a frozen table of symbols with reserved letters, in every
writer's brief; one owner per shared object; check that a new symbol is free before any rename
(`exposition-standards`, `cross-section-consistency`).

<a id="l51"></a>
### L51. Assemble continuously from the frozen text

When writers retype frozen statements, paraphrases drift into the paper. In campaign C an assembler built the paper
at every integration: it pulled each frozen statement from its frozen file, stated each principal statement once, and
logged every drift: 5–7 printed statements had drifted at each integration.
**Fix:** the assembler, not the writer, places frozen text. Integrate every delivered section the same day
(`writing-workflow`).

<a id="l57"></a>
### L57. Agent exposition reviews stay local; ask the global questions and end with a comprehension test

In campaign A, agent exposition reviews returned ranked local findings. None asked for a dependency map, a worked
example or an account of why the induction closes, which were the top requests of the human readers.
**Fix:** give exposition reviewers the global checklist (`exposition-standards`). Run an author-persona read of Part I.
End each editorial pass when fresh readers explain the named mechanisms correctly from the text alone
(`referee-adjudication`).

<a id="l61"></a>
### L61. A correctness review of proof sketches destroyed their readability

In campaign C the auditor of Part I against Part II read the proof ideas as claims and asked for literal events and
constants. It stayed open for four rounds, and Part I became Part II in compressed form; the author-persona read
returned NOT READY. One sentence in the auditor's brief settled it: sketches carry no constants and need not be
complete; report only a sketch that says something false or names a mechanism the proof does not use.
**Fix:** put the detail standard into every reviewer's brief; give sketches a template (role, mechanism, pointer, no
constants) (`writing-workflow`, `exposition-standards`).

<a id="l62"></a>
### L62. Over-definition was measurable, and only a measured target removed it

An agent-written draft defined several times more local objects per page than its exemplar, gave letters to
expressions a formula writes in a few symbols, used letters with several meanings and numbered its constants. The
rulebook already forbade much of this, but nothing counted it. A reader's critique supplied counts; whole-paper letter
and parameter tables and measured targets then brought the density below the exemplar's and shortened the paper. What
the reader still found afterwards was what no script counted.
**Fix:** count the rulebook's countable rules by script, before and after, and gate every integration on them
(`readable-rewrite`).

## Review and revision

<a id="l25"></a>
### L25. Referees find real gaps; their proposed fixes are often wrong in detail

Three referees read the whole first draft of campaign A. Every suggestion was adjudicated against the text and the
Lean before anything was applied, and five real gaps were filled from the Lean's own arguments. A referee's diagnosis
can be right while the change it proposes says more, or less, than the authority proves.
**Fix:** never apply referee text directly: adjudicate every suggestion, apply through writers, confirm before
integration (`referee-adjudication`).

<a id="l26"></a>
### L26. Human readers outrank agent reviewers

Agent reviewers propose renaming terms that a human expert uses on purpose, and miss the global devices human readers
ask for ([L57](#l57)).
**Fix:** editorial plans rank human readers above agents, keep every term a human reader uses, and record the source
of every planned change (`referee-adjudication`).

<a id="l27"></a>
### L27. Another draft of the same proof may have better devices and weaker statements

Another group's draft of the same proof had better presentation devices (an "Idea of the proof" with one display per
step, interpreting sentences after definitions) and weaker statements.
**Fix:** compare with any other draft; adopt devices, import no statements; treat every flagged instance as a class
and search the whole text (`referee-adjudication`).

<a id="l28"></a>
### L28. Source vocabulary leaks into the paper

Writers reuse the source's words: nicknames, packaging names, private terms, and Lean names. Each is defined somewhere
and still reads as jargon.
**Fix:** a terminology table before writing; the vocabulary check rejects source names and process words in the TeX,
comments included (`exposition-standards`).

<a id="l29"></a>
### L29. Typography needs eyes on every page

A clean compile says nothing about broken displays, half-empty pages, a one-word line before a display, or two
passages that say the same thing.
**Fix:** a typographic pass over the rendered pages with a defects table before any release
(`referee-adjudication`, `honest-publication`).

<a id="l49"></a>
### L49. Same-family referee rounds converge; then another family still finds principal repairs

In campaign B, four rounds by the writers' family brought gaps and errors on one half from 24/32 to 1/6. In round 4,
four of seven new findings came from the round-3 fixes. A polisher of another family then made seven groups of
principal repairs, scripted 132 identities and cut 10.3%. In campaign C each draft got a referee read and an
author-persona read by another family, and a diff audit of every revision.
**Fix:** stop same-family rounds when counts reach single digits and regressions dominate; then a required pass by
another family; audit every revision on its diff (`referee-adjudication`).

<a id="l63"></a>
### L63. A second reader's rules that conflict with the rulebook go to the author first

A designated reader's critique listed its conflicts with the rulebook before anything else, each with both texts, the
rule's source tag and boxes to tick. The author took the reader's form over two of the orchestrator's hypotheses and
kept one of his own rules, saying what replaces the practice the reader objected to.
**Fix:** record a designated reader's rules with their own source tag, list conflicts first, and let the author decide
each (`readable-rewrite`).

<a id="l64"></a>
### L64. Bringing a paper into line with its formalization means its statements, not its proofs

A sync of an approved draft with its later formalization adopted every formal proof route and every erratum fix as
the formal proof has it. It rewrote a large part of the text, replaced correct printed proofs by longer formal routes,
grew the paper and retired the ledgers, and it was rejected. Most deviations had been chosen for reasons of
formalization. A minimal patch of the approved draft fixed the same errors and kept nearly every printed proof.
**Fix:** the formalization is the authority for statements, the approved draft for proofs; classify every item;
patch, never rewrite; keep the ledgers with new places (`errata-patch`).

## Operations

<a id="l34"></a>
### L34. A shared machine limits what may run at once

Compiling a development of about one million lines takes hours, and reading its compiled files takes gigabytes per
process. Two such jobs at once starve every other user of a shared machine.
**Fix:** one heavy job at a time, throttled; chunked extraction; never rebuild what an official cache provides
(`lean-dependency-graph`, `enslopify`).

<a id="l35"></a>
### L35. Work done while the author is away needs a list of decisions

Long unattended runs meet decisions that are the author's. Taken silently, they change the text without approval.
Left untaken, they stop the run.
**Fix:** take only reversible provisional decisions, never change a frozen statement, and queue each decision as you
go, with the provisional choice and how to revert it (`enslopify`).

<a id="l44"></a>
### L44. Estimate time from measured throughput

A plan in campaign A estimated 10–14 days. The first complete draft came 17 hours after the release, and the second
after 32 hours. Campaign C reached its first complete draft about 13 hours after starting. An orchestrator estimated one
to two days for a job a third the size of one it had just finished in 15 hours. **Fix:** estimate as (size ÷ size of a
finished comparable job) × its measured duration, adjusted for the number of workers; name the real bottleneck
(`enslopify`).

<a id="l47"></a>
### L47. Verify every launch; an unverified job can run to completion on nothing

In campaign C an audit received an empty prompt, because its launch script changed directory before reading a
relative path. It ran to the end and produced a report about nothing. In campaign A, reader batches stalled mid-task
when accounts hit their usage caps.
**Fix:** absolute paths; a preflight that checks the prompt, the output path and the permissions; a look at every
log head within a minute; unattended batches on capacity that cannot run out (`writing-workflow`, `enslopify`).

<a id="l54"></a>
### L54. Questions to the author go in the final message of the turn

In campaign B the author asked four times for a list. The orchestrator had answered twice, in
text written between tool calls, which the author did not see.
**Fix:** every question to the author and every answer goes in the final message of the turn, printed plainly
(`enslopify`).

<a id="l55"></a>
### L55. Concurrency of agents is a decision about quota

Fourteen strong agents at once exhausted a session's quota in campaign B. The author then fixed a cheaper strong model
for subagents, no nested agents, and waves of at most three.
**Fix:** before the first fan-out, state the model, effort and number of concurrent agents per role, and get approval;
size waves to the quota, not to the number of sections (`enslopify`, `writing-workflow`).

<a id="l60"></a>
### L60. Validate tools on known ground truth before the input arrives

Before campaign A's release, the mapping tools were validated on an earlier development with a known compiled graph
and decomposition, and a runbook fixed the order of the landing and a default for each judgment call. The deliverable
existed 54 minutes after the release landed.
**Fix:** validate every mapping tool on an input with known structure; write the runbook with defaults; never edit a
pipeline while it runs (`lean-dependency-graph`, `proof-skeleton`).

## Publication

<a id="l30"></a>
### L30. One sentence merged three kinds of checking

A draft abstract said the text was written by checking every statement against the Lean. That merges the kernel check
of the formal proof, the agents' comparison of statements, and the prose, which nothing checked mechanically.
**Fix:** name each separately; in route S, say that nothing is formally verified (`honest-publication`).

<a id="l31"></a>
### L31. Authorship is the author's decision

Who is named on a text written by agents, and how the agents are credited, is the author's decision alone.
**Fix:** agents never choose an author line or a persona; one disclosure wording, used everywhere
(`honest-publication`).

<a id="l32"></a>
### L32. Status words must each mean one thing

"Checked" ended up meaning an agent's comparison for an outline and the author's reading for a section. In campaign B,
correspondence rows read as equivalences were, on inspection, 104 exact, 171 specializations, 236 ingredients and 11
sharper on the page.
**Fix:** a status table with one defined meaning per word; correspondence rows classified by relation; markers until
the whole text is checked (`honest-publication`).

<a id="l33"></a>
### L33. Loading a compiled build is not rebuilding it

A released build reuses compiled files and checks checksums. It does not rebuild the proof.
**Fix:** release builds with checksums and a check in a fresh clone, and state what loading them establishes
(`lean-dependency-graph`, `honest-publication`).

<a id="l45"></a>
### L45. "No trace of the formalization" must be a gate script

Campaign B's first draft had 213 inline Lean markers, an appendix of 196 declarations, and arguments that pointed to
the code. The author rejected any argument that defers to code. A gate script then had to report zero hits before
every commit. Its one exception was a provenance region of fixed shape.
**Fix:** write the gate before the first draft; run it in every writer's loop and at every integration; make
exceptions structural, never a list of allowed words (`exposition-standards`, `honest-publication`).

<a id="l46"></a>
### L46. In route LS, build the skeleton from the Lean; the paper's citation graph bakes in its decomposition

In campaign B the author rejected a skeleton built from the paper's 78 statements and their citations. Between the
same statements there were 125 citations in the paper's proofs and 822 Lean dependencies. Only 60 were in both, and
30 citations had no Lean dependency at all.
**Fix:** nodes are chain declarations matched to paper statements plus the unmatched ones the chain needs; edges are
contracted closure edges; paper labels are annotations; show the author the comparison (`routes`, `coarse-graining`).

<a id="l50"></a>
### L50. A paper for readers has two parts: what is true and why, then the proofs

Campaigns A and C split the paper into Part I and Part II. Part I gives the setting, the main theorems in full, a
heuristic account of why the proof works, every principal statement with the idea of its proof, and the deduction.
Part II gives the proofs. Readers and the author judged the argument from Part I alone. A referee could then check
Part II module by module.
**Fix:** two parts by default; Part I states and explains, never lists; Part II proves, at referee level and not
pedantically (`exposition-standards`, `statement-spine`).

<a id="l58"></a>
### L58. Priority claims need their own search of the literature

In campaign B an introduction review recorded that the comparison with the closest literature was complete. A later
search found four close precedents missing, and reviewers of another family flagged attributions that omitted a
hypothesis of the cited theorem.
**Fix:** search for priority separately; check every attribution against the source itself; never record a literature
review as complete (`honest-publication`, `referee-adjudication`).

<a id="l59"></a>
### L59. Research byproducts and private sources stay private

Campaigns produce research beyond the paper (open problems, side studies), and use private sources: readers' notes,
other groups' drafts, the author's remarks. Once pushed, any of these can be copied.
**Fix:** keep byproducts in an ignored folder outside every pushed repository; ask before publishing anything from
it; add its topics to the hygiene pattern list so that a public commit mentioning them fails (`honest-publication`).

<a id="l65"></a>
### L65. A rewrite inherits its source's errors, so its check cannot say there are none

A reading guide said that the check of a rewrite found no error in the mathematics of the earlier draft. The check had
compared the two drafts, and the formalization of the earlier draft already listed confirmed errors that the rewrite
had not corrected.
**Fix:** carry the confirmed errata of any running formalization or audit, at the start of a rewrite and before
release; say what a check compared; list the errata carried, by ID (`honest-publication`, `readable-rewrite`,
`errata-patch`).

## Adding a lesson

Append a new lesson with the next free ID at the end of its group. Never renumber or delete one: other skills link to
the IDs. Give what happened, the fix as a rule, and the skill where the rule now lives. Then add the rule to that
skill and cite the ID there.
