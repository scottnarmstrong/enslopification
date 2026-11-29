# Disclosure wordings

Templates for every place that says who wrote the text and what was checked. Fill the `{{...}}` placeholders once, in
a shared file, and copy the **same** sentences everywhere: the abstract, the introduction, the title page, the
manuscript README, the repository description and `CITATION.cff`. The author approves the wording and the author line;
agents never choose either. Choose the section of your route: 1 for route L, 2 for route S, 3 for route LS.
In `abstract.tex` the last sentences stand between the lines `% BEGIN-DISCLOSURE` and `% END-DISCLOSURE`, as the
introduction's provenance region does (the trace gate allows these two regions and no other).

Placeholders: `{{source}}` (route L, LS: the formal source, e.g. "the Lean code for the construction of X"),
`{{source_url}}`, `{{commit}}` (short hash), `{{axioms}}` (as the verification log reports them), `{{log_url}}`
(verification log at the pin), `{{table_url}}` (the published correspondence table), `{{process_url}}`,
`{{status_url}}`, `{{section}}` (the introduction's subsection on sources), `{{date}}`, `{{collaboration}}` (optional
sentence). Route S, LS: `{{original}}` (the original manuscript, its authors and where it appeared, as the author
words it), `{{departures_url}}` (the public list of departures), `{{audit}}` (what was audited, by which roles, in how many completed rounds, and which results remain open, from
the record; always "audited"), `{{boundary_url}}` (route LS: the claims with their support, `lean`, `audited` or
`both`).

## 1. Route L

### Abstract, last sentences

**While under construction**

> This paper was written entirely by AI agents from {{source}} (commit `{{commit}}`). The Lean proof is
> kernel-checked, with only the standard axioms. The agents compared every numbered statement here with the Lean
> declarations used by the main theorem; the correspondence table is published separately. The prose arguments were
> written and reviewed by AI agents. They are not machine-checked and have not been refereed by human mathematicians
> (Section {{section}}).

**Finished** (only after the author removes the markers)

> This paper was written entirely by AI agents from {{source}} (commit `{{commit}}`). Three kinds of checking are
> involved. The Lean kernel checks the formal proof. AI agents compared each numbered statement here with the Lean
> declarations it rests on. The prose proofs are not machine-checked and remain subject to mathematical review.
> Section {{section}} gives details.

Preconditions: the table at `{{table_url}}` is public before "published separately" appears; "compared every numbered
statement" only when the table has a row for every numbered statement (`check_correspondence.py --tex`) and each has
its own review record, a verdict in a report of the comparison (a label mentioned in a report is not enough, see
[claims and status](../references/claims-and-status.md)); "only the standard axioms" matches the log
at `{{log_url}}`; Section {{section}} exists. If people have since refereed or read the text, add who read what, in
the author's words.

### Introduction: the provenance region

One of the two regions the trace gate allows (the other is the abstract's last sentences), of fixed shape: **exactly two paragraphs of prose, no environment, no list.** Mark it
with a line `% BEGIN-DISCLOSURE` before it and `% END-DISCLOSURE` after it (the default markers of
`check_vocabulary.py`). Write it from the record ([provenance](../references/provenance-and-credit.md)).

```latex
\subsection{Source of the result and of this text}\label{sec:intro-source}
% BEGIN-DISCLOSURE
The mathematical result is due to {{source}}, at commit~\texttt{{{commit}}} of
\href{{{source_url}}}{the source repository}. Three kinds of checking are involved, and they should be kept apart.
The Lean kernel checks the formal proof; its \href{{{log_url}}}{verification log} reports no unproved placeholders and
only {{axioms}} as axioms. AI agents compared every numbered statement of this text with the Lean declarations used by
the main theorem (hypotheses, definitions, quantifier order, normalizations and conclusions, with usage determined
from the compiled dependencies); the correspondence table is published at \url{{{table_url}}}.

The prose arguments were written and reviewed by AI agents. They are not machine-checked and have not been refereed by
human mathematicians. A correct formal declaration does not by itself show that an English statement has kept its
hypotheses and quantifiers, or that a prose proof proves that statement. This text was written entirely by AI agents,
by the method described in \href{{{process_url}}}{\emph{How the manuscript is written}}. {{collaboration}}
% END-DISCLOSURE
```

(In TeX, `\texttt{{{commit}}}` is the macro's brace followed by the placeholder; fill it as `\texttt{3456e5e}`.)

## 2. Route S

Nothing is formally verified; the wording says so first.

**Abstract, last sentences (under construction)**

> This paper is a rewriting, by AI agents, of {{original}}, which it takes as its input. Nothing here is formally
> verified. {{audit}} The departures from the original are listed at {{departures_url}}. The prose was written and
> reviewed by AI agents and has not been refereed by human mathematicians (Section {{section}}).

**Finished:** the same, with the last sentence replaced by "The text remains subject to mathematical review."

**Provenance region (two paragraphs, as in section 1):** the first paragraph names the original manuscript and its
authors as the input and says what was kept and what was changed; the second says what was audited, by which roles
(for example "reviewers of another model family, refute first"), in how many completed rounds, that nothing is
formally verified, and where the list of departures is. The author line and the credit given to the original are the
author's decisions.

## 3. Route LS

**Abstract, last sentences (under construction)**

> This paper was written by AI agents from {{original}} and from {{source}} (commit `{{commit}}`). The results listed
> at {{boundary_url}} are formalized, and the Lean proof of them is kernel-checked, with only the standard axioms;
> AI agents compared each numbered statement of that part with the declarations it rests on (table at {{table_url}}).
> The remaining results are not formally verified: {{audit}} Where the text differs from the original it is listed at
> {{departures_url}}. The prose arguments were written and reviewed by AI agents and have not been refereed by human
> mathematicians (Section {{section}}).

The provenance region has two paragraphs: the first as the first paragraph of section 1 for the formalized part; the
second as the second paragraph of section 2 for the rest, ending with where the boundary is. The introduction states
the boundary in words, not only by link.

## 4. Title page, README, description, citation

- Author line: as the author decides (it may stay blank).
- While under construction: `\date{Draft of {{date}}}`, optionally with a short note linking `{{status_url}}`.
- README banner of the manuscript: **{{state}} ({{date}}).** {{what is written and reviewed}}. {{what review is under
  way}}, and sections may still change until they are marked *checked* in the [status table]({{status_url}}). Do not
  cite it as a finished proof.
- Repository description: "{{title}}: a natural-language proof written by AI agents from {{source or original}} (under
  construction)". Link text on companion pages: "the full manuscript (under construction)".
- `CITATION.cff`: end the abstract with the first sentence of the wording of your route, unchanged, and list the
  source (the formal source, or the original manuscript) under `references`.

## 5. Wordings never to use

- "written by checking every statement against the Lean" (merges three kinds of checking);
- "verified", "proved correct", "machine-checked" for the prose; "refereed" for agent reviews;
- route S: "verified", "checked", "independent of the original", "automatically translated"; say "audited"
  ([L30](../../enslopify/references/lessons-learned.md#l30));
- "complete proof" or "finished" while the markers are up;
- model names, paths, hashes of sessions: they stay in the process record.
