# Terminology from the literature

A source names its objects for its authors' convenience, and writers who read it reuse those names
([L28](../../enslopify/references/lessons-learned.md#l28)): a formal development speaks of molecules, seeds, tokens and
readouts; a messy manuscript has its own nicknames. The literature has words for most such objects, and a reader who
knows the field reads those without effort. Translate with a table, and make the check enforce it.

## Before writing: the collisions

The banned-word list forbids words for schedules, budgets, clocks, gates, certificates, ledgers, bridges and gaps
(except in the standard senses). In campaign A the code used several of these as names of mathematical objects: its
sequence of scales, its bounds on determinants, its maps between levels. One name for a normalization constant
contained a word that the theory reserves for a different object, and a human reader asked for its renaming late.

So, before any writer starts, `NOTATION.md` gets a section **"Source terms that collide"**: every term of the source
that hits the banned list, or that uses a word the literature reserves for another object, with its replacement. Each
row has the source term, the hit (banned word or the other object), the replacement, and a gloss. The patterns of the
section go into the vocabulary check as their own category, and the replacements into every writer's brief. The terms
human readers use go on a **protected list** in the same file: a protected term is never renamed, only glossed.

## The table (before the editorial pass)

Start from `assets/terminology-header.tsv`:

| # | current term | proposed term | sources (n) | recommendation | note |
|---|---|---|---|---|---|

- **current term:** the word or symbol as the text uses it, with every meaning it has (a word with several meanings
  keeps at most one, defined; the others are renamed).
- **proposed term:** the literature's term, with a reference where it is not standard; or "keep".
- **sources (n):** every review that proposed a change or used the term, with a count. Mark the human readers.
- **recommendation:** adopt, keep, merge (two names for one object), or author (the change touches an approved
  statement).
- **note:** the gloss added at the definition, the index entry, what the change must not break.

Collect the rows from every review: ask each exposition reviewer to end with a list of manuscript-wide renamings, and
take the terms the human readers used from their notes. In campaign A the table had 62 rows; 16 were "keep" because a
human reader used the term, although three to six agent reviews had proposed renaming each.

## Rules

- **Human readers outrank agents** ([L26](../../enslopify/references/lessons-learned.md#l26)). Every term a human
  reader uses is kept, even when agents propose a better one; it gets a gloss at its definition ("we call such a block
  *good*: the field on it is small"). Every row records its sources, human readers marked as such.
- **Adopt the literature's term** when one exists and no human reader uses the code's word.
- **One symbol, one meaning.** Rename where a symbol has two meanings, where a local name clashes with a name of the
  opening part, or where hypothesis labels clash with axiom labels.
- **Approved statements need approval.** A renaming inside a frozen statement goes to the author, and the word stays
  until the author rules.
- **Tags are not words.** In prose, cite "Theorem 4.2 (fixed-volume limit)", not a bare tag; tags stay in statement
  titles, where the reader learns them.

## Make it stick

Apply the table in one pass over the whole manuscript, with the glosses and the index of notation. Then put every
retired word into a pattern file for the vocabulary check, as its own category, for example `retired-terms.txt` with
one line `\bmolecules?\b` per word, and run `check_vocabulary.py --patterns retired-terms=retired-terms.txt`. A rule
enforced by the check is followed; a table that nobody checks is forgotten by the next writer
([L1](../../enslopify/references/lessons-learned.md#l1)).
