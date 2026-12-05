# Joining a universal clique to a series–parallel rim still gives nine colours

In a *direct clique-bank expansion*, every vertex of a rim graph is
replaced by a nonempty clique, and every rim edge becomes the complete
join of the corresponding two banks. Join a clique of size (age 1)
to this entire rim. If the rim is two-terminal series–parallel and
the resulting graph is biplanar, then the resulting graph is
nine-colourable. The argument also covers outerplanar rims and
clique sums of the same modules over an entire bank or joined pair
of banks. It does not cover partial joins or arbitrary rims.

## Every rim cycle can use the remaining (9-a) colours

A biplanar graph contains no (K_9). In particular, every adjacent
pair of rim weights (w_i,w_{i+1}) satisfies
(w_i+w_{i+1}le 8-a). The apex colours cannot be used anywhere on
the rim. A triangular rim forms a clique with the apex; an even rim
cycle uses at most (8-a) colours by alternating first and last
palettes.

For an odd rim (C_{2s+1}), palette weights have a (q)-colour
assignment exactly when adjacent sums are at most (q) and total
weight (Wle sq). Here is a short proof. Necessity follows from
cliques and a maximum stable set of size (s). For sufficiency,
allow zero weights and induct on (q). If a weight is zero, the
positive support is a union of paths and first/last palettes suffice.
Otherwise some edge has sum less than (q), since saturation of all
edges would contradict (Wle sq). Take the alternating stable set
of size (s) avoiding the two endpoints of that edge. It meets every
other edge. Subtract one from its weights, apply induction, and assign
those vertices the new colour.

Now set (q=9-a) and suppose (sge 2). Failure would require
(Wge s(9-a)+1). But the adjacent bounds give
(Wle (2s+1)(8-a)/2). Together these imply (2sle 6-a).
As (age 1), only (s=2) and (ain{1,2}) remain.

- **(a=2):** The five adjacent sums must all be six.
  The unique weights are ((3,3,3,3,3)). The graph has 17 vertices
  and 91 edges, exceeding the two-planar-layer bound (6n-12=90).
- **(a=1):** There is one adjacent sum of six and four of seven.
  Up to a cyclic relabelling, the weights are ((3,4,3,4,3)).
  Keep only the complete joins around the rim (57 edges), and the
  eight edges from the apex to the two size-four banks. Discard all
  edges inside the banks. The two selected banks are nonadjacent,
  so the resulting 18-vertex, 65-edge subgraph is triangle-free.
  Two planar layers of a triangle-free graph on 18 vertices together
  have at most (4n-8=64) edges. This contradiction is elementary and
  also supplies a short certificate for the
  [common 18-vertex identification core](../2026-12-05-one-fill/).

## From cycles to the full rim

Use the [terminal-palette interval argument](../2026-12-05-k4/README.md)
with (q=9-a) instead of nine colours. The interval induced by a path
is the set of possible intersection sizes of the terminal palettes.
For an entire two-terminal series–parallel presentation, the feasible
interval is the intersection of the intervals of all simple terminal
paths. In a series composition, the two child modules glue over one
clique. In a parallel composition, any two paths from distinct
children together form a rim cycle (or are the same direct edge).
The result above guarantees overlap compatibility for such a pair.
Hence all path intervals intersect pairwise and have a common point.
Colour the rim using this common overlap and then assign the disjoint
apex colours.

Outerplanar blocks can also be split along polygon chords, with
colourings glued over the shared pair of joined banks. The same
clique-gluing argument covers the stated clique sums.

The boundary matters: a subdivided (K_4) rim, for example, is not
included in this argument.
