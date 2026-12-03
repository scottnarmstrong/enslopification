---
name: readable-rewrite
description: Rewrite a correct but unreadable mathematical paper (agent-written, Lean-shaped, audit-hardened) into prose a mathematician wants to read, section by section — the author's standing licenses (suitable constants, restructure lemmas, leave routine checks), a taste rulebook built from the author's own words and texts he approved, one strong writer per section who understands, plans and writes fresh (never edits the old sentences), interfaces kept by label, a pilot the author critiques before the roll-out, then integration and a check that the mathematics is unchanged. Use when the author says the proofs are right but nobody will read them, when a paper must be rewritten for human readers without changing its mathematics, or when briefing writers for such a rewrite.
---

# Readable rewrite

A proof written by agents under correctness audits and page budgets comes out correct and unreadable: no ideas stated,
exact constants everywhere, notation introduced in bulk, walls of inline mathematics, sentences about the document's
own logic. **The defect is in the process, not in the writers**: every pressure in it (refute-first audits, page
allowances, frozen wording) pushes toward dense, defensive text, and nothing in it stands for a human reader. This
skill removes those pressures and puts a reader back. Its first use was on the paper of campaign C after its
formalization: 115 pages, written with this collection's own workflow, page allowances and audits, and judged by its
author "mathematically sound" but such that "NO human will want to read this". The two pilot sections rewritten this
way doubled in length and drew "amazingly well done", with "perfect level of detail"; his whole critique was four
local comments.

## When to use

- The mathematics is settled (a Lean formalization, or a manuscript that has passed independent audits) and the prose
  is the problem.
- The author can answer a few questions and read one or two pilot sections closely.

Not for: finding or fixing mathematical errors (`manuscript-audit` comes before this); building a paper from a Lean development with no manuscript
([lean-to-manuscript](../lean-to-manuscript/SKILL.md)); sentence-level polish of text that is already well organized
(`latex-math-writing`).

## The principles

1. **A certificate, not the prose, carries correctness.** Ask the author to make the formalization (or the audited
   source) the certificate, and the paper an instrument of understanding, at the standard of detail of a named paper
   he admires: an expert can fill in every step left out. Without this decision every writer keeps every detail.
2. **Licenses from the author, in writing.** Writers keep everything they are not explicitly allowed to drop. Get
   these four standing decisions before any writing ([taste-template](references/taste-template.md)):
   - D0, the certificate and the standard of detail;
   - D1, exact constants may become "suitable constants" where their values do not matter;
   - D2, lemmas may be merged, split or restructured;
   - D3, routine verifications may be left to the reader.
3. **Understand, plan, then write fresh.** The writer first writes a one-page account of what the section proves and
   why, its ideas, and which steps are the heart and which are routine; then a plan, statement by statement; then the
   section **from the plan**. The old text is a correctness reference only. **Never edit it sentence by sentence:
   that keeps its shape, and its shape is the problem.** This is the single most important instruction in the brief.
4. **One strong writer owns one whole section**, end to end, with an hour or more, the full paper for context, the
   compiled PDF to look at, and no page budget. Use the strongest available model at its highest effort. Do not split
   a section among writers, and do not let a reviewer edit it line by line while it is written.
5. **Taste comes from the author's words and from texts he approved**, never from a generic style guide alone. The
   rulebook cites his words for each rule, names good and bad calibration passages, and wins every conflict with
   other style files.
6. **Interfaces by label.** A section may be restructured freely inside, but the statements it proves for other
   parts are proved exactly as printed, and every label another section cites survives with what its consumers use.
   Writers never edit other files; they report the changes needed there, with the old text quoted and the new given.
7. **Pilot before roll-out.** Rewrite one or two representative sections, let the author critique them, turn his
   words into rules, and only then rewrite the rest in parallel.
8. **Expect the text to get longer.** Displays and idea paragraphs cost space. The pilots doubled in length and the
   author found the length fine. Forbid padding, not length; turn off page allowances for the rewrite.

## Procedure

1. **Settle the decisions with the author.** Ask for D0-D3 in one message, with an example of each from the paper.
   Ask which passages he considers good (in this paper and in the literature) and which bad. Record his answers
   verbatim.
2. **Write the rulebook** `TASTE.md` from [taste-template](references/taste-template.md): the decisions, rules seeded
   from his earlier feedback (source S = his words, L = lessons distilled from his feedback, H = your hypothesis), and
   the calibration texts. Read the paper's worst passages and name what is wrong with them as H rules.
3. **Pilot.** Choose one or two sections that show the worst habits and matter most (a central proof, a construction).
   Brief one writer per section with [writer-brief](references/writer-brief.md) and launch them headless
   ([operations](references/operations.md)). Build a line-numbered PDF of the result for the author.
4. **The author critiques the pilot.** Point him to the pages to read first and to the writers' questions (each
   writer reports up to five places where it was unsure what he wants). Save his critique verbatim. Turn each point
   into a rule or an amendment, quoting him; record his answers to the writers' questions as rules; add the approved
   pilot to the good calibration texts. Apply his comments to the pilot sections.
5. **Roll out.** One writer per remaining section, all in parallel, each working on a full copy of the paper in which
   the pilot sections are already final, briefed with the updated rulebook and the pilots as the model. Give each
   writer the changes the pilot reports require in its section. Merge very short sections with a neighbor; leave
   appendices of parameters and tables to the integration step. Sections the author has approved do not change.
6. **Integrate** ([integration](references/integration.md)): assemble the new sections, then one editor applies every
   "change needed in other files" from the reports, checks the author's global rules across the paper, rewrites the
   parameter appendix, and compiles until there are no errors and no undefined references.
7. **Check the mathematics** ([integration](references/integration.md)): independent readers, of another model
   family if possible, compare each new section with the old one at the standard of D0. They look for claims that
   changed, steps that an expert could not fill in, and broken interfaces, and not for omitted bookkeeping. Fix
   through the editor; re-check the fixes.
8. **Deliver** the compiled PDF (line-numbered, if the author will comment by line) with a short reading guide and the
   writers' open questions.

The optional critic loop ([critic](references/critic.md)) predicts the author's comments blind and is scored against
them. It is useful once the author's taste is recorded in many rules; in campaign C the gain came from the
writer brief, and the critic overestimated how harsh he would be.

## Files a campaign keeps

| File | Role |
|---|---|
| `TASTE.md` | the rulebook: decisions D0-D3, rules with sources, calibration texts, changelog |
| `BRIEF.md` | the writer brief, with placeholders filled per section |
| `sessions/NN/AUTHOR.md` | each critique of the author, verbatim |
| `<section>/notes/UNDERSTANDING.md`, `PLAN.md`, `REPORT.md` | the writer's understanding, plan and report |
| `INTEGRATION.md` | the editor's list of cross-section changes, applied or refused |
| `CHECK-<section>.md` | the reports of the mathematical check |

## What this establishes and what it does not

It establishes that the new text reads well to the author on the pages he read, and that independent readers found
no change in the mathematics at the stated standard of detail. It does not re-verify the mathematics: the certificate
of D0 does that, and any claim the rewrite adds that the certificate does not cover must be flagged by the check.

## Related skills

- `latex-math-writing`: prose, notation and display rules, subordinate to the author's rulebook.
- [exposition-standards](../exposition-standards/SKILL.md): its page allowances and word caps are suspended during a
  readable rewrite; its vocabulary checks still apply.
- [cross-section-consistency](../cross-section-consistency/SKILL.md): the integration step.
- [referee-adjudication](../referee-adjudication/SKILL.md): reads of the finished paper.
