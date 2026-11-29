# Departures from the source

A modular architecture changes the mathematics. Make every change visible, classified and checked, so that the author
always knows what is new and nothing known to fail comes back in disguise.

## Classes

| class | meaning | who decides |
|---|---|---|
| 0 | repackaging: the same mathematics, stated or ordered differently | the orchestrator |
| 1 | re-proof by the same strategy: a cleaner proof of the same statement, or a changed intermediate statement | the orchestrator, with an independent audit |
| 2 | new mechanism: a different construction, a changed main hypothesis, a changed main theorem | **the author** |

When readers, the orchestrator or auditors classify a departure differently, the higher class stands until an audit or
the author settles it. A change that keeps a printed statement true but no longer sharp for the new proof is class 0 or
1 for the proof, and a question for the author about the statement
([L39](../../enslopify/references/lessons-learned.md#l39)).

In campaign C the author ruled at the start that the tangled sections be **replaced, not repackaged**, and that
departures were expected. That ruling is what made the modular paper possible. Ask for it explicitly, with the map in
hand ([L38](../../enslopify/references/lessons-learned.md#l38)).

## The ledger

Record every departure in `NEW-MATH.md` (`assets/new-math-template.md`) before it reaches a statement:
- the source mechanism with lines;
- the replacement;
- the class;
- why it is true;
- the checks;
- the statements it changes;
- the pages;
- the verdicts.

Campaign C's ledger reached 54 entries; everything adopted after the design review was class 0 or 1. A repair imposed by
an audit is part of the departure. **Never delete an entry.** Refuted and rejected ideas stay, with their reasons. In
campaign C, three of the first five research questions came back INVALID. Their entries stopped the same ideas from
returning in later search rounds.

## Checks before adoption

1. **The dead-ends catalog.** A list of approaches known to fail, with the reason for each. If the campaign has none,
   start one with the first refutation. Check every candidate against it.
2. **Errata and counterexamples.** Known errors in the source, findings of any formalization, explicit
   counterexamples. In campaign C a claim the author hoped for (log-normal moments of every order) was already known
   to be false under the assumptions. The ledger said so before anyone tried to prove it.
3. **Every consumer.** A changed intermediate statement changes what its consumers may use. List them and check each
   one.
4. **An independent audit** for class 1 and 2, refute-first, by an agent that did not propose the change. At scale,
   use [simplification-search](../../simplification-search/SKILL.md): two audits, and adoption only when both
   confirm.

## Author rulings

- Put each class-2 departure to the author as a decision entry in `MAP.md`: the options, what each costs and keeps,
  and the recommendation.
- **Quantitative information the author values is not yours to trade.** In campaign C the author approved seven of eight
  architecture decisions and rejected the one that would have weakened a sharp quantitative estimate
  ([L39](../../enslopify/references/lessons-learned.md#l39)).
- When the author's reason for a ruling rests on a factual premise, check the premise and report before acting. In
  campaign C the premise behind the rejected decision was not stated in the source and was partly a known dead end;
  the author kept the ruling and deferred the wish behind it. Put every deferred wish on the deferred list
  ([author decisions](../../enslopify/references/author-decisions.md)).
- When the author pre-approves ("adopt whatever both audits confirm"), record the pre-approval and its scope in the
  ledger, and apply it only within that scope.
