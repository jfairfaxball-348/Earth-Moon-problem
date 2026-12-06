# Two density tests for new selective-shadow donors

A **clean donor** is an original module with one original edge
deleted. The selective lift is as in the
[clean-tile catalogue](../2026-12-06-clean-shadow-catalogue/README.md).
Let the unedited donor have (n) vertices and (m) edges. The
bare cone of the clean donor has Euler deficit (5n-5-m).
Each nonempty selected independent group (S) consumes
[
c(S)=|N(S)|-|S|-5
]
units of that deficit, with (N(S)) the union of original
neighbours in the clean block. These are local counts; extra
contacts in the assembled graph do not remove any counted edge.

## Longer odd rims

Every (K_6ee C_r) with odd (rge7) is excluded as a clean
donor. The bare deficit is (10-2r<0) and every group costs
nonnegative deficit after any one old edge deletion.

* After deleting an edge between universals, independent rim
  groups see all six universals and at least as many rim
  neighbours as their size, by sending each chosen rim vertex
  to its successor. Other groups are universal singletons or the
  one newly independent universal pair, both with nonnegative cost.
* After deleting a universal–rim edge, a rim group of size at
  least two still sees all six universals. A rim singleton has
  degree at least seven. The new independent cross pair and
  universal singletons have nonnegative cost as well.
* After deleting a rim edge, the rim becomes a path. Mapping
  each selected vertex to its successor, except possibly the
  last endpoint, shows that the number of rim neighbours is
  at least (|S|-1). Together with the six universals this
  gives (c(S)ge0).

Combined with the clean-tile catalogue, this allows any odd
(rge5) as a leaf type in the mixed-Hajós exclusion.

## Dense donors of small independence number

Suppose an old donor has minimum degree at least eight. After
one deletion every vertex has degree at least seven, and at
most two can have degree seven. Thus every independent
singleton, pair or triple has nonnegative cost: a triple
contains at least one degree-eight vertex.

If the original independence number is at most two, all
independent groups after deletion have size at most three.
Therefore an old edge count (m>5n-5) excludes this donor.
If the original independence number is at most three, the
only possible group of size four must contain both endpoints
of the deleted edge. At most one such group is disjoint from
the others; it can refund at most one unit, since it sees at
least eight neighbours. Hence (m>5n-4) excludes that case.

The [labelled control](control13.json) has 13 vertices, 61
edges, minimum degree eight and independence number two.
All 61 one-edge deletions are checked independently in the
replay. The general argument does not claim that such a
donor is nonbiplanar before lifting.

Run `python3 verify.py` to check the labelled control and the
small odd-rim representatives of all three deletion orbits.
