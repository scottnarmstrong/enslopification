# Proof note template (routes L and LS)

A proof note is written from the Lean proofs of one group of chain declarations. It is the source for one section of
the paper, so it holds the mathematics, not a description of the code. It differs from the unit outline: the outline
explains a unit of the map to a reader of the map; the note feeds a writer. The brief for each note lists the group's
chain declarations with module, height, what each needs, what needs it, and its docstring.

Brief to the writer (adapt):

> Read the PROOFS in the Lean sources, not only the statements and docstrings: docstrings inherit the paper's
> vocabulary and its errors. Write for a working specialist who has not read the paper.

Rules:
- the standard vocabulary of the field; the code's private words are translated once and then never used;
- no filler and no hedging: if the Lean proves it, state it; if not, write "not proved";
- one idea per sentence; a result is stated once, with its constants and the order of its quantifiers, before the idea
  of its proof;
- every claim carries its declaration, and only chain declarations (`used = 1`) are cited; any other is marked DEAD;
- where the Lean differs from the paper (route LS), say what the paper claims, what the Lean proves, and which is
  better for the exposition. Do not repair the paper's claim in prose.

Length: a cap from the size of the group (see `outline_budget.py`; campaign B's notes overran a 4,000-word cap at
4,400 to 6,200 words). Measure when the note lands; retry once quoting the overrun.

---

# <group id>. <title>

## 1. What is proved

Two to eight statements, bottom up (by height), each with hypotheses, quantifiers in their order, the conclusion and
its declaration.

## 2. Why the argument needs each statement

For each statement, the later result or the step of the argument that uses it.

## 3. The idea

The mechanism, in words.

## 4. The estimates, with their losses

Each estimate with its constants, and what is lost at each step (a power of a parameter, a restriction on a range).

## 5. Lean against paper

Route LS: where the Lean's statement or proof differs from the paper's, one entry each. Route L: where the docstrings
or comments disagree with the proof. Write "none found" if none.

## 6. A map of the code's vocabulary

Each nickname the group uses, translated once into the terms of the field, with a confidence label.

## 7. Open questions

What could not be settled from the Lean: roles unclear, proofs not read, statements marked (probable) or (tentative).
