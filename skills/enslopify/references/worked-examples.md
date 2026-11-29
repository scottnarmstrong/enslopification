# Worked examples: three campaigns

Three campaigns, one per route. Use their numbers to plan, not as targets.
The speed is a property of the tools, not evidence of quality: each speed-up produced a failure that only a later
check found.

## Campaign A: route L (a formal development, no paper)

**Input.** A formal construction released without an informal proof: about one million lines of Lean in 9,477 files,
seventeen headline results, a verification log (axiom check, kernel replay of 100,168 declarations), and a usage
record of the declarations those results reach. The code named its objects by nicknames, and its folders recorded the
history of its development.

**Timeline (from the release).**

| when | what |
|---|---|
| T − 1 day | Mapping tools validated on an earlier development with known ground truth; a landing runbook ([L60](lessons-learned.md#l60)). |
| T + 54 min | Graph, 40 chapters, 989 key statements, a glossary of nicknames, a morning list of 7 decisions taken. |
| T + 3 h | Statement page published, before any outline. |
| T + 4–7 h | 32 unit outlines by a writer, a checker and an editor of three models; two independent spine drafts and a reconciliation. |
| T + 9–11 h | First opening-part drafts rejected for their shape ([L9](lessons-learned.md#l9)); statements restated in natural form with a clause map. |
| T + 12–15 h | Part I through owner, fresh-reader, prose-truth and delivery reviews; two pilot sections to the author. |
| T + 17 h | The other eight proof sections in parallel; main theorem restated from about forty labels to five clauses ([L10](lessons-learned.md#l10)); first complete draft, 226 pages. |
| T + 18–20 h | Three rounds of cross-section repairs; three referees, adjudicated and confirmed; a typographic pass. |
| T + 32 h | Second draft, 265 pages, after human and agent exposition reviews: Part I rebuilt around the main theorem (now on page 14); correspondence table of 3,232 rows. |

**Map.** The closure of the seventeen roots had 74,093 declarations, against 74,115 in the authors' record, with 50
differences explained ([L4](lessons-learned.md#l4)); a text-based graph had missed 1.36 million implicit references
([L3](lessons-learned.md#l3)). Coarse-graining gave 8 parts and 32 units cut along the mathematics.

**What the reviews caught.**
- A main theorem weaker than the Lean ([L11](lessons-learned.md#l11)).
- A pilot assuming two unproved inputs, and another missing a hypothesis ([L19](lessons-learned.md#l19)).
- The editor's integration errors ([L18](lessons-learned.md#l18)).
- Fluent false sentences ([L20](lessons-learned.md#l20)).
- Citations asking more of the cited statement than it said ([L21](lessons-learned.md#l21)).
- Real gaps, filled from the Lean ([L25](lessons-learned.md#l25)).

Compiling caught none of them.

**Length.** Planned at about 120 pages of proofs; the drafts had about 190 and 220
([L23](lessons-learned.md#l23)).

## Campaign B: route LS (a paper and its formalization)

**Input.** A 166-page paper for specialists, with 78 numbered statements, and a formalization of about 429,000 lines.
The Lean was the authority, and the paper was a suspect draft.

**Phases and times.**
1. Build, closures and matching: about 10.5 hours. Two closures were computed, 31,513 declarations from the final
   theorems and 33,795 from the paper-facing layer. 9 paper statements were proved but off the chain
   ([L5](lessons-learned.md#l5)).
2. The skeleton from the paper's citations was rejected, and rebuilt from the Lean: 373 nodes, 1,246 edges, height 18
   ([L46](lessons-learned.md#l46)).
3. Proof notes written from the Lean proofs: about 5 hours. All eight notes overran their cap
   ([L7](lessons-learned.md#l7)).
4. First draft: about 1 hour, sections in parallel. It had 86 pages with Lean markers, and the author rejected it.
   The second draft had complete arguments and no trace of the code, and ran to 163 pages
   ([L45](lessons-learned.md#l45)).
5. Four referee and fixer rounds: about 5 hours. Gaps and errors on one half went 24/32 → 7/25 → 3/5 → 1/6, and the
   author stopped the loop ([L49](lessons-learned.md#l49)).
6. Handoff at about 25 hours, at 176 pages.
7. Polishing by another family over several days. It made seven groups of principal repairs, scripted checks of 132
   identities, and cut 10.3%, to 162 pages.

**What it adds.**
- Matching by content, with a closed list of relations.
- Live twins before "absent".
- A symbol table frozen before parallel writing ([L48](lessons-learned.md#l48)).
- One ordered table of smallness conditions ([L53](lessons-learned.md#l53)).
- Correspondence rows classified as exact, specialization, ingredient or sharper
  ([L32](lessons-learned.md#l32)).

A route-S variant rewrote two shorter preprints. A first round by another family audited every proof and still
found 12 false explanatory sentences ([L20](lessons-learned.md#l20)).

## Campaign C: route S (a messy manuscript, no usable Lean)

**Input.** A 213-page agent-assisted manuscript (19 sections, about 15,600 lines) proving one theorem by an induction
plus an endgame. A formalization had stalled at about three quarters of the reviewed dependency graph, so a source-level
graph existed. There was also the author's two-page toy picture, a catalog of about twenty dead ends, and errata.

**Timeline (from the start of mapping).**

| when | what |
|---|---|
| 0–1 h | Eight readers, disjoint packets of 875–2,844 lines, one capped dossier each ([proof-skeleton](../../proof-skeleton/SKILL.md)). |
| 1–2 h | Map: four genuine complications, seven causes of length; the state, six hypothesis clauses, nine modules by toy term; eight decisions, seven approved ([L39](lessons-learned.md#l39)). |
| 2–3 h | Three research questions (one valid with changes, two invalid); an 8-page pilot; two broad reviews (2–4 pages). |
| 3–6 h | Three search rounds with paired audits: 23.5, 9.5, 4.8 pages; estimate about 150 → 110 ([L40](lessons-learned.md#l40)). |
| 6–8 h | Notation authority from an exemplar paper; six statement groups; two audit rounds, eleven handoff contracts, a closure audit; 65 → 53 statements ([L41](lessons-learned.md#l41)). |
| 8–13 h | Thirteen proof packets plus Part I, writer → audit → revision (at most three rounds); assembler with frozen resync; whole-paper audits by scope; first complete draft, 103 pages. |
| 13–16 h | Author-persona read of Part I (NOT READY, five changes) and a referee read (minor revision); second draft 106 pages; a third family's full read; third draft 108 pages, definitive. |
| +3 h, next day | Extension: a second main theorem, frozen after an audit; 113 pages ([extensions](extensions.md)). |

**What made it modular.**
- The toy picture framed every dossier ([L37](lessons-learned.md#l37)).
- Measuring located the tangle: 68 numbered statements on 1,069 nodes, one section citing 14 others, and a cycle,
  exactly where the formalization had stalled ([L38](lessons-learned.md#l38)).
- The induction hypothesis became the interface, and the step became six operations under one framework lemma.
- Every estimate was split into a deterministic theorem and a probability bound.
- Templates were stated once.
- History was replaced by one dated family.

**What the reviews caught.**
- Handoffs left open by parallel revisions ([L41](lessons-learned.md#l41)).
- A quantifier missed by a statement audit and found by the consumer ([L42](lessons-learned.md#l42)).
- A correctness review turning sketches into compressed proofs ([L61](lessons-learned.md#l61)).
- 5–7 frozen statements drifting at each integration until the assembler resynced them
  ([L51](lessons-learned.md#l51)).
- An empty audit prompt ([L47](lessons-learned.md#l47)).

**Length.** The estimate from measured density minus audited savings (110 pages, range 108–112) came within 6% of
the first draft (103 pages). Part I was 18 pages against a budget of 25.
