# No clean selective-shadow donor through order fourteen

The [small-donor theorem](../2026-12-06-clean-nine-donors-through13/README.md)
leaves one order-14 case: the join of a universal three-clique and a
6-vertex-critical graph H on eleven vertices with connected complement.
The argument below reduces this case to two explicit 15-vertex saturated
graphs. The accompanying exact planar-split refutations exclude both.

Write m for the edge count of H. The bare clean cone has Euler slack
29 − m, and [Kostochka–Yancey](https://arxiv.org/abs/1209.1050) gives m ≥ 29.
Only independent groups inside H can refund deficit. Two unaffected
members have distinct neighbourhoods in H, each of size at least five,
and see all three universal vertices. Their combined neighbourhood
therefore has size at least nine. The two-page bipartite edge bound
then shows a group of size s ≥ 4 refunds at most s − 4
([the refund argument](../2026-12-06-clean-k4-five-critical/README.md)).
In H with at most one edge removed there cannot be an independent
set of size six: two unaffected members would have to see the same
five outside neighbours. Thus a refund requires a group of five
and returns at most one unit. Two disjoint five-groups and the one
leftover vertex would give three colours after deletion, or at most
four on restoration of one edge, contradicting χ(H) = 6. So m ≤ 30.

## Thirty edges give no donor

If m = 30 there must be a five-vertex independent group after
deletion. If it was already independent in H, its six-vertex
complement had chromatic number at least five. That demands ten
internal edges and at least 25 additional edges incident to the
group, exceeding 30.

So the removed edge joins two group members x and y. The group
has that sole old edge, and at least 24 old incident edges by
minimum degree five. The complement needs at least four colours.
Equality in the count is forced: its six edges are a K₄ plus two
isolates, and both x and y have old degree five.

In every proper 4-colouring of the complement, each of x and y
must see all four colours. Otherwise give that endpoint a missing
colour and the other endpoint and the other three group members
a fifth colour. Since the isolates may be coloured arbitrarily,
both x and y must see all four actual K₄ vertices. They form a K₆
with those vertices, contrary to 6-vertex-criticality at order 11.

## Twenty-nine edges give two tiles

At m = 29 equality holds in the
[Kostochka–Yancey extremal theorem](https://kostochk.web.illinois.edu/docs/submit/cca18y.pdf).
A minimally edge-critical spanning factor retains all 29 edges
by the same lower bound. The only 6-Ore factor on eleven vertices
composes two K₆ copies. On the split side, the five incident edges
are partitioned 1+4 or 2+3.

Both factors have independence number two and contain two disjoint
K₅ subgraphs. If the old deletion is not within the universal
three-clique, a K₈ survives. No positive refund is possible:
original independence number two allows groups of size at most
three after one deletion. A neutral group must contain the two
deleted endpoints, so there can be at most one. It intersects the
intact K₈ in at most one vertex. The apex and that clique (using
the shadow in place of the affected vertex if needed) form a
literal K₉, impossible in two planar pages.

If the deleted edge is within the universal three-clique, the
repaired donor still has independence number two and minimum
degree eight. Every possible group therefore costs slack, of
which there is none. The two remaining graphs, after adding the
apex, are the join of H with K₄ minus one edge. They have 15
vertices, 78 edges, and no K₉.

## Exact geometric replay

Each page of a planar split would attain 39 edges, so each page
would be a triangulation. The replay uses a variable per edge for
its page, then independent triangle variables for each page. Each
selected face uses only page edges; each page edge has exactly
two selected incident triangles. This is a necessary relaxation;
it need not recognize every spherical embedding.

The checker verifies each listed nonplanar edge set by
suppressing its degree-two subdivision vertices and checking
K₅ or K₃,₃ on the remaining labelled vertices. Such a set may not
lie entirely in either page. True labelled transpositions and
page exchange optionally break symmetry: a global lexicographic
maximum of a valid split's orbit obeys every lex comparison.
The resulting ordinary CNFs are unsatisfiable, with independent
external DRAT checks. Thus there are no surviving order-14 clean
donors in this specific selective-shadow construction.

Run `python3 verify.py` to reconstruct the tiles. Install
`python-sat` and run `python3 replay.py --drat /path/to/drat-trim`
to rebuild both CNFs, solve with proof logging and verify externally.
The evidence is a construction-specific exclusion, not a general
statement about 14- or 15-vertex biplanar graphs.

The checked formula hashes and literal-cut counts are recorded in [receipt.txt](receipt.txt).
