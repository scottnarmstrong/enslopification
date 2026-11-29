# The reviews

Five kinds of review, each by a separate agent with a fresh context, on a frozen packet. A review that checks
faithfulness does not check readability, and the reverse: a main theorem that listed about forty labels passed every
faithfulness review ([L10](../../enslopify/references/lessons-learned.md#l10)). Prompt templates:
[`assets/prompts/`](../assets/prompts/); `review-preamble.md` is shared. General reviewer rules are in
`math-paper-campaign`.

## Common rules

- **Read-only, report printed.** The reviewer cannot write; it prints its report and the driver saves it. A prompt
  that asks a read-only reviewer to write a file produces nothing visible
  ([L22](../../enslopify/references/lessons-learned.md#l22)).
- **Frozen snapshot.** The verdict applies to the packet named in its manifest; `verify_packet.py --sources` says
  whether the text has changed since.
- **Another model family** than the writer of the packet.
- **Report format:** "Sources consulted" first, including every source the reviewer tried and could not reach, so
  that a refused tool shows at once; findings with id, severity (BLOCKER, MAJOR, MINOR), quoted location, evidence
  and exact repair; what was checked and found correct, each statement named by its label; what the review does not
  establish; then a **closing block of two lines: a coverage line (what was checked, which sources were read) and a
  verdict line.**
- **Report acceptance.** The driver accepts a report only if its last block has both lines
  (`require_last_block` of profile `reviewer-strict`) and cuts progress text printed before the report
  (`report_start`); a report without them is kept as `.rejected` and the job retried once. A report with a verdict
  but no coverage line says nothing about what was read ([L22](../../enslopify/references/lessons-learned.md#l22)).
  A report kept from an earlier run must pass the same rules, and is refused when its prompt has changed.
- **Authorities.** The natural spine for the text of every frozen statement. **Routes L and LS:** the frozen
  contracts and the clause map for what each statement must carry, and the Lean at the pinned commit for the
  mathematics, except where a statement's tag says `[support: audited]` (the authority is then the source lines and
  the audits) or `[support: both]` (each part against its own authority). **Route S:** the frozen statements, the
  contracts, the source lines named in the register's provenance column, and the audits that confirmed each
  departure; a statement with no audit behind it is a finding. An argument checked this way is audited, not verified.
- **The detail standard is in every brief** ([L61](../../enslopify/references/lessons-learned.md#l61)). A reviewer of
  a proof sketch (an opening part, an overview) reports only what is false or names a mechanism the proof does not
  use, never missing constants or literal events: in campaign C one auditor that asked for them turned Part I into
  Part II compressed, over four rounds.
- **Never retract silently.**

## Owner of a principal statement

One reviewer per principal statement, as a separate job, with three criteria:

1. **Correct** against the natural spine (a main theorem byte for byte), against every clause the clause map assigns
   to it, and against the authority: quantifier order, existence against "for every", uniformities, the order in
   which constants are chosen, every hypothesis; strength in both directions.
2. **Understandable from the preceding text.** The owner reads the manuscript in order up to the statement before
   opening any source, then inventories every symbol, object and quantifier and where it was defined.
3. **Serves its consumers.** The owner maps every use and tries to break the implication each use needs.

The criteria catch different things: in campaign A one main theorem failed (i) because it said the required data
exist, not that they are the objects constructed ([L11](../../enslopify/references/lessons-learned.md#l11)); a
statement can pass (i) and (iii) yet fail (ii) by using a term the text before it never defines.

## Mathematical review

Every proof step against the authority: correct, complete at the stated level of detail, never stronger than what is
established; each statement against its support (`lean`: the declaration exists, the main theorem uses it, it says what
the row claims; `audited`: the source lines and audits; `both`: both) and each cited literature result. **Gaps written
around in assertive prose are the main target.** In campaign A the first review of one pilot found two inputs used with
no statement to cite ([L19](../../enslopify/references/lessons-learned.md#l19)). The reviewer reads the writer's notes
beside the TeX, and answers whether the **least certain sentence** the writer named is correct, with the reason either
way: the notes can admit a gap that the TeX writes around.

## Fresh reader

An expert in the field with no project context and no access to the authority, the spine or the notes reads the
opening part and then the section in order. **Every guess is a finding**, even when every symbol is technically
defined. The reader also judges length against the approved pilots and ends with two sentences on what the section
proves and how; a summary that differs from what it is meant to prove is a finding about the section.

## Prose truth

Every explanatory sentence outside statements and displayed computations, and every table entry, is marked TRUE,
FALSE or UNSUPPORTED with evidence (a proof in the text, an authority, a cited source). **Every condition removed or
moved in a rewrite is traced to every place that uses it.** In a route-S campaign the first round by another family
read every proof and still returned 12 blockers, all false or overstated explanatory sentences
([L20](../../enslopify/references/lessons-learned.md#l20)). The reviewer also checks that every "proved in Section
X" points to a statement that says that, and that each proposed edit to the opening part is true.

## Re-check

The same roles, in new contexts, read the new version against their own earlier reports: each finding RESOLVED or
NOT RESOLVED with the current text quoted; each declined finding's reason judged, since a reason for declining is a
claim; new problems, especially those the fixes created.

## Delivery

The last review before a section is marked delivered. Hashes do not show that the PDF was built from the TeX, and a
read-only reviewer cannot recompile; so the stage's `build` has the driver recompile `standalone.pdf` from the
section file, measure its pages and list the labels no earlier report names (`build.txt`, frozen into the packet).
The reviewer checks the build, that the PDF matches the TeX, that every finding is closed or deferred to a named
owner, reviews each unnamed label, and checks the owner cards, the register's proof addresses, references and every
rendered page. It ends with DELIVER or NOT YET (the required items go before the closing block) and lists what it
did not check.

## Coverage

`check_coverage.py` compares what the reviews were asked to cover with what their reports name:

- **labels** from the register (`--register REGISTER.md --where section=15`), the section's statement environments
  (`--tex`), or a list: a label no report names is a gap. The delivery stage runs it; the editor again before
  integrating.
- **pages** (`--pages 1-50`): every page of a range must appear in a typography report's defects table or on its
  "Clean pages:" line ([`referee-adjudication`](../../referee-adjudication/SKILL.md)).

A gap is a fact about the reports. A label named or a page listed is only a claim: the check reads text, not work.
It counts label mentions, not citation sites: whether every citation of a statement was compared is settled by one
verdict per citation ID in [`cross-section-consistency`](../../cross-section-consistency/SKILL.md).

What these reviews do not establish is in the skill's
[honesty section](../SKILL.md#what-this-establishes-and-what-it-does-not).
