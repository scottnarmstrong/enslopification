---
name: honest-publication
description: Publish a manuscript written by agents from a Lean development (route L), a messy manuscript (route S) or both (route LS), and its repository, with exact claims about what was checked - the kernel check, the statement comparison, the audits and the prose review named separately, one disclosure wording per route, defined status words and markers, a correspondence table with relation, support and chain status per row, provenance from the record, private byproducts kept out, a credit log. Use before every public push and whenever a public page says what was proved, checked or written by whom.
---

# Honest publication

A manuscript written by agents rests on different things on different routes. **Route L:** a formal proof that the Lean
kernel checked; a comparison, made by agents, of each numbered statement with the declarations it rests on; and prose
that nothing checked mechanically. **Route S:** no formal check at all; audits by agents and the author's reading.
**Route LS:** the first for the formalized part and the second for the rest. A reader can weigh the text only if these
are kept apart. **Name each kind of checking separately, in one wording used everywhere, and claim nothing stronger
than the check that was run.** The text stays marked as under construction until the whole of it is checked; that
decision, like the author line, belongs to the author. This is phase 8 of [enslopify](../enslopify/SKILL.md).

## When to use, and when not

Use this skill before every public push; when writing the abstract's last sentences, the provenance paragraphs, a
README, an FAQ, a status table, a changelog entry or citation metadata; and when publishing a correspondence table or
crediting a source. Use instead: `lean-public-release` (collection *LeanAutoformalizationSkills*) to release a Lean
repository itself; `visual-paper` for a companion website; `math-paper-campaign` for the final audit and completion
test; `latex-math-writing` for the prose.

## Procedure

1. **Separate public and private.** ★ The author decides what is public. Reader-facing material goes to the public
   repository; working files (brief, plans, prompts, reviews, ledgers, morning list) stay in a private one. **Research
   byproducts and private sources stay in an ignored folder outside every pushed repository**, and their topics go
   into the hygiene pattern list ([L59](../enslopify/references/lessons-learned.md#l59)). Every public commit passes the
   trace gate of `exposition-standards` and the [pre-publication checklist](assets/prepublication-checklist.md).
   *Deliverable:* the repositories and the checklist in the push routine.
2. **Structure the public repository by levels of detail**: the main theorem; the proof in one reading; the
   architecture; the units; the full manuscript; then reference material (provenance, glossary, the list of
   departures on routes S and LS, method, FAQ, changelog, data). *Deliverable:* the README
   ([template](assets/public-readme.template.md); [public repository](references/public-repository.md)).
3. **Write the statement page**: the statement verbatim (routes L, LS: the Lean statement; route S: the frozen one), a
   commentary in words, the full statement in ordinary mathematics, explicit nonclaims. *Deliverable:* `statement.md`
   ([template](assets/statement-page.template.md)).
4. **Disclose authorship and the checking in one wording.** ★ The author chooses the author line; agents never choose
   one, nor a persona ([L31](../enslopify/references/lessons-learned.md#l31)). Name each kind of checking separately
   ([L30](../enslopify/references/lessons-learned.md#l30)), as the route requires:
   - **Route L:** the kernel check with its axioms and log; the agents' comparison with the correspondence table; the
     prose, written and reviewed by AI agents, not machine-checked, not refereed.
   - **Route S:** nothing is formally verified, said plainly; what was audited, by whom (by role) and how; the
     results whose proofs are still open; a public list of the departures from the source manuscript; the original
     manuscript and its authors named as inputs. The author line and the credit for the original are the author's
     decision.
   - **Route LS:** the formalized part as route L, the rest as route S, with the boundary stated: the `support` of
     each claim, `lean`, `audited` or `both`.

   Use the under-construction wording until the author declares the text finished. The same sentence appears on the
   title page, the README and the citation metadata ([L31](../enslopify/references/lessons-learned.md#l31)).
   *Deliverable:* the [wordings](assets/disclosure-wordings.md) filled in and placed
   ([claims and status](references/claims-and-status.md)).
5. **Write the provenance paragraphs from the record**: the repository history and the session records, with the
   phrases the record supports and those it does not; model identifiers stay in the process record, not in the paper
   ([provenance and credit](references/provenance-and-credit.md)). *Deliverable:* the two-paragraph provenance region.
6. **Publish statuses with defined meanings, and the markers.** Every status word is defined by the review it records
   and what it does not mean ([L32](../enslopify/references/lessons-learned.md#l32)). Under-construction markers are
   removed only when the whole text is checked, by the author's decision. *Deliverable:* a dated
   [status table](assets/status-table.template.md).
7. **Publish the correspondence table and check it** (routes L, LS). Every numbered statement and display, its
   declarations, a **relation** (`DIRECT`, `WEAKENING`, `COMPOSITION`, `CITED`, `SHARPER` or `NONE`), on route LS a
   **support** (`lean`, `audited`, `both`), a **chain status** of the listed declarations (`on-chain`, `paper-only`,
   `dead`; never the same word as support), file and line at a pinned commit; defined once in
   [the relations table](references/correspondence-and-statement.md#relations). **The header says that association
   is not equivalence** ([L32](../enslopify/references/lessons-learned.md#l32)). A published table's declarations
   are in the closure of the main theorem or, as `paper-only`, proved without `sorry`
   ([L5](../enslopify/references/lessons-learned.md#l5)). Run `check_correspondence.py` with the flags of the
   [checklist](assets/prepublication-checklist.md) before every push; re-pin when either side changes (a paper
   formalized after it was written: [errata-patch](../errata-patch/SKILL.md)); keep the paper-facing declarations
   protected as roots in the formal development. *Deliverable:* the table and the check's summary line
   ([correspondence and statement](references/correspondence-and-statement.md)).
8. **Sort third parties' claims** (routes L, LS): each is on the chain, off the chain (proved, used by nothing) or
   their own deduction; attribute only the first to the construction.
9. **Search priority separately**, check every attribution against its source, and never record a literature review
   as complete ([L58](../enslopify/references/lessons-learned.md#l58)).
10. **Keep a credit log**: idea, source, where used, wording, approved by the author. A collaboration is never
    presented as a review.
11. **Answer readers with evidence.** An FAQ ending with the evidence table *check | what it establishes | what it
    does not* ([template](assets/faq-evidence-table.template.md)), and a method page.
12. **Keep publishing honestly.** A dated changelog ([entry template](assets/changelog-entry.template.md)); a way to
    report an error; citation metadata; the source's licence respected.

## Never claim

The table in [claims and status](references/claims-and-status.md#7-never-claim) gives each claim, why not, and what to
say instead: the prose is correct in a referee's sense; on route S, that anything is verified or independent of the
source; an agreement statistic as accuracy; a set comparison as an edge check; a loaded build as a rebuild; anything
stronger than the authority proves; priority or a complete literature review; that a status label, a passed check or a
review certifies correctness; that a rewrite's check found no error
([L65](../enslopify/references/lessons-learned.md#l65)).

## Scripts and assets

- `scripts/check_correspondence.py TABLE.tsv --db GRAPH.sqlite --tex DIR --commit SHA [--lean-repo DIR]
  [--chain-allowed on-chain,paper-only] [--displays] [--require-support] [--tally]`: checks the rows against a
  SQLite graph built at the same pin (names configurable), the TeX labels, the pin and the cited lines. It cannot
  check that a relation is the right one, nor that a declaration supports a statement.
- `assets/`: disclosure wordings (routes L, S, LS), status table, FAQ evidence table, statement page, public README,
  changelog entry, correspondence table header, credit log, and the pre-publication checklist.

## What this establishes and what it does not

- `check_correspondence.py` establishes, for the table as written: each listed Lean name occurs in the graph with
  `used = 1` (or, for `paper-only` rows, the `decl_status` of the graph, without `sorry`); each relation is a defined
  word and lists the declarations it requires; support (lean names a declaration, audited none, SHARPER is both) and
  chain agree with the names and the graph; the pin is recorded and equals the expected one; with `--tex`, table
  labels and statement and display labels match both ways; with `--lean-repo`, each cited file and line exists at
  the pin. It does not establish that the declarations
  prove the statement, that the relation is the right one, or that a row lists every declaration the statement needs:
  those are an agent's judgment. It inherits the graph's limits and does not check that the graph was built at the
  table's pin.
- The kernel check, as reported by the formal source, establishes that the formal proof terms check against the formal
  statement with the listed axioms, trusting the kernel and the libraries. It does not establish that the formal
  statement expresses the intended mathematics, nor anything about English text.
- The agents' comparison and the route S audits are recorded judgments by AI models, not machine checks. Scripts verify
  only the record: a row per numbered statement and a report of sufficient length with a verdict line. A label
  mentioned in a report is not a statement compared: a claim that every statement was compared needs a review record
  per item. The prose has been reviewed by AI models only; that is not a referee's report.
- The provenance list of supported phrases is as good as the record it was read from. A status label records which
  review ran, never that the text is right. The checklist records that its items were checked at that push. The
  disclosure wordings describe checks; they add none.

## Related skills

This collection: [enslopify](../enslopify/SKILL.md), [lean-to-manuscript](../lean-to-manuscript/SKILL.md) (route L),
`lean-dependency-graph` (the closure, the compiled-build release), `coarse-graining` (levels 2–4), `statement-spine`,
`exposition-standards` (the trace gate), `referee-adjudication` (changelog lines after a round). Elsewhere:
`math-paper-campaign`, `visual-paper`, `lean-public-release`, `lean-statement-audit`, `manuscript-audit`.
