# Extensions: adding a theorem after a draft exists

Once a modular draft exists, the author often asks for more: a second main theorem, a sharper bound, a structural
statement the proof constructs but never states. A modular architecture makes this cheap. A tangled draft makes it a
rewrite. Treat an extension as a short campaign of its own, with the same gates.

In campaign C the author asked, after the third draft, for a second main theorem: a description of the structure the
proof builds at the observation scale. The first theorem was to follow from it. The extension took about three hours.
The paper grew from 108 to 113 pages, against an estimate of 3–5.

## Steps

1. **Proposal.** A strong research agent proposes the statement clause by clause, with the source of each clause in
   the existing proofs, the new proof needed, and its cost in pages. In campaign C, four short research jobs came
   first.
2. **Plan and decisions.** The orchestrator writes a plan:
   - the target;
   - the clauses with their sources;
   - the decisions for the author, each with a recommendation. Examples: finite-stage or exact form; a separate
     theorem or a clause; which optional estimates to include; notation;
   - the packets;
   - the estimated growth;
   - the research tracks deliberately left out.

   Keep out anything that would reopen the induction hypothesis. ★ The author rules.
3. **Freeze after an independent audit.** Draft the statement as a new frozen group, and record the change as drift.
   Then run one independent statement audit: does the new theorem carry what the old one needs, and is every clause
   supported by the existing proofs or by a stated new argument? In campaign C the audit returned FREEZE WITH REPAIRS,
   with one blocking missing hypothesis that the deduction of the first theorem needed. The repaired statement was
   frozen. ★ The author approves.
4. **Write.** Assign one packet per affected part (introduction; the statement part; the proof section). Statements
   that the new theorem now packages stop being public and become lemmas of its proof. Give writers the frozen text,
   the plan, and the diff they must produce.
5. **Listen to the consumers.** The writer who uses a statement in a deduction finds what its auditor missed. In
   campaign C, the writer of the deduction "new theorem ⇒ old theorem" found that a clause held almost surely for each
   value of the parameter separately, while the deduction needed one event for all values. The frozen statement
   gained "depending on the parameter only through the stage", recorded as a drift entry with the writer's report as
   evidence ([L42](lessons-learned.md#l42)).
6. **Integrate and audit the diff.** Assemble, build, and run a diff audit of the changed passages only, by a
   reviewer of another family. It also confirms that the new theorem implies the old one. In campaign C the audit
   found no blocking defect and seven minor defects. The orchestrator fixed them, and they concerned the scope of
   claims, units in an example, and a dropped normalization.
7. **Back up and publish** as any draft: a local build and a backup first, then publication after the author's OK
   ([operations](operations.md)).

## What makes extensions cheap

- **The deterministic/probabilistic split.** When every estimate is a deterministic theorem plus a probability bound,
  a structural theorem is mostly a matter of stating, at one stage, what the induction hypothesis already gives.
- **One state.** The objects the new theorem describes are already functions of the state, so nothing new is carried.
- **A frozen surface with a drift log.** The new theorem enters as one group with one drift entry. Every consumer of
  the statements it absorbs is found by the label checker.

## What to refuse or defer

Some extensions change the induction hypothesis: a stronger integrability, an exact rather than finite-stage form, a
bound the step's tests cannot see. Put each to the author as a research track with its obstruction stated, not as
part of the extension. In campaign C four such tracks were recorded and deferred.
