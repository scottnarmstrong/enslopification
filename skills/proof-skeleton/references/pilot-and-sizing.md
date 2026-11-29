# The pilot and the page estimate

## The pilot

The pilot is the shortest document that lets the author check the whole argument and agree with it. Write it before
any statement is frozen and before any section is drafted. In campaign C the pilot was 8 pages:
- the toy picture;
- the state and the induction hypothesis;
- the step organized by toy term;
- the endgame;
- one strategy paragraph.

It went through several revisions, absorbing each adopted simplification.

**Contents:**
- **The strategy paragraph:** what the proof does, in words a specialist would use, in about ten lines. It later
  becomes the core of the paper's introduction.
- **The state and the induction hypothesis,** in full, as numbered clauses.
- **The step theorem by toy term,** each principal statement in natural form with a two-to-five-line reason it holds.
- **The endgame** (in a probabilistic proof, with its deterministic and probabilistic halves).
- **Notes for the author, not part of the paper:** each departure with its ledger id and status, so the author sees
  what is new.
- **Markers.** Every place where the argument is not yet checked is marked in colour in the draft. The pilot is
  finished when no marker remains (campaign C: zero markers after round five of the search). A marker comes off only
  when its step is checked or the author approves a change of scope; a step still unchecked at the freeze stays
  marked and goes to the closure audit as an open premise
  ([statement-spine](../../statement-spine/SKILL.md#route-s-frozen-groups)).

**The pilot outranks the source.** Once agreed, the order of authority for every later brief is: the pilot (the
architecture), then the ledger, then the source manuscript. List the pilot first in every brief.

**How the author reads it.** Ask for a verdict on the strategy, not on the prose. The author's first comments on the
pilot set the paper's conventions: notation, which exemplar papers to imitate, how theorem statements should look,
and the level of explanation. Record them the same day as binding style
([L24](../../enslopify/references/lessons-learned.md#l24)). In campaign C the author asked for a fixed notation
standard (that of an earlier paper by the same group) and for theorem statements in that paper's style, and said the
pilot's level of explanation was right. All of this went into the notation file and the style rules.

**When to publish it to the author.** Push the pilot to a branch the author can read in a browser, with only the
pilot files, and do not touch the shared working tree (see
[operations](../../enslopify/references/operations.md)).

## The page estimate

- **Measure, never guess.** Estimate the paper's length from the measured density of comparable text, for example
  the pilot's pages per principal statement, or a drafted section, times the number of modules. Give one number with
  a range. Before the pilot exists, give only a ledger sum (remaining source lines over source lines per page, minus
  proposed deletions), labelled as such.
- **Re-estimate after every simplification round,** and report the curve. Campaign C went from about 150 pages (range
  135–165) at the start, to about 124, 115 and 110 after successive rounds. The first draft was 103 pages, the third
  108, and the fourth, with a second main theorem added, 113.
- **The estimate is a budget.** Set section allowances from it, and over the allowance means not done
  ([L23](../../enslopify/references/lessons-learned.md#l23)). For the hardest sections, the author may make
  completeness binding and the page figure a guide.
- **Estimate time by throughput.** Use the size of the work divided by the measured size and duration of a finished
  comparable phase, adjusted for the number of agents ([L44](../../enslopify/references/lessons-learned.md#l44)).
