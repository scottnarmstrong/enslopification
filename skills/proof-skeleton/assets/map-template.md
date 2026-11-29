# MAP: the proof as it stands, and a proposed architecture

## 0. Summary [≤ 1 page]
What the proof does, in toy terms. Where its length and tangle come from. The proposed architecture in five lines.
The decisions needed from the author.

## 1. The proof as it stands

### 1.1 The proof in toy terms
The toy picture, with each source section placed on the term it supplies or the departure it handles.

### 1.2 Section map
A table: section | lines | role (toy term or departure) | principal results | cites | cited by | formalization or
audit status, if any.

### 1.3 Where the length and the tangle come from
Number each cause (C1, C2, …). For each, give the mechanism, the lines it costs, the evidence (dossier sections), and
whether the underlying difficulty is genuine. Typical causes:
- history carried as state;
- a hypothesis stated in a weaker form than its consumers need, so that they rebuild it;
- tolerances coupled that could be decoupled;
- one template proved several times;
- statements stronger than any consumer uses;
- special cases at the start of an iteration.

### 1.4 Load-bearing gaps and unstated interfaces
Steps the readers could not follow, uses stronger than the cited statement, cycles.

## 2. Proposed architecture

### 2.1 Principles
For example:
- each module supplies one toy term or handles one named departure;
- every estimate splits into a deterministic theorem plus a probability bound;
- one state and one recipe, with derived objects as functions of the state;
- each template stated once;
- spend the slack where the bookkeeping absorbs it, and say which constants must stay sharp.

### 2.2 The state and the hypothesis
The minimal state carried from step to step. The induction hypothesis as numbered clauses (H1), (H2), …, each with
its producer and its consumers. What disappears from the current state.

### 2.3 The step as one recipe
The step as a composition of named operations.

### 2.4 The step theorem, by toy term
Each principal statement of the step, placed on the toy term it supplies.

### 2.5 Toolkit
Shared lemmas, each stated once, deterministic unless noted.

### 2.6 The endgame
How the last stage gives the main theorem: a deterministic comparison under explicit hypotheses, and a probabilistic
statement that the hypotheses hold.

### 2.7 What is deleted
The mechanisms removed, with their lines.

## 3. Decisions for the author
One entry per genuine choice, written as follows.

### Qk. Title (ledger id; class)
- **Options:** (a), (b), … For each, what it costs and what it keeps: constants, tails, generality, pages, risk.
- **Recommendation**, with the reason in one line.

## 4. Next steps
The simplification search, the pilot, the statement groups to freeze.
