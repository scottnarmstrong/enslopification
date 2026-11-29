# The style rules, with their numbers and reasons

Each rule answers a failure of campaign A (a formal construction turned into a manuscript), campaign B (a long paper
with a large formalization) or campaign C (a messy manuscript rewritten into a modular paper). General prose,
statements, proofs and typesetting follow `latex-math-writing` (its `writing-rules.md`, the "Craft statements"
section of `artisan-writing.md`, and `house-style.md`); the rules here are what a formal or messy source adds. All
three campaigns had their rules written down before they started and broke them anyway; what worked was a program
that measures, run after every round ([L1](../../enslopify/references/lessons-learned.md#l1)).

## Structure

- **Two parts by default** ([L50](../../enslopify/references/lessons-learned.md#l50)). Part I: the setting, the main
  theorems in full, a heuristic account of why the proof works (organized by the toy picture of
  [proof-skeleton](../../proof-skeleton/SKILL.md)), every principal statement with the idea of its proof, and the
  deduction. Part II: the proofs, module by module, at referee level and not pedantic. Readers and the author judged
  the argument from Part I alone; a referee then checks Part II. **Part I states and explains; it never lists.**
- **The main theorem comes early.** In campaign A it first appeared on page 32; the rebuilt Part I stated it on page
  14 ([L14](../../enslopify/references/lessons-learned.md#l14)). Track its page as a number after every round
  (`page_report.py --from-labels`, below).
- **Exemplar and notation authority before any writing**
  ([L48](../../enslopify/references/lessons-learned.md#l48),
  [L24](../../enslopify/references/lessons-learned.md#l24)); see [detail and exemplar](detail-and-exemplar.md).

## Statements

- **One idea per statement**, in its natural form, not the shape of its proof or of its source
  ([L9](../../enslopify/references/lessons-learned.md#l9)).
- **Words: target 100, cap 150** for theorems, propositions, lemmas and corollaries. The first Lean-shaped
  propositions ran to nearly a page. Over the cap means not done: split the statement, or set its objects up before it.
- **Setup outside, quantifiers first, conclusion displayed.** Objects and standing hypotheses in the prose before the
  statement; every constant declared with its dependence; no trailing conditions and no commentary inside.
- **No packaging statements** ("there is a family such that the following assertions hold").
- **Hypotheses stay** ([L13](../../enslopify/references/lessons-learned.md#l13)). A statement carries every hypothesis
  its users rely on. The cap is met by splitting or by defining objects earlier.
- **A principal statement** gets one or two sentences on its role before it and a precise pointer to its proof after
  it.

## References per statement, and main theorems

- **At most 4 cross-references or statement tags per statement, 6 per definition**; a range such as "Lemmas 3.2–3.5"
  counts once ([L10](../../enslopify/references/lessons-learned.md#l10)). A statement must state, not list.
- **Main theorems: at most 250 counted tokens, formulas included, and at most 8 references.** A main theorem whose
  conclusion listed about forty labels went through the faithfulness reviews while the shape checker skipped its
  environment. Its rewrite states five clauses with formulas; the map to the supporting results follows the theorem.
  Put every main-theorem environment in the checker's list.

## Definitions

- **Words: target 120, cap 200.** In the first drafts one section was 92% definitions, one of them 776 words long
  ([L14](../../enslopify/references/lessons-learned.md#l14)).
- **Only what the reader needs at that point.** The opening part defines the public objects needed to state the main
  theorem; machinery is defined where it is used.
- **Concrete, by formula, with one sentence of purpose**, followed by one to three interpreting sentences. Never a
  translation of a code structure, never a list of types, never a description in place of the formula. Give each item
  of a property list its own label.
- **Close every chain** (the full rule is in the [detail standard](detail-and-exemplar.md#definition-chains)): a sum has
  its index set and summands, an equation its data and normalization, a recursion its initialization and update. A
  symbol is introduced only if a displayed definition, statement or identity uses it.

## Proofs and sketches

- **Dependency sentences, not reference lists.** Drafts written from a formal source open proofs with "Use Definitions
  … and Lemmas …". Replace such openings by sentences that say what each input does:

  > By Lemma~\ref{lem:energy}, which bounds the energy of the background by its boundary values, the integrand
  > in~\eqref{eq:split} is at most $C\epsilon^2$.

  An optional "Inputs:" line may close the proof; delete closing tails that repeat the references.
- **One interpreting sentence after a dense estimate**: what is small, why, and which loss it pays for ("the factor
  $L^{-1}$ per relative coordinate beats the $L^{2}$ choices of anchor; this is the contraction").
- **A long proof opens with the global devices** it needs (what must be shown, what blocks the obvious argument, which
  estimate removes the block), then "Idea of the proof. Step 1 … Step k", one display per step. The ten devices are
  in [`global-devices-checklist.md`](../assets/global-devices-checklist.md)
  ([L57](../../enslopify/references/lessons-learned.md#l57)).
- **About one numbered lemma per page** (a default). A proof longer than three pages is split at a genuine intermediate
  statement, or its allowance is renegotiated with the editor before drafting.
- **Standard results cited exactly**: name, hypotheses, numbering, checked against the source before the citation is
  written, even where the authority proves the result from scratch.
- **Representative cases**: one case written out, the reason the others are identical; on routes L and LS the formal
  check is recorded in the correspondence table; never for a main estimate.

## Vocabulary: the trace gate

- **Routes L and LS: no Lean names, Lean syntax, declarations, "formalized", file paths or process words in the TeX,
  comments included** ([L28](../../enslopify/references/lessons-learned.md#l28),
  [L45](../../enslopify/references/lessons-learned.md#l45)). Comments travel with the source. In campaign B the first
  draft had 213 inline Lean markers and an appendix of 196 declarations; the author rejected every argument that
  deferred to code, and a gate had to report zero hits before each commit. Enforcing it nearly doubled the length
  (86 to 163 pages), so plan the allowances from the completeness standard.
- **The exception is structural, in two named places**: the introduction's subsection on sources (exactly two
  paragraphs of prose, no environments, no list) and the last sentences of the abstract (one paragraph), each between
  marker comments, one region per file. The gate rejects any other shape or place; it is never a list of allowed
  words. The regions hold the disclosure text of [honest-publication](../../honest-publication/SKILL.md); the
  correspondence table is published separately.
- **Route S:** the same gate with the source manuscript's nicknames and process words as the pattern list.
- **No banned words** (`latex-math-writing`'s list) and no habitual machine phrasing.
- **Terminology from the literature**, from the [terminology table](terminology.md); every term a human reader uses is
  kept. In prose, cite a result by number and name ("Theorem 4.2 (fixed-volume limit)"); statement tags stay in
  titles.

## Numbering

- **Never redefine counters or `\the…` macros; numbering is global; refer to every numbered item by `\ref`, never by
  a typed number** ([L17](../../enslopify/references/lessons-learned.md#l17)). Writers of parallel sections restyled
  their own counters; later-part numbers collided with addresses used in the opening part, and typed numbers went
  stale. The later part continues the opening part's section numbering.
- **Keep reader-facing tags in statement titles** (axiom labels, principal tags) and remove only internal codes
  ([L18](../../enslopify/references/lessons-learned.md#l18)). An integration stripped axiom labels from definition
  titles although the main theorem refers to them; its owner caught it.

## Figures

A figure expresses one mathematical idea in the paper's notation, as editable TikZ; the text refers to it; it counts
against its section's pages; it is reviewed for truth like a sentence: a phase is not drawn as a set of
configurations, and a quantity not proved monotone is not drawn as monotone. Design and review: `math-figures`.

## Length

Every section has a page allowance, measured on the compiled PDF
([L7](../../enslopify/references/lessons-learned.md#l7)). Over a cap means not done. For the hardest sections make
completeness binding and the figure a guide, and police padding instead
([L23](../../enslopify/references/lessons-learned.md#l23)): a plan made before the pilots can be far too small for
them. In an editorial pass every section has a page budget, additions are offset by cuts in the same section, figures
count, any single addition over one page needs a reason, and the whole manuscript has a ceiling agreed with the
author. Measure before and after every pass: an agent that reports a cutting pass done may have added pages
([L2](../../enslopify/references/lessons-learned.md#l2)).
