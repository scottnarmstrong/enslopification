# The correspondence table and the statement page

Both pages tie English text to the formal source at one pinned commit, on routes L and LS. The table covers every
numbered item of the manuscript; the statement page covers the main theorem in full. `math-paper-campaign` (reference
`from-formalization.md`) states the core rules briefly; this file gives the format, the check and the numbers. On route
S there is no formal source: the public counterpart is the list of departures from the source manuscript
([claims and status](claims-and-status.md#route-s-and-route-ls)).

## 1. The correspondence table

**Rows.** One row per numbered statement, definition and labelled display of the manuscript, and more than one where a
statement has parts. Columns, tab-separated, with metadata lines above the header
([template](../assets/correspondence.template.tsv)):

| column | content |
|---|---|
| `label` | the `\label` of the item in the TeX |
| `kind` | definition, lemma, identity, deduction step, ... |
| `Lean declarations used=1` | the declarations, separated by `;`; external ones tagged, e.g. `Foo.bar (Mathlib)` |
| `relation` | one word from the list below; notes go in another column |
| `support` | route LS: `lean`, `audited` or `both` (below); routes L, S: omit |
| `chain` | `on-chain`, `paper-only` or `dead` (below); only on rows that name a declaration |
| `file:line` | where each declaration is, at the pinned commit; `file:start-end` for ranges |
| `notes` | free text: the bibliography key of a standard result, how a statement is split over rows |

**The header says that association is not equivalence** ([L32](../../enslopify/references/lessons-learned.md#l32)). In
campaign B a correspondence of 525 rows was read as a list of equivalences. A reading of the actual statements and
proofs classified the 522 rows that name declarations as 104 exact, 171 specializations, 236 ingredients and 11 that
the page states more sharply than the Lean; an earlier report had to correct "several overstatements of literal
equivalence". 230 location cells were stale.

<a id="relations"></a>
**Relations.** This is the one definition of the words in this collection: the correspondence notes of
`statement-spine`, the writers' tables and the [template](../assets/correspondence.template.tsv) refer here. The
second column gives the plain reading.

| relation | reading | meaning | declarations listed |
|---|---|---|---|
| `DIRECT` | exact | the item states what the listed declaration states, up to notation | at least one |
| `WEAKENING` | specialization | the item is implied by the listed declarations and is weaker or more natural, never stronger | at least one |
| `COMPOSITION` | ingredient | the item follows from several listed declarations by elementary steps given in the text | at least one |
| `CITED` | ingredient | the text points to the listed declaration as the place where a step is proved (a proof pointer, a step of the deduction), without restating its content | at least one |
| `SHARPER` | sharper on the page | the page states more than the listed declarations prove (a sharper exponent, an extra clause, an argument of the paper that the Lean lacks); the declarations are the nearest ones | at least one |
| `NONE` | no counterpart | a remark, a convention, an explanatory argument or, on route LS, a claim with support `audited`; on route L never a numbered claim that a proof relies on | none; `file:line` points into the TeX |

A standard result cited from the literature still gets the declarations that prove it in the Lean, with one of the first
four relations; its bibliography key goes in `notes`. **Route L: a `SHARPER` row is a finding** for the drift protocol,
not a published row: the text is never stronger than the Lean. **Route LS:** the paper may be sharper than the Lean (in
campaign B one statement was proved with half its printed exponent, and a later comparison found no error in the
original). Such a row is published as `SHARPER` with support `both`, the nonclaims list it, and the text does not call
the sharper part formally checked ([L43](../../enslopify/references/lessons-learned.md#l43)).

**Support** (route LS; two words never share a meaning). It records what backs the claim. `lean`: proved by the
declarations listed, on the chain. `audited`: proved in the paper only and audited as on route S; it lists no
declaration, and its relation is `NONE`. `both`: a formal part (declarations listed) and an audited part, for example
a sharper bound; the relation is `SHARPER` when the page states more than the declarations. Recorded at intake, kept
through the spine, the review packets and this table. Example row: `lem:rate`, `Some.rate_of_step`, `SHARPER`,
`both`, `on-chain`, with the sharper exponent proved on paper and audited.

**Chain status** of the listed declarations, as `decl_status` in the graph of `lean-dependency-graph`
([L5](../../enslopify/references/lessons-learned.md#l5)). `on-chain`: every listed declaration is in the closure of the
main theorem (`used = 1`). `paper-only`: reached only from the paper-facing roots, used by nothing on the chain; it may
be cited as proved if it reaches no `sorry` or project axiom (`unproved = 0`). `dead`: proved in the development but
used by nothing. A row with no declaration has no chain value. A published table has no `dead` rows (pass
`--chain-allowed on-chain,paper-only`); `dead` exists for audit tables, such as the sorting of a third party's claims
([provenance and credit](provenance-and-credit.md)).

**Who writes it.** Writers deliver rows with every proposal; reviewers check them with the statements; the editor
merges them. Campaign A's Part I table had 657 rows and 807 name references, all in the closure.

## 2. The check

```
check_correspondence.py correspondence.tsv --db graph.sqlite --tex manuscript/ --displays \
    --commit 0a1b2c3 --lean-repo path/to/lean-source --check-graph-locations \
    --chain-allowed on-chain,paper-only --require-support --tally
```

(`--require-support` on route LS only.) It prints one line per failure (`NOT-IN-GRAPH`, `UNUSED`, `UNPROVED`,
`BAD-RELATION`, `NO-NAMES`, `BAD-SUPPORT`, `SUPPORT-MISMATCH`, `BAD-CHAIN`, `CHAIN-MISMATCH`, `CHAIN-UNVERIFIABLE`,
`NO-PIN`, `PIN-MISMATCH`, `LABEL-NOT-IN-TEX`, `NOT-IN-TABLE`, `BAD-LOCATION`, `STALE-LOCATION`) and a summary line:
rows, name references, distinct project and external names, and how many are in the closure. `--tally` adds the count
of rows per relation, chain status and support. Options:

- `--envs` chooses the statement environments whose labels must have rows (default: every environment declared by
  `\newtheorem`); `--displays` adds labelled displays (the table covers them: pass it in every release run);
  `--exclude-label` exempts labels by pattern.
- `--table`, `--name-col`, `--used-col`, `--path-col`, `--line-col` adapt to the graph's schema; `--col-*` to the
  table's headers.
- `--lean-repo` checks with `git` that every cited file exists at the pin and every cited line lies inside it; rows
  with relation `NONE` point into the TeX and are skipped.
- `--check-graph-locations` compares each name's file and line in the graph with the row: a mismatch means the row is
  stale.

Run it before every public push and after every round that adds or renames statements. On a working table in the
middle of a revision it typically finds statement labels without rows (statements added by a referee round), stale
locations after the Lean or the text moved, and relation cells holding free-text notes instead of a defined word; each
of these blocks publication until it is fixed.

**What it does not establish:** that the listed declarations prove the item, that the relation is the right word (it
checks that the word is allowed and that the declarations it requires are listed, nothing more), or that the row lists
everything the item needs. Those are judgments of the writer and the reviewer. The chain status is checked against the
graph, and the graph's limits apply ([L3](../../enslopify/references/lessons-learned.md#l3),
[L4](../../enslopify/references/lessons-learned.md#l4)).

## 3. Pins, re-pins, protected roots

- Record the full commit in the table (`# commit:`), and cite the same commit in the abstract, the introduction, the
  README and every link.
- **Re-pin on every change of either side.** A changed text adds, removes or relabels items; a new formal commit moves
  files and lines. Re-run the check, with `--lean-repo` and `--check-graph-locations`, and record the new pin in the
  changelog.
- **Protect the paper-facing declarations** as roots of every later dead-code sweep of the formal development, so that
  a declaration the table cites is not deleted because the top theorem does not use it (see `from-formalization.md`).
- **Publish the table before any text says it is published.**

## 4. The statement page

The first level of the public repository ([template](../assets/statement-page.template.md)). In order:

1. **The formal statement, verbatim**: the top-level theorem and the definitions at its core, copied exactly, each with
   a link to its lines at the pin; long structures in collapsible blocks. Copying follows the source's licence.
2. **What it says, in words**: a commentary in numbered clauses, each precise, for a reader who will not read Lean.
3. **A guide from each clause to the explanations** (outline units, the summary, the manuscript).
4. **The precise statement in ordinary mathematics**: conventions; each object defined with its own anchor; the main
   theorem with every quantifier, domain and order of limits as in the Lean; where the construction proves more than
   the formal statement, a detailed theorem with its narrower review scope stated.
5. **What is not claimed**: numbered, each saying exactly what is not asserted and citing where the formal source or an
   assessment of it says so. Campaign A's page lists thirteen, among them uniqueness of a limit or independence of the
   subsequence, universality, values at coincident points, and analyticity beyond what is stated.
6. **Correspondence with the source**: one row per item of the precise statement, with its declaration and pinned lines.

State how the page was checked: in campaign A the public theorem was transcribed and compared definition by definition
with the pinned Lean, including quantifiers, spaces and the order of choices. That is an interpretation check by
agents, separate from the kernel check, and the FAQ says so.

**The formal statement is not the reader's theorem** ([L15](../../enslopify/references/lessons-learned.md#l15)). In the
manuscript the natural main theorem comes first and the literal formal statement stands apart, in a section of its own
or an appendix, checked definition by definition; the statement page gives both, the formal one verbatim.
