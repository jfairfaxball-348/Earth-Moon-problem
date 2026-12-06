# Ten remaining graph shapes in the order-26 two-switch search

The starting graph is the
[excluded exact-ten threaded wheel](../2026-12-06-threaded-wheel-26-thickness/README.md).
This checkpoint concerns **at most two deletions of original edges
and at most two insertions of originally absent edges**. Insertions
do not have to preserve a fixed ten-colouring. Zero-deletion cases
retain the original nonbiplanar graph as a subgraph, so may be
discarded for geometry.

The archive supplies 1,642 proper-nine palette vectors for various
edited graphs. For a deletion set D, a vector can be used only
when every original monochromatic edge has been removed by D.
For each usable vector, an insertion set must hit at least one
absent monochromatic edge to prevent that vector from colouring
the edited graph. Intersect these hitting requirements across
all usable vectors. With at most two insertions, choose one
edge of the smallest monochromatic set and intersect the
requirements not hit by it to exhaust the second-edge choices.
If any usable vector has no missing monochromatic edge, it
works for all insertions in that deletion case.

The standard-library verifier covers 10,153 nonempty deletion
sets and regenerates exactly 114 remaining labelled edits on
54 deletion sets. It checks 104 bijections from those edits
onto ten representative graphs. Every other edit retained
at least one proper-nine palette. This reduction does not
assert that the remaining graphs are biplanar.

The last native literal geometry pass closed seven
representatives (indices 0, 1, 3, 48, 49, 51, 80) in its own SAT
formulation. Three (82, 98, 99) timed out in that pass. Those
native geometry results are not used by the replay as independent
certificates. The exact verified output here is the palette
and isomorphism reduction to ten graphs, not a closure of
the two-switch family.

Run `python verify.py` with Python's standard library. The archive
contains each representative as deletions and insertions on the
labelled edge set in `root.json`.

A follow-up native formulation with exactly two virtual augmentation
edges closed representative 82. This is another native observation,
not a DRAT certificate for the edit family.
