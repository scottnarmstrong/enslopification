# The critic loop (optional)

A critic is an agent that predicts the author's located comments on a passage. It is trained on his critiques, one
session at a time, and later lets writers iterate without the author. It gives findings, not a score: a scalar score
invites gaming.

## A session

1. Choose passages of different kinds (a statement, a construction, a proof opening, a technical estimate).
2. **Blind predictions.** Before the author critiques, run the critic on each passage (two models if possible).
   Write-protect its reports, and do not read them, so that the distillation of his critique is not anchored on them.
3. The author critiques freely, by page and line of a line-numbered PDF. Save it verbatim.
4. Distill each of his points into a rule or an amendment, quoting him; promote the H rules he confirms; delete the
   ones he contradicts. He skims the changes.
5. **Score.** Match the critic's findings to his points.
   - Recall: the share of his points the critic caught, with his major points counted separately.
   - Precision: the share of the critic's major findings that he made or endorses. Show him its unmatched findings in a
     short agree/disagree list; his answers are training data too.
6. Stop training when, on two consecutive sessions, recall of his major points is at least 80% and precision at least
   70%. Then writers may iterate against the critic two or three times before the author reads.

## Report format

```markdown
# Critic report: <passage>
Verdict: ACCEPT | REVISE | REWRITE
## The author's first three comments    (three short quotes in his voice)
## Findings
| # | Location | Quote | Rule | Severity | Confidence |
(then one short paragraph per finding: what is wrong, what the author would want)
## Rules the passage suggests            (candidate rules, marked NEW above)
## What is good
```

Severity: MAJOR if he would ask for the paragraph or proof to be rewritten; MINOR for a local fix. Confidence is the
probability that he raises the point. Calibrate on one passage he approved (expect ACCEPT) and one he condemned
(expect REWRITE) before the first session.

## What campaign C showed

The critic passed both calibration passages, but on the pilot rewrite it predicted REVISE with several major
findings, while the author called the pilot "amazingly well done" and made four minor comments. A critic seeded only
from rules overestimates how harsh the author is about text that follows the rules. Two consequences:
- run the critic on approved text as well as on bad text, and add approved rewrites to its calibration;
- do not gate a roll-out on the critic before it has met the stopping criterion; gate it on the author's verdict on
  the pilot.
