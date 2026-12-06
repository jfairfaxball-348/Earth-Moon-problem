# Every 20-edge tail outside a K₇ is excluded in a clean order-16 donor

The [two-deficient checkpoint](../2026-12-06-clean-twenty-edge-two-deficient/README.md)
leaves only the case of a 60-edge factor with exactly
three unit deficiencies in its 20-edge induced tail.
We close that case here. Thus **any remaining clean
one-universal order-16 donor with a K₇ must have at
least 21 edges outside every choice of that K₇**.

Delete the three deficient labels D. Each component
of the remainder must block an allowed palette tuple
on D which no other component blocks; otherwise deleting
a vertex in that component would not restore colourability.
After fixing a blocking tuple, the remaining lists meet
their degrees. As in the previous checkpoints, the
degree-list theorem makes each component a Gallai tree,
with lists given by the unions of block palettes. Recover
the original lists by adding the witness colours back
at neighbours of D. The colours on D adjacent to any
one vertex of the blocking component must be distinct
there, or that vertex would have positive list slack.

There are five remaining labels and at least two
edges, since at most 18 edges of J meet D. The replay
confirms all 563 labelled Gallai forests, covered by
19 representatives. For each, it tries every
attachment of D, each graph induced on D, and all
equivalence classes of blocking tuples under colour
permutation. It computes restoration of colourability
after every single vertex deletion directly.
Exactly 30 literal critical records survive; explicit
isomorphisms map them to two representatives.

The clean lift replay at zero slack checks 162 group
covers. 132 contain a literal K₉; the other 30 have
the supplied proper nine-colourings.

Run `python3 verify.py --out replay.json`. It reconstructs
and independently checks the literal forest catalogue,
list data, isomorphism maps and colouring witnesses
using only the standard library. Tails with at least
21 edges are not addressed here.
