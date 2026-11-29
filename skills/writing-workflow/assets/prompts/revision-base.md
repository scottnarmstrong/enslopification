{{common}}

# Task: revise Section {{number}}, "{{title}}" (round {{stage}}; a proposal, the editor integrates it)

Your proposal directory {{stage_dir}} contains the current text of the section, {{file}}. Below this base text come
two more parts: the addendum, the same for every writer (the author's decisions, the ranking of the reviews, the
growth caps), and your numbered items. Apply the numbered items, in order, and change nothing else. Every item names
its source: a review and finding id, a decision of the author, an audit, or a drift entry.

- Where an item and the addendum conflict, the addendum wins; say so in NOTES.md.
- Frozen statements stay exactly as they are: the assembler places them, so never retype one. An item that needs a
  frozen statement changed is not yours to apply: quote it in NOTES.md for the editor (drift protocol).
- Growth caps are measured at integration, with the page measure of the addendum. An item that cannot be met within
  its cap is declined, with the pages it would need.

Write `response-{{stage}}.tsv` with the header `item	decision	edit	check` and one row per item: applied, or declined with
a mathematical reason; the exact edit (old text, new text, located by quotation); how you checked it. Never delete or
rewrite an item.

Update standalone.pdf, NOTES.md (including the least certain sentence of the new text) and REQUESTS.md.
