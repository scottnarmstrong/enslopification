# Claims, disclosure and status

What to say about who wrote the text and what was checked, how to mark its status, and what never to say. Examples
come from campaign A (route L), whose public repository is the model, and from campaigns B (route LS) and C (route S).

## 1. Three kinds of checking, named separately (route L)

A sentence such as "written by checking every statement against the Lean" merges three different things
([L30](../../enslopify/references/lessons-learned.md#l30)). Name each one, with its evidence:

| kind | done by | on record | evidence to link |
|---|---|---|---|
| kernel check of the formal proof | the Lean kernel | the formal proof terms check against the formal statements, with the listed axioms, trusting the kernel and the libraries | the formal source's verification log at the pin (in campaign A: a type comparison, an axiom check for the named results, a kernel replay of 100,168 declarations, only the three standard axioms) |
| comparison of statements with declarations | AI agents | reviewers compared each numbered statement with the declarations it rests on (hypotheses, definitions, quantifier order, normalizations, conclusions), using only declarations in the closure of the main theorem; their reports and the table record what they found | the correspondence table, its check, the process page |
| the prose arguments | AI agents wrote and reviewed them | nothing mechanical; the reviews are recorded | the process page |

Add the sentence that ties them together: a correct formal declaration does not by itself show that an English
statement has kept its hypotheses and quantifiers, or that a prose proof proves that statement.

**What a script verified, and what it did not.** Of the agents' comparison only the record is checked mechanically:
`check_correspondence.py` checks rows, closure and pins; the driver of `writing-workflow` checks each report's length
and verdict line. A label mentioned in a report is not a statement compared. Write "the agents compared every
numbered statement" only when **each item has its own review record**: a verdict, with the statement and the
declarations read. No script verifies that a reviewer compared a statement, nor that the comparison is right.

<a id="route-s-and-route-ls"></a>
## 2. Route S and route LS

**Route S: nothing is formally verified, and the text says so**
([L30](../../enslopify/references/lessons-learned.md#l30), [L43](../../enslopify/references/lessons-learned.md#l43)).
There is no kernel check and no correspondence table. The public claims are:

- **What was audited, by whom, and how.** By role, not by name: each frozen group of statements was audited alone by a
  reviewer of another model family, refute first; the handoffs between groups and the closure (the deduction of each
  main theorem from the frozen statements, line by line) were audited the same way; every departure from the source
  was audited before adoption; prose was reviewed by agents. Say how many rounds ran, and count only completed ones.
  An argument is "audited", never "verified" or "checked"; **a result whose proof is still open is listed as
  open**, and its claim stays marked provisional.
- **A public list of the departures from the source manuscript**: each changed statement, the reason, the audit that
  confirmed it. A suspected error is reported as "not proved here" with its place, never as "the source is wrong"
  without evidence.
- **The inputs, named**: the original manuscript and its authors; errata, earlier audit reports and heuristic notes of
  the author, if they were used. The author line and the credit given to the original are the author's decision
  ([L31](../../enslopify/references/lessons-learned.md#l31)); agents propose nothing there.
- **The same nonclaims**: no referee, no kernel, agreement between agents is not correctness.

**Route LS: the formalized part as in route L, the rest as in route S, with the boundary stated.** The boundary is
the `support` column of the correspondence table: `lean` (proved by declarations on the chain), `audited` (proved in
the paper only, audited as in route S) or `both` (a formal part and an audited part, such as a sharper bound; relation
`SHARPER`). It is not the `chain` column, which says what the listed declarations are. The introduction says where the
boundary is; the abstract names the two kinds of checking for their parts. The paper's original statements remain the
paper's: say which statement the Lean proves where it differs from the paper.
Wordings for both routes: [disclosure wordings](../assets/disclosure-wordings.md).

## 3. Authorship

- **The author line is the author's decision** ([L31](../../enslopify/references/lessons-learned.md#l31)). Agents never
  choose an author line or a persona. Campaign A's manuscript has a blank author line.
- **One wording, everywhere.** The abstract's last sentences, the introduction's provenance region, the title page
  (if it carries a note), the README of the manuscript, the repository description and the abstract in the citation
  metadata say the same thing in the same words. Two places that describe authorship in different words are a defect
  that only a reading of every page finds ([L29](../../enslopify/references/lessons-learned.md#l29)); check it
  mechanically as well: search every place for the exact sentence (the pre-publication checklist does).
- **What people did** (directed the work, approved the statements, read parts) is said in the author's words and no
  more strongly than it happened. A collaboration is never presented as a review.
- **The disclosure regions** are the trace gate's two exceptions: the introduction's subsection (two paragraphs of
  prose, no environments) and the last sentences of the abstract, each between the gate's marker comments. The
  introduction's region names the source (with its commit and link on routes L and LS), the kinds of checking, and the
  process page. Its text comes from the record ([provenance and credit](provenance-and-credit.md)).

## 4. Wordings: under construction, and finished

Fill in [the templates](../assets/disclosure-wordings.md), one set per route. The finished wording is shorter: the
kinds of checking are named, and the prose proofs remain subject to review. Rules:

- Switch wordings only when the author declares the text finished and the markers come off.
- **Preconditions** before a wording goes into the PDF: the table is public before any text says so; "compared every
  numbered statement" only as section 1 allows; the axiom sentence matches the log; the section it points to exists.
- If human mathematicians later read the text, say who read what, in the author's words.

## 5. Status words with defined meanings

Every status word on a public page is defined by the review it records and by what it does not mean, in the
[status table](../assets/status-table.template.md) ([L32](../../enslopify/references/lessons-learned.md#l32)): section
*reviewed* (the full review cycle ran; not that a human read it), section *checked* (the author read it and the
changes were made; not a referee's report), outline *draft*, *compared*, *edited* (one more model review each),
glossary *certain*, *probable*, *tentative* (the strength of an interpretation, not a review status). *Checked* is
only for a section the author has read (campaign A's map used it with two meanings). Statuses are dated. A status
of the explanation never implies that the formal result is unproved.

## 6. Under-construction markers

- **Where:** a banner at the top of the manuscript's page (state, date, what is under way, a link to the status table,
  "Do not cite it as a finished proof"); a note on the title page; the repository description; the links from companion
  pages ("under construction"); the process page's "it is not finished".
- **Removal:** only when the whole text is checked, by the author's decision; recorded in the changelog, together with
  the switch to the finished wording.
- The author may choose fewer markers; record the choice and keep the rest consistent.

## 7. Never claim

| claim | why not | say instead |
|---|---|---|
| the prose is checked, verified or correct | AI reviews are not a referee's report; reviewers share training and blind spots | written and reviewed by AI agents; not machine-checked; not refereed by human mathematicians |
| route S: the proof is verified or checked, or "independent of the source" | nothing is kernel-checked; the source was an input | audited by agents of another family, refute first; the original manuscript and its authors named as inputs |
| an agreement statistic as accuracy | campaign A's κ = 0.72 measured agreement between two AI readers on importance labels; accuracy (14 of 15 sampled sentences) was measured only on an earlier project ([L8](../../enslopify/references/lessons-learned.md#l8)) | κ measures agreement, not correctness; name the project on which accuracy was measured |
| the graph comparison checks the map | the reached sets matched the authors' record up to 50 of about 74,000 declarations; that compares sets ([L4](../../enslopify/references/lessons-learned.md#l4)) | it tests coverage at those roots, not edges, roles or English text |
| a loaded compiled build is a rebuild | "all build jobs up to date" means nothing was recompiled ([L33](../../enslopify/references/lessons-learned.md#l33)) | convenient for exploring; here is the rebuild recipe |
| anything stronger than the Lean | the main theorem's limits are part of the result | list the nonclaims on the statement page |
| priority, or a complete literature review | a description of features is not a literature comparison ([L58](../../enslopify/references/lessons-learned.md#l58)) | "not a systematic literature comparison or a claim of priority for each ingredient"; a table of mechanism, closest earlier result and present use |
| collaboration or a status as review | they record who took part and which agent review ran | say who read what |
| a complete or finished proof, while markers are up | the text is a draft | first draft, under construction |
| that a rewrite's check found "no error in the mathematics" | it compared the rewrite with its source, which shares its errors, and the formalization may already list some ([L65](../../enslopify/references/lessons-learned.md#l65)) | what the check compared and found; the errata carried, by ledger ID |
| anything citing an unpublished draft | readers cannot find what it quotes | publish the draft, or cite a public one |

## 8. The FAQ and its evidence table

Answer the questions readers ask (what is proved, what Lean checked and what agents checked, whether the English
statement is faithful, whether the graph verifies the explanations, how to report and cite) briefly, linking to the
exact anchor, never claiming beyond the statement page. End with the evidence table: one row per
check, with what it establishes and what it does not ([template](../assets/faq-evidence-table.template.md)).
