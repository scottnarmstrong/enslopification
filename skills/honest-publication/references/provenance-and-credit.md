# Provenance, third parties, priority, private material and credit

Five things a public page says about where the work came from and who is owed what. Each is written from a record, not
from memory, and each needs the author's approval before it is public.

## 1. Provenance, written from the record

The author may ask for a short account (two paragraphs, the trace gate's provenance region) of how the manuscript was
prepared. Write it from the repository history and the session records, not from what the orchestrator remembers
([L30](../../enslopify/references/lessons-learned.md#l30)).

1. A process reviewer of another family reads the main session's record and its child sessions' (in campaign B: 3,677
   records and 83 child sessions) and the repository history.
2. The reviewer lists the phrases the record **supports** and those it **does not**, each with its evidence. Only
   completed review rounds count.
3. The paragraphs use only supported phrases. In campaign B the record supported "prepared from the formalization" and
   "organized using the dependencies of the final theorems". It did not support "automatically translated", "derived
   only from the dependency graph", "independent of the original paper" or "the LaTeX was formally verified".
4. **Name every input.** In campaign B the original paper had been read for notation, level of detail and
   comparisons, so omitting it would have hidden a real input. On route S the source manuscript and its authors are
   the main input.
5. **Model identifiers, paths and hashes stay in the process record**, not in the paper. The paper says "AI agents";
   the process page may say which families by role.

## 2. Claims by third parties (routes L and LS)

When someone else's paper relies on the result, sort each claim they attribute to the construction into one of three
layers ([L43](../../enslopify/references/lessons-learned.md#l43), campaign B):

| layer | meaning | what may be said |
|---|---|---|
| **on the chain** | used by the kernel-checked proof of the final theorems | attribute it to the construction |
| **off the chain** | proved in the development, used by nothing | proved, but not part of what the final theorems rest on; not attributed to the construction |
| **their own deduction** | the third party's argument from facts on the chain | theirs; the construction supplies only the ingredients |

Audit against both the original paper and the Lean, with the chain status of the correspondence table. In campaign B
an appendix of this kind matched every formula and constant, but twelve page references were off by one, three headline
statements were the specialist's own deductions, one cited result was proved but off the chain and one cited estimate
was proved nowhere in its printed form. The audit gave an edit list: correct every attribution and reroute two
arguments through verified facts. Keep it brief: one table, one list of edits.

## 3. Priority

A description of features is not a literature comparison, and the agents' assurance of completeness was wrong
([L58](../../enslopify/references/lessons-learned.md#l58)). In campaign B a review of the introduction recorded the
comparison with the closest literature as complete; a later search, which the author requested, found four close
precedents from two lines of work missing, and reviewers of another family flagged four attributions that omitted a
hypothesis of the cited theorem or described its terms wrongly.

- **Search for priority separately**: who proved the closest results, by which methods, under which hypotheses.
- **Check every attribution against the source itself**, with an exact locator; obtain sources from the author when
  they cannot be retrieved.
- **Never record a literature review as complete.** Record what was searched, when, and by whom; say "not a systematic
  comparison".

## 4. Private byproducts and sources

A campaign produces research beyond the paper (open problems, side studies) and uses private sources (readers' notes,
other groups' drafts, the author's remarks). Once pushed, any of these can be copied
([L59](../../enslopify/references/lessons-learned.md#l59)).

- Keep byproducts in an ignored folder **outside every pushed repository**, the private working repository included.
- Ask the author before publishing anything from it.
- Add its topics to the hygiene pattern list, so that a public commit mentioning them fails (the
  [pre-publication checklist](../assets/prepublication-checklist.md) runs it).

## 5. The credit log

Credit what unblocked you. In campaign A another group's public account helped resolve design decisions, and another
group's draft of the same proof supplied the shape of the opening part and several devices
([L27](../../enslopify/references/lessons-learned.md#l27)); the author required an acknowledgement naming what each
contributed, citations where it was used, paraphrase rather than copying, and no credit for what a source merely
confirmed (those are listed as "confirms").

Keep `CREDITS.tsv` ([template](../assets/credit-log.template.tsv)): **idea, source, where used, wording of the
acknowledgement, approved by the author (who, when)**. The author approves the wording and the place; nothing goes
public unapproved. A collaboration is described as a collaboration and **never presented as a review**. The author may
remove acknowledgements from a page (campaign A's README kept none; authorship was recorded in the citation file only):
the log records the decision.
