# The automatic checks

Four programs, run after every integration, by writers on their own drafts before they finish, and by the roll-out
driver as the `check` command of a writing stage (a non-zero exit sends the draft back once, with the check's output
appended to the prompt; see [writing-workflow](../../writing-workflow/SKILL.md)). All take paths as arguments; none
knows a project name. Test each on a planted fault before relying on it.

| Check | Script | Fails on |
|---|---|---|
| shape | `check_shape.py` | a statement, definition or main theorem over its word cap or reference cap |
| vocabulary (the trace gate) | `check_vocabulary.py` | a banned word, habitual phrase, process word, file path, Lean name or source nickname; a bad exception region |
| compilation | `check_section.sh` | errors, no PDF, multiply defined labels, overfull boxes (and the two checks above); without latexmk it reports SKIPPED, exit 3 |
| pages | `page_report.py` | a section over a capped allowance |

## Shape

`check_shape.py FILE...` or `check_shape.py --root main.tex` (every active `\input`/`\include`). It also reads
Markdown files whose statements are raw LaTeX environments, such as a statement spine.

**Counting rule.** The body is the text between `\begin{ENV}` (its optional title not counted) and `\end{ENV}`.
Comments and `\label{…}` are removed; every control word and each of the characters `{ } $ \ & _ ^` becomes a space;
the remaining whitespace-separated tokens are counted. Formulas therefore count as their tokens:
`$\sup_{x\in B}|u(x)|\le C$` counts 4. Keep the rule fixed for a whole campaign, so that numbers stay comparable.

**References.** Each `\ref`, `\eqref`, `\autoref`, `\nameref` counts once; `\cref` counts once per label; `\crefrange`
once; statement tags count when `--tag-regex` matches them outside command arguments; two references or two tags
joined by a dash form a range and count once. Citations of the literature are not counted.

**Configuration.** Defaults (the word caps and the four-reference cap are those measured in campaign A): statements
100/150 words and 4 references, definitions 120/200 and 6, main theorems 200/250 and 8. Change them with
`--env NAME=T/C/R`, `--main-env NAME`, `--main-caps T/C/R`, or a JSON file (`assets/shape-config.example.json`, which
also shows a tag pattern). Every main-theorem environment must be listed: a checker that skipped it let a theorem
listing about forty labels through ([L10](../../enslopify/references/lessons-learned.md#l10)). `--list` prints every
environment as TSV, for the measured-shape tables of a spine; `--json` for programs.

## Vocabulary: the trace gate

`check_vocabulary.py --root main.tex` scans every active input, comments included. Before matching it blanks the
arguments of label, reference, citation, input, graphics and URL commands and every remaining control word, so labels,
file names in `\input` and macro names do not count. **Run it in every writer's loop and at every integration, from
the first draft on**; the gate written after the draft costs a rewrite
([L45](../../enslopify/references/lessons-learned.md#l45)).

- **Categories** are the pattern files in `assets/wordlists/`, one regex per line: `banned-words` (a copy of the list
  of `latex-math-writing`; keep it in sync), `habitual-phrasing`, `process-words`, `file-paths`, `lean-names`. Add the
  development's namespaces with `--lean-namespace` and project lists with `--patterns CATEGORY=FILE`: the retired code
  words of the terminology table, the names of the models and tools in the process record.
- **Routes L and LS** (the trace gate): no Lean names, "formalized", declarations or file paths in the TeX. The shipped
  lists and the namespaces do it. **Route S variant:** add the source manuscript's nicknames and process words as
  `--patterns source-terms=FILE`.
- **Allowed phrases** (`allow.txt`) drop a hit that lies inside them, such as "spectral gap" or "lens space". Each
  entry is a decision about a literal technical term, taken by the author and recorded as a comment above the entry
  (who, when). Some listed words are terms of art in some fields (a gap in a spectrum, a bridge of a graph, a
  certificate in complexity theory): allow the phrase, narrowly (`\bbridges? of the graph\b`, never `\bbridge\b`). In
  overnight mode the editor may allow a term provisionally and puts it on the morning list
  ([L35](../../enslopify/references/lessons-learned.md#l35)).
- **The exception region is structural.** Between two marker comments (default `BEGIN-DISCLOSURE` and
  `END-DISCLOSURE`; set others with `--begin-marker`, `--end-marker`) only the categories named by `--except` (default:
  process words) are exempt; Lean names and banned words are not. A region fails the check if it is unterminated,
  nested, longer than `--max-region-lines` (25), made of more than `--max-region-paragraphs` blank-line-separated
  paragraphs (default 2), or contains a `\begin`/`\end` environment or an `\item` (unless `--region-environments`).
  A file with two regions fails, and so do more than `--max-regions` (2) in all: the introduction's subsection and
  the abstract's last sentences. The shape is fixed; the words in it are never a list of exceptions. The text of
  `\href{url}{text}` is scanned; only the address is blanked.

Output is `file:line:category:match`. Run it on the whole root before any public commit, and make passing it a
condition of every commit to the public repository.

## Compilation of one section

`check_section.sh -m main.tex SECTION.tex` takes the preamble of `main.tex` (everything before `\begin{document}`,
relative `\input` paths rewritten), wraps the section in it, compiles in a temporary directory with latexmk, and
reports pages, errors, undefined references and citations, multiply defined labels and overfull boxes; then it runs
the two checks above on the section (`-V` and `-S` pass options to them). Undefined references are expected, since the
other sections are absent, and never fail the check; errors, duplicate labels and overfull boxes do (`-O` reports
overfull boxes without failing), and so does a run in which LaTeX writes no PDF (the first errors of the log are
printed). Without latexmk nothing is compiled: the text checks still run, and the script ends with `SKIPPED` and exit
3, never `PASS`, because pages, errors, labels and boxes were not measured; a `check` stage of the driver treats exit 3
as a failure. Exit 2 is a usage error; a dry run (`-n`) exits 0. Writers run it on their proposals; the editor runs
the full build after integration, where undefined references must be zero.

## Pages per section, and the page of the main theorem

`page_report.py --toc main.toc --allowances allowances.tsv` reads the start page of every section from the compiled
table of contents and the page total from the log, and compares each section with its allowance. Each allowance is a
**cap** (over = not done, the check fails) or a **guide** (over = report the measured length and the reason)
([L23](../../enslopify/references/lessons-learned.md#l23)). Sections that share a page make each figure exact to within
one page.

**Track the page on which the main theorem appears** as a number, after every round
([L14](../../enslopify/references/lessons-learned.md#l14)): `page_report.py --aux main.aux --from-labels --allowances
labels.tsv` with the main theorem's label as a key prints its start page. In campaign A it was page 32 before the
rebuild of Part I and page 14 after. Also measure before and after every pass
([L2](../../enslopify/references/lessons-learned.md#l2), [L7](../../enslopify/references/lessons-learned.md#l7)): a page
plan made before the pilots can be far too small for the hardest sections.

## What passing establishes, and what it does not

Passing these checks establishes that none of the measured mechanical faults is present: no environment over its caps
under the stated counting rule, no listed word or pattern outside a region of the permitted shape, no compile error,
duplicate label or overfull box in the standalone build, no section over a capped allowance.

It establishes nothing about the mathematics: not that a statement is true, faithful to the authority, or one idea;
not that a definition is concrete or its chain closed; not that an explanatory sentence is true
([L20](../../enslopify/references/lessons-learned.md#l20)); not that the terminology is the literature's (only that
retired words are absent); not that a trace the lists do not name is absent; not that the pages look right, which
needs eyes on every page ([L29](../../enslopify/references/lessons-learned.md#l29)). A statement under every cap can
still be unreadable. Those questions go to the reviewers of [writing-workflow](../../writing-workflow/SKILL.md) and to
the exposition review (`assets/prompts/exposition-review.md`, run per section; its manuscript-wide variant for the
editorial pass is `exposition-reviewer.md` of [referee-adjudication](../../referee-adjudication/SKILL.md)).
