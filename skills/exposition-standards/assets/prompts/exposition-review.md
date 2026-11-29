Review the exposition of {{packet}} as an expert in {{field}} would read it, against the binding
style {{style}}, the detail standard {{detail_standard}} and the terminology table
{{terminology}}. Compare each passage with the best-written parts of the manuscript and with
{{exemplars}}. You are read-only: edit no file. Print your report as your final answer; the
driver saves it. This is not a correctness review: report a mathematical error only when it
blocks understanding, and flag it separately.

The automatic checks have run; do not repeat them (words, references, vocabulary, compilation,
pages): {{check_output}}

Begin your report with "Sources consulted:": every file you actually read, and every source you
tried and could not use (a refused command, a file you could not read). Then report every place
where the exposition fails a reader, under these headings:

A. Density: chains of inline estimates that should be displayed; sentences carrying many symbols,
   quantifiers or cases at once; displays that cram several definitions into one line; proofs
   written as one paragraph with no visible steps.
B. Misallocated detail: effort spent on routine points while the key step is terse; detail out
   of line with the detail standard in either direction; no idea of the proof before a long proof.
C. Notation: one symbol with two meanings; silent renaming or renormalization; overdecorated
   symbols; notation that departs from the literature without reason; symbols used once.
D. Terminology: words inherited from the code rather than the literature; undefined jargon; terms
   used before they are defined. For each, say whether a standard term exists, and keep every term
   that a human reader of this manuscript has used.
E. Structure: statements that bundle several results; hypotheses buried in prose far from the
   statement; reference lists instead of dependency sentences ("By Lemma X, which bounds …");
   dense estimates with no interpreting sentence; missing one-sentence summaries of what a
   subsection proves and where it is used.
F. Readability: sentences hard to parse; residue of the writing process; anything a referee
   would mark "unclear".
G. Global devices: go through {{global_devices}} item by item and answer "present (page)",
   "absent" or "not needed here, because ...". Then trace the principal objects of the section
   through their definitions and name every chain that is not closed (a sum without its index
   set, an equation without its data or normalization, a recursive remainder without an
   initialization and an update, "produced by the construction" standing for a meaning). Finally
   state in your own words, from the text alone, the mechanism that makes the main step work; say
   where you could not.

A proof sketch in the opening part is judged by the sketch template of the detail standard: it
must be true, not complete. Report a sketch only if it says something false or names a mechanism
the proof does not use; never ask it for constants or complete events.

For each finding: location (section, statement, page), the heading letter, the problem in one or
two sentences, and the exact replacement text (with the display or the new notation written out).
Rank findings by how much they would help the reader. No praise, no summary of the paper. End
with a line "Renamings:" followed by every manuscript-wide renaming you propose (current term ->
proposed term), or "Renamings: none".
