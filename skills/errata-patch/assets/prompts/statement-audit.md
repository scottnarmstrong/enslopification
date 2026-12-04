# Statement audit: the frozen statements of the formalization against the new draft of [the paper]

The formalization of [the paper] is pinned to [the old draft]. The new draft (`[TREE]/sections/`, compiled
`[TREE]/build/[main].pdf`) is the one the authors will release, and the pin is to move to it. First check that the
frozen statements say what the new draft says.

- Frozen statements: `[FROZEN]/` ([K] files). The frozen definitions they use: `[DEFS]/`, and whatever they import.
- The new draft's statements: [the main theorems and assumptions, with files], [other frozen results, with files].
- Known, accepted differences (recorded deviations): [list]. Re-check each one: report its exact clauses on both sides,
  and anything about it that has changed since it was accepted.

For each frozen statement, refute first: find the paper statement it formalizes, then compare hypotheses, quantifier
order, conclusions, constants and what they depend on, and every definition the statement uses, unfolded. Read the
definitions in the formal source, not their docstrings. Classify the relation: EXACT; FORMAL STRONGER (the paper's
statement is an immediate consequence); PAPER STRONGER (the paper claims something the formalization does not prove);
MISMATCH. Report also each principal paper statement that has no frozen counterpart, and whether the declarations that
would support it are proved at the pin.

You are read-only. Your final message is the report: one table `frozen statement | paper statement (file:line) |
relation | note`, then every PAPER STRONGER or MISMATCH with the clauses quoted from both sides and the smallest change
to the paper that would make it EXACT or FORMAL STRONGER.
