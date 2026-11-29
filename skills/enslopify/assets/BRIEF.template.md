# Brief: <title of the manuscript>

The one register of decisions: `MAP.md` gives the argument for each design decision and `MORNING.md` lists the open
ones by ID; both point here. Decisions only, each with its date and who approved it; a default taken while the author is away is marked
"provisional" until the author rules. Progress lives in `REGISTER.md` and `MORNING.md`.

## Route, source and authority
- Route: <L | S | LS> (see enslopify/references/routes.md); for partial Lean, which part is which.
- Formal development (L, LS): <repository URL>, pinned commit `<full hash>`, Lean <version>, axioms reported by its
  verification record: <list>. "The Lean" means the closure of the headline results: <roots>, computed from the
  compiled graph (`used = 1`). Unused declarations are never evidence.
- Manuscript (S, LS): <path>, pinned revision `<hash or date>`; errata ledger <path>; dead-ends catalog <path>;
  the author's heuristic notes <path>. Nothing in it is trusted until audited.
- Maps (evidence, not authority): dossiers, map, outlines, summary, glossary, graph. Order of authority for briefs
  once agreed: the pilot, then the departures ledger, then the source.
- Literature cited for standard results: <list>, each checked against the source before it is cited.

## Decisions (see enslopify/references/author-decisions.md)
| # | decision | ruling | date, by |
|---|---|---|---|
| D1 | route and authority | | |
| D2 | principal results and their form | | |
| D3 | replace or repackage (S, LS); class-2 departures | | |
| D4 | reader, exemplar paper, notation authority, detail standard | | |
| D5 | structure: two parts or one | | |
| D6 | formal traces in the text; correspondence table (L, LS) | | |
| D7 | what is cited rather than proved | | |
| D8 | workers and quota: models, effort, concurrency, family separation | | |
| D9 | length: total, per part; who may exceed | | |
| D10 | authorship, disclosure, visibility, markers | | |

## Pre-approvals
- <date>: <scope, word for word> (for example "adopt whatever both audits confirm").

## Deferred list
| wish | deferred by (ruling, date) | owner | comes back at |
|---|---|---|---|

## Form
- Canonical manuscript: <path>, one editor. Style authority: `STYLE.md`; detail: `DETAIL-STANDARD.md`.
- Build: <command>. Checks: shape, vocabulary, compile, pages (see exposition-standards).

## Architecture and frozen statements
- Architecture approved: <date>; design decisions: <list>. Pilot agreed: <date>.
- Frozen: <date>; principal statements: <list of tags>; structural decisions: <list>.

## Drift
Every change to a frozen statement is logged in `spine/DRIFT-LOG.md` (the only drift log); its approval is
recorded under Rulings below.

## Rulings
- <date>: <ruling, verbatim in substance>.
