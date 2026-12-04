# enslopification

**Lean or slop → a beautiful paper.** Agent skills that take a long machine-made proof and produce the paper a
mathematician wants to read: a short first part that states the theorems and explains why they are true, and a second
part built from modules with exact interfaces, every claim checked by someone other than its writer. The input can be

- **a completed Lean development and no usable paper** (route L);
- **a long, messy manuscript and no Lean** (route S, for slop);
- **both**, each suspect (route LS).

The skills work with Claude Code and OpenAI Codex. They grew out of three campaigns: a Lean construction of about one
million lines released without an informal proof, turned into a
[readable manuscript](https://github.com/scottnarmstrong/yang-mills-informalization); a 166-page paper with a large
formalization, rewritten with the Lean as the authority; and a 213-page agent-written manuscript with no usable
formal proof, rebuilt into a modular paper of about 110 pages in sixteen hours.

## The name

*Formalization* takes mathematics written by people and turns it into Lean. *Enslopification* goes the other way. It
starts from what AI systems now produce at scale (a Lean development hundreds of thousands of lines long, or a
manuscript of two hundred pages grown through rounds of repair) and turns it into mathematics a person can read:
definitions, statements and proofs in natural language, organized around the ideas.

The writing is done by AI agents, and AI-written text has an unflattering name: *slop*. The name is a joke at our own
expense, and it is also the statement of the problem. An agent simply asked to explain a formal proof produces
exactly that: statements shaped like the code or the tangle, a main theorem that lists forty labels, fluent sentences
that nobody checked. Everything in these skills exists so that the result is not slop. The skeleton of the proof is
found and imposed, not copied; statements are frozen in natural form and measured by programs; every section is
reviewed by agents of a different model family from its writers; and the publication says precisely what was
verified, and by whom.

## Why it matters

AI systems now produce kernel-checked proofs of research-level theorems, and they are released faster than anyone can
read them. In 2026 alone, OpenAI has published these Lean developments:

| | Lean development | released with |
|---|---|---|
| June | [cdc-lean](https://github.com/openai/cdc-lean): the cycle double cover theorem for bridgeless multigraphs | no paper in the repository |
| August | [ten-proofs](https://github.com/openai/ten-proofs): ten results, from sphere-packing bounds and binary codes to a non-sofic group and multicolor Ramsey numbers | a paper and reasoning walkthroughs |
| September | [LongGapsBetweenPrimes](https://github.com/openai/LongGapsBetweenPrimes) and [PrimeGaps186](https://github.com/openai/PrimeGaps186) | a paper; a numerical certificate, with the second development conditional on three stated input axioms |
| September | [NavierStokesAndEuler](https://github.com/openai/NavierStokesAndEuler): finite-time blowup for the Navier–Stokes and Euler equations | two papers |
| October | [math](https://github.com/openai/math): 721 manuscripts in 373 families | a Lean library for some of them |
| October | [the construction of four-dimensional quantum Yang–Mills theory](https://github.com/yang-mills-group/OpenAI-YM-20261028), about one million lines | no informal proof at all |

A kernel check settles one question, and settles it completely: the formal proof proves the formal statement. It does
not say why the theorem is true, which ideas carry the proof, whether the formal definitions mean what mathematicians
mean by the same words, or how the method might be used on the next problem. Mathematics advances through
understanding, and a proof that nobody can read cannot be taught, judged for its ideas, generalized or built upon.

The same holds for the long manuscripts that agents now write and repair. A proof can be correct in outline and still
be unreadable: in one 213-page example, 68 numbered statements carried more than a thousand steps of the dependency
graph, so most of the argument lived in unnumbered prose, and one section cited fourteen others.

Reading the Lean directly does not scale. The Yang–Mills development has about a million lines. Its declarations carry
the code's own nicknames (`Repeat.Meadow.flights`, `Repeat.Trio.frost`, `Almanac.cards`) instead of the terms of the
literature; it contains alternative routes that the main theorem never uses; and its statements have the shape the
proof assistant needs, not the shape a mathematician would choose. When a paper accompanies the code, the two can
drift apart, and then the Lean, not the paper, is the record of what was proved.

Someone has to turn these artifacts back into mathematics. These skills are a method for doing it with agents, at the
scale of a million lines or two hundred pages, without giving up whatever guarantee made the artifact worth reading.

## Examples

### Yang–Mills: the worked example

OpenAI's Lean construction of four-dimensional quantum Yang–Mills theory appeared at the end of October 2026 with no
informal proof. The campaign described in these skills produced
[yang-mills-informalization](https://github.com/scottnarmstrong/yang-mills-informalization), in collaboration with
Martin Hairer's [humanise-yang-mills](https://github.com/hairer/humanise-yang-mills) project:

- the compiled dependency graph of the development and the closure of the main theorem, about 410,000 lines of the
  development's own code;
- a public map of the proof at five levels of detail, from a one-page statement of the theorem to outlines of every
  unit with links into the Lean;
- a manuscript ([second draft](https://github.com/scottnarmstrong/yang-mills-informalization/blob/main/manuscript/main.pdf),
  265 pages): Part I states the main theorem on page 14 and explains the architecture of its proof, Part II gives the
  proofs;
- a [correspondence table](https://github.com/scottnarmstrong/yang-mills-informalization/blob/main/manuscript/correspondence.tsv)
  of 3,232 pairs, each numbered statement against the Lean declarations it rests on;
- a [process page](https://github.com/scottnarmstrong/yang-mills-informalization/blob/main/manuscript/PROCESS.md)
  recording every stage.

The skills cite this and the other campaigns anonymously, with numbers: what was measured, what failed, and what
fixed it.

### Navier–Stokes

OpenAI's [NavierStokesAndEuler](https://github.com/openai/NavierStokesAndEuler) release accompanies a 166-page paper
on finite-time blowup for the Navier–Stokes equations. An earlier campaign, run before these skills existed, rewrote
that paper for specialists in partial differential equations with the Lean as the authority: it extracted the closure
of the two final theorems (about 31,500 declarations), matched each of the paper's 78 numbered statements to Lean
declarations, audited the load-bearing statements against the code, and wrote the new text from proof notes taken on
the Lean. Two of its lessons became rules here: build the outline from the dependency structure of the Lean, not from
the paper's citation graph; and keep the correspondence with the Lean in a separate table, out of the text of the paper.

### A messy manuscript, no Lean

A third campaign started from a 213-page manuscript written with agents through many repair rounds, probably correct
and extremely convoluted, with no usable formal proof. Eight readers each read one packet once, against the author's
two-page toy picture of the proof. The map showed four genuine complications and seven causes of length; the
induction hypothesis became the interface and each module supplied one term of the toy picture. Five rounds of
simplification search, each checked by two independent auditors, took the estimate from about 150 pages to about 110.
Statements were frozen in six groups with audited handoffs, and a 103-page modular first draft followed thirteen
hours after the start. The repository is private; the skills use its numbers and mechanisms only.

### Smaller inputs

Most inputs are much smaller. The entry skill
[sizes the work](skills/enslopify/references/phases.md#sizing-the-campaign) by the closure of the main theorem or the
length of the manuscript: a small input calls for a statement page, a short skeleton, one search round, one referee,
not five public levels and three referees. What is never dropped, whatever the size: natural statements frozen with
the author, reviewers from a different model family, measured length, and an exact account of what was checked.

## Principles

- **Find the skeleton, then force modularity.** A toy picture of the proof first; the induction hypothesis (or the
  list of hypotheses the main step preserves) as the interface; every module supplies one term of the toy picture or
  handles one named departure from it.
- **Know the authority.** With Lean, the paper claims nothing the Lean does not prove. Without it, nothing in the
  source is trusted until an independent refute-first audit has checked it, and every departure from the source is
  classified and ledgered.
- **Natural statements, measured.** Statements are written for a mathematician, not transcribed from the code, and
  their shape and length are checked by programs after every round.
- **Writers propose, one editor integrates, others review.** Reviewers read frozen snapshots, come from a different
  model family than the writers, and never edit.
- **Every finding gets a decision.** Nothing is applied unadjudicated; nothing is deleted from a response table.
- **Say exactly what was checked.** The kernel checks a formal proof; agents compared statements or audited
  arguments; the prose is not machine-checked, and it is not a referee's report until a human referee reads it.

## The skills

| Skill | Use it for |
|---|---|
| [`enslopify`](skills/enslopify/) | **start here**: choosing the route; the whole campaign — phases, roles, the author's decisions, budgets, extensions, operations, overnight mode; worked examples; the shared [lessons learned](skills/enslopify/references/lessons-learned.md) |
| [`proof-skeleton`](skills/proof-skeleton/) | finding the skeleton of a long proof and forcing a modular architecture on it: the toy picture, reading dossiers, the statement graph and its tangle, the state and induction hypothesis as interface, modules by toy term, departures, decisions for the author, the pilot |
| [`simplification-search`](skills/simplification-search/) | rounds of simplification search: explorers who propose and try to break, two independent refute-first audits, adoption only of what both confirm, the yield curve and when to stop |
| [`lean-to-manuscript`](skills/lean-to-manuscript/) | route L: what changes when a Lean development is the authority |
| [`lean-dependency-graph`](skills/lean-dependency-graph/) | routes L and LS: compiling the development and releasing the build; declarations and references from `.olean` files; the closure of the headline results, and a second closure from a paper-facing layer; comparison with the authors' usage record; a SQLite graph and how to query it |
| [`coarse-graining`](skills/coarse-graining/) | routes L and LS: parts and units owning every declaration, key statements, unit outlines and proof notes with measured budgets, exact Lean links, glossaries of the code's nicknames; on route LS, the skeleton built from the Lean with the paper's labels as annotations |
| [`statement-spine`](skills/statement-spine/) | fixing a small surface of statements in natural form before any prose, with the author: a clause map against the Lean (routes L, LS), or audited statement groups with handoff contracts and a closure audit (route S); the support of each statement; the drift protocol |
| [`exposition-standards`](skills/exposition-standards/) | the two-part paper; the exemplar and the notation authority, chosen first; the binding style rules with their numbers; the detail standard; terminology from the literature; the automatic checks (shape, vocabulary, no trace of the source, compilation, pages) |
| [`writing-workflow`](skills/writing-workflow/) | writers propose and one editor integrates, through an assembler that copies the frozen text; frozen review packets; owner, mathematical, fresh-reader, prose-truth and delivery reviews; response tables; pilot sections; launch checks; the roll-out driver and the agent command-line layer |
| [`cross-section-consistency`](skills/cross-section-consistency/) | sections or statement groups written in parallel: handoff contracts, routed inputs, one verdict per citation, repairs on both sides, a full final sweep |
| [`referee-adjudication`](skills/referee-adjudication/) | every complete draft: a referee read by another family, an author-persona read of Part I, adjudication of every suggestion against the text and the authority, a diff audit of every revision, stopping rules, typography passes, editorial plans |
| [`readable-rewrite`](skills/readable-rewrite/) | a correct paper that nobody wants to read (often the output of the other skills): the author's standing licenses, a rulebook from his own words, one strong writer per section who understands, plans and writes fresh, a pilot he critiques, then a parallel roll-out, integration and a check that the mathematics is unchanged |
| [`errata-patch`](skills/errata-patch/) | a paper formalized after it was written: the formalization decides the statements and the approved draft the proofs; every finding and deviation classified, printed proofs kept where correct, a minimal patch with a diff audit, the ledgers carried over, the pin moved |
| [`honest-publication`](skills/honest-publication/) | the public repository, disclosure of AI authorship for each route, precise language for what was checked (kernel, statement comparison, audits, prose), status tables and markers, correspondence tables with each statement's support, provenance, what not to claim |

Each skill is a folder whose `SKILL.md` both Claude Code and Codex read, with `references/` for detail, `scripts/`
for tools and `assets/` for templates; `agents/openai.yaml` is Codex-only interface metadata.

## How they fit together

```
enslopify (route, phases, decisions, budgets)
 ├─ 1 map:       L, LS: lean-dependency-graph ── coarse-graining      S, LS: proof-skeleton (dossiers, graph)
 ├─ 2 skeleton:  proof-skeleton (toy picture, interface, modules, departures, decisions)
 ├─ 3 pilot:     proof-skeleton (the pilot), then simplification-search
 ├─ 4 standards: exposition-standards
 ├─ 5 freeze:    statement-spine (clause map for L, LS; audited groups for S)
 ├─ 6 write:     writing-workflow ── cross-section-consistency
 ├─ 7 drafts:    referee-adjudication (referee, author-persona read, diff audits, typography)
 └─ 8 publish:   honest-publication

 any correct draft that reads badly: readable-rewrite (licenses, rulebook, measured rules, pilot, roll-out, check)
 a formalization's findings against an approved draft: errata-patch (classes, minimal patch, diff audit, re-pin)
```

Every skill cites the shared [lessons learned](skills/enslopify/references/lessons-learned.md) by ID: the concrete
failures of the three campaigns (a main theorem that listed about forty labels and passed every faithfulness review;
outlines that grew 4.4 times past their template; parallel statement groups that failed at their handoffs; a
correctness review that turned proof sketches into compressed proofs; …) and the fix adopted for each.

## Installation

Clone the repository and link each skill into your agent's skills directory:

```bash
git clone https://github.com/scottnarmstrong/enslopification.git
cd enslopification

# Claude Code
mkdir -p ~/.claude/skills
for s in skills/*; do ln -sfn "$(pwd)/$s" ~/.claude/skills/"$(basename "$s")"; done

# Codex
mkdir -p ~/.agents/skills
for s in skills/*; do ln -sfn "$(pwd)/$s" ~/.agents/skills/"$(basename "$s")"; done
```

Install the skills together: they link to each other's references, and the drivers in `writing-workflow` are used
by several of them. **Install [math-paper-skills](https://github.com/amelieloher/math-paper-skills) as well**: these
skills rely on its `latex-math-writing` (prose, typesetting and the banned-word list) and `math-paper-campaign` (the
general drift protocol and packets) instead of repeating them. The campaign has its own finish test; the final audit
of `math-paper-campaign` adds to it when installed.
[LeanAutoformalizationSkills](https://github.com/scottnarmstrong/LeanAutoformalizationSkills) is optional (statement
audits of single declarations). Then ask your agent, for example, "use enslopify to plan a paper from this Lean
development", "use enslopify to turn this 200-page manuscript into a modular paper", "use proof-skeleton to map this
proof", or "use writing-workflow to run the review cycle on Section 12".

**Requirements.** The scripts use Python 3.10+ (standard library only), bash, SQLite, and for some steps Lean 4
with Lake, `latexmk`, `pdfinfo`/`pdftoppm` and `pandoc`. The drivers call agent command-line tools (Codex CLI,
Claude Code) through profiles you configure; nothing is hard-wired to one vendor. `tests/run_all.sh` runs every
script's smoke test.

## Companion collections

- [math-paper-skills](https://github.com/amelieloher/math-paper-skills): `latex-math-writing` for the prose of every
  section, `math-paper-campaign` for packets, the drift protocol and the final audit (its reference
  `from-formalization.md` is the short version of this collection), `math-figures`, `visual-paper`.
- [LeanAutoformalizationSkills](https://github.com/scottnarmstrong/LeanAutoformalizationSkills): the opposite
  direction, from a paper to Lean (`lean-orchestrator`, `lean-statement-audit`, `build-proof-dependency-graph`,
  `lean-public-release`).

## Licence

© 2026 Scott Armstrong. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see
[LICENSE](LICENSE). The Lean developments and papers cited as examples belong to their authors and are under their own
licences.
