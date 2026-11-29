# The closure, the authors' record, and counting scopes

How to choose roots and mark the closure, how to add a second closure from a paper-facing layer, why only `used = 1`
declarations may be cited, how to compare the closure with a usage record that the authors publish (and what to do
when they publish none), and how to state what each count counts. Routes L and LS. Lessons:
[L3](../../enslopify/references/lessons-learned.md#l3), [L4](../../enslopify/references/lessons-learned.md#l4),
[L5](../../enslopify/references/lessons-learned.md#l5).

## Roots

Take the roots from the authors, verbatim: a headline list shipped with the release, the targets of their
verification program, or the theorems their README names. Do not choose them by hand. Campaign A's release named
seventeen headline results in one file (the public theorem, the detailed construction, special cases, comparison
results, and an alternative family of constructions); the campaign used all seventeen.

- The closure is the **union** of the roots' closures, roots included. Shared declarations count once: never add
  the sizes of separate closures.
- The union can be broader than the closure of the public theorem alone. With seventeen roots it contained an
  alternative construction that the public theorem does not need. Say which roots a count refers to.
- `closure.py` records the roots in the `roots` table and in `meta` (count, SHA-256 of the sorted list, parts
  followed, size). Quote the hash with any published count.
- The statement closure (`closure.py --statement-closure`, which writes nothing) is what is needed to *state* the
  roots: from every declaration reached it follows the statement references, and from a definition (def, abbrev,
  opaque, instance, field, structure, inductive type, constructor) also its body, which the graph records as proof
  references; a structure brings its constructors. A theorem reached this way contributes its statement only.
  `--parts statement,both` is not the same set: it misses a definition used only inside another definition's body.
  The statement closure is the natural starting list for the definitions a manuscript's first part must give; the
  script lists its members with `used = 0` (constructors that no proof reaches).

## The paper-facing layer: a second closure

Some releases carry a facade: modules that restate a paper's results. Give the declarations of those restatements
to `closure.py --paper-roots-file facade-roots.txt`, after the chain closure is marked. It reads every edge from
those roots and writes `decl_status`, one row per declaration:

| status | meaning |
|---|---|
| `chain` | `used = 1`: in the closure of the headline roots |
| `paper-only` | reached from the paper-facing roots, used by nothing on the chain |
| `dead` | reached from neither |

The column `unproved` is 1 for a declaration that reaches `sorryAx` or a project `axiom`. Reachability from a facade
is not proof: a facade root that relies on `sorry` is `paper-only` with `unproved = 1`, and `closure.py` names it and
exits 1. A library axiom is not a node and is not seen. The output names the roots of both closures; with several
headline roots, state which serves which main result.

In campaign B the closure from the two final theorems had 31,513 declarations, that from the facade roots 33,795.
Nine of the paper's 78 numbered statements were not on the chain, among them its central reduction theorem and the
proposition that proves it: proved and audited, but the chain builds its object directly from the ingredients. Of
431 matches of paper statements to declarations, 28 pointed to dead ones, proved in the paper's shape and then
bypassed. One identity printed in the paper was proved only in a module the facade does not export.

Label every paper statement with its status before any outline is drawn. A paper-only statement with `unproved = 0` may
be quoted as proved; it never organizes the paper and is never evidence for the main theorem. The architecture note says
in one paragraph where the paper's central theorem differs from the verified route. The script does not match paper
statements to declarations: that is [coarse-graining](../../coarse-graining/SKILL.md) (route LS).

## Cite only used declarations

A large development keeps what it no longer needs: earlier attempts, a second construction of the same object,
general versions next to specialised ones. Campaign A's source, too, contains alternative routes that the main
theorem does not use. A draft written while browsing such code can cite unused declarations as evidence; each such
citation must be replaced by a used one. Two independent spine drafts cited 204 and 119 names; a lookup found 6 and
4 with `used = 0`, and one of them, a rule for choosing a distinguished object taken from an unused route, would have
added a false condition to a principal statement.

**Rule:** a declaration may be cited as establishing a statement only if `used = 1`. Before writing "the Lean
proves X by Y", look Y up (`SELECT used FROM nodes WHERE name = ?`), and when the reason for a dependency is
unclear, print a chain from a root (`closure.py --db graph.sqlite --why Y`). Writers and reviewers need read-only
access to the database for this; a reviewer whose database queries are blocked must say so in the report.

## Comparing with the authors' usage record

Some releases list the declarations their verification reached. When they do, compare: it is the one independent
check of the extraction that is cheap, and the only one that tests the closure. **Never validate a graph only by
precision or recall on the edges the source cites** ([L3](../../enslopify/references/lessons-learned.md#l3)): the
text extractor of campaign A had 99% recall on cited edges and 92% recall of the closure against the record;
merging the record into the text graph raised it to 99.95%, and the compiled graph then added 1.36 million implicit
references. `compare_usage.py` does the comparison in four steps.

1. **Select the rows.** Keep what the record counts as used (in campaign A's record, a `status` column with the
   values `used`, `headline` and `outside`: `--filter status=used,headline`).
2. **Attribute to owners** with the graph's own rule (the `aux` table, then the auxiliary and private-name patterns
   stored in `meta`): the record lists constants, auxiliaries included. Campaign A's record listed 100,151 used
   constants plus 17 headline constants; attributed to owners, 74,115 declarations.
3. **Compare the sets.** Campaign A's closure had 74,093 declarations; the intersection 74,079; 14 were only in
   the closure and 36 only in the record. The symmetric difference is 50 although the totals differ by 22: always
   report both sides, not the difference of totals.
4. **Explain every class of difference**, with examples:
   - constructors whose inductive type is in the closure: the record counts a constructor when the recursor is
     reached; the graph links an inductive type to its constructors only through references (36 in the
     comparison of campaign A);
   - declarations reached only through auxiliary constants (`direct = 0` on every edge into them from a used
     declaration): a shared `_proof_N`, `match_N` or `_simp_N` constant can carry a reference that the record
     attributes differently (14 in campaign A);
   - names of the record that are not in the graph: metaprogramming constants, auxiliaries of library
     declarations, or a module left out of the extraction.

   A class you cannot explain is a finding: look for an extraction bug before publishing anything.

Write the result in one paragraph: the two counts, the intersection, both one-sided differences, the classes, and
the scope sentence: **this compares reached-name sets; it does not check individual edges, mathematical necessity,
or any English text.** Do not call the agreement a percentage of correctness.

## Without a usage record

Then nothing outside this pipeline checks the closure. Do three things, and report each as what it is:

1. **Spot-check chains.** Draw a random sample of used declarations
   (`SELECT name FROM nodes WHERE used = 1 ORDER BY random() LIMIT 20`), print a chain from a root to each
   (`closure.py --why`), and open every step of each chain in the source: each must be a real reference. Publish
   the sample, the chains and the result.
2. **Recompute the closure by a second route.** `ClosureCheck.lean` imports the root modules and walks the
   constants used in each type and value (`getUsedConstants`) through the project's modules:
   `lake env lean --run ClosureCheck.lean out.txt --import <root module> <roots>` (or `lean --run` with `LEAN_PATH`
   set to the build's library directories, where `lake` must not run), then
   `compare_usage.py --db graph.sqlite --record out.txt --no-header`, and explain every class of difference as
   above. It imports the whole development: run it alone. Both routes read the same compiled files: call the
   result **a cross-check of the extraction and the attribution, not an independent proof**.
3. **Check the main statement's names.** Every project declaration that the formal statement of the main theorem
   names (read from the source or the statement page) must have `used = 1`; one that does not means a missing
   edge.

## Counting scopes

Several counts look alike and are not. Publish a table that names each one, its number, and what it counts; the
data dictionary of campaign A's release had one ([L4](../../enslopify/references/lessons-learned.md#l4)).

| Quantity | Campaign A value | Counts |
|---|---:|---|
| used rows | 74,171 | database rows with `used = 1`, including 78 excess rows for repeated names |
| used declarations | 74,093 | **distinct names** with `used = 1`: always `COUNT(DISTINCT name)` |
| record, attributed to owners | 74,115 | the authors' used and headline constants after attribution |
| kernel replay | 100,168 | project declarations replayed by the authors' checker: a different convention |
| allocation | 77,099 | names assigned to units, inherited from an earlier map; not the closure |
| attributed lines | 413,085 | source lines under the allocation's convention, not lines of the closure |

Rules: count distinct names; say which roots; never present an allocation or a line total as "declarations used by
the main theorem" unless it is exactly that; when an older graph is replaced, say which published numbers changed
and which did not.

## Replacing a text graph

When a compiled graph replaces a text graph, compare them before switching: node sets, closure flags, edges by part,
and links between units. In campaign A some published links between units turned out to rest on
wrongly resolved names, and one real dependency between units (V.3 on II.1) appeared. Publish the changes with the
switch, in the changelog of whatever the graph feeds.
