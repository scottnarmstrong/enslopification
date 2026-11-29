# Rounds: questions, partitions, briefs

## Targeted questions

The map's design questions come first, before any open search. Examples: can this error be held to a smaller
tolerance than that one, so that a linear bound suffices? Can one construction replace two? Can this stored record be
recomputed from the current state?
Give each question its own job:
- **One question, one explorer, explore and break in the same job.** The explorer looks for the cleanest valid version
  and searches seriously for a counterexample or an obstruction. No other job works on the question, so it holds back
  on neither side.
- **Verdict first:** VALID, VALID WITH CHANGES or INVALID, then the precise statement as it would be adopted, the
  analysis consumer by consumer, the obstructions tried, what is deleted, the remaining risks, and any suspected
  source errors (reported, never silently repaired).
- Campaign C ran three such jobs first: one VALID WITH CHANGES and two INVALID. Two follow-up questions also came back
  INVALID. Each INVALID result closed a direction for every later round and saved work.

## Open rounds

- **Partition by area, not by section.** Three explorers per round worked well:
  - the induction step;
  - the analytic toolkit, geometry and probability;
  - the endgame, the base cases and the architecture.

  Overlaps between areas are expected. The auditors handle double counting.
- **Use a different model family, or a different explorer, in successive rounds** where available, so that each round
  looks with fresh eyes. Campaign C's explorers came from a strong research family different from both the writers'
  and the auditors'.
- **The round brief** (`assets/round-brief.md`) states:
  - **where things stand,** with the current page estimate and its basis (source lines per page);
  - **read first:** the pilot, the ledger, the map, the previous round's reports and audits;
  - **already adopted:** do not re-propose;
  - **already refuted:** re-propose only with a genuinely new mechanism, and say what is new;
  - **open items:** good targets, not presumed solvable;
  - **fixed:** the main theorem as stated, and every author ruling. In campaign C one ruling kept a sharp estimate;
    explorers were told not to propose dropping it.
- **Quality over count.** Tell explorers that the previous auditors found a gap in almost every proposal, and that a
  few completely checked candidates are worth more than many sketches. Candidates must carry the actual exponent
  arithmetic at the actual parameters.

## Explorer standards (`assets/explorer-common.md`)

- Label every claim VERIFIED (computed or checked in the source), PLAUSIBLE or OPEN.
- Cite source lines exactly. The dossiers are summaries; check anything load-bearing in the source.
- Check every proposal against the dead-ends catalog and the errata.
- Read-only: no edits, no builds, no git writes.
- Output a ranked candidate list, each with the claimed saving in lines and pages, the consumers checked, and the
  risk.

## Cadence

In campaign C a round took about 40 minutes of wall-clock for the explorers and 15–30 minutes for the paired audits.
Five rounds, from the first questions to the decision to stop, took under four hours.
