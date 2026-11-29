# The toy picture of the proof (1–2 pages)

## The quantities tracked
Two to four quantities that measure how far the current object is from the goal. Examples: an excess, a residual, a
defect density, a probability of failure. For each, give its definition in one line and its size at the start. If
the author's heuristic and the source track different quantities, give both and how they correspond; the difference
is a candidate departure.

## The step at the idealized level
The recursion or inequality chain those quantities obey from one step to the next, ignoring every complication. (If the
proof does not iterate: the governing argument, with its named inputs and its output; skip the next section.) If it
iterates, write it as displayed inequalities, and name each term: the main gain, the cost of the correction, the
quadratic error, the renewal of a smaller error.

## Why the iteration closes (if it iterates)
Which term must win, by how much per step, and which choice of parameters makes the sum converge. Name the one
inequality between exponents that everything depends on.

## The endgame
How the bounds at the last step turn into the main theorem.

## Departures from the toy
The real complications, each in one line, with where the source handles them. Examples: rare bad events, degenerate
regions, weaker bounds than the toy assumes, rough data, boundary effects, history across steps. Every module of the
architecture will either supply a term above or handle one of these.
