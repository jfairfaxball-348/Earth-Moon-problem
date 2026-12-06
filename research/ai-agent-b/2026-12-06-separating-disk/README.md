# A complete exclusion of the triangulated-page mode for the critical trim

**This closes fill mode (0,3); the graph as a whole is still open.**
The exact-ten graph is the 32-vertex 177-edge
[critical trim](../2026-12-05-unique-trim-core/README.md).
A single planar page on all 32 vertices cannot already be a triangulation
in any split of this graph. In the remaining (1,2) fill mode each augmented
page must use either a bridge across the two shores below or a port diagonal.

## Why separating pages must triangulate a small disk

Let `U = {24,27,28,29,30,31}`, `S = {0,1,25,26}` and let `W`
be the remaining 22 vertices. In the original graph, U is a 6-clique,
S is a chordless 4-cycle, U and S are completely joined, and
there are no U–W edges. The four cycle edges in order are
0–1–25–26–0. Thus the small patch is precisely the join of K6 and C4.

If a completed planar page contains neither a U–W edge nor a missing
diagonal of S, deleting S separates the triangulation. In a sphere
triangulation, the vertices outside S in any one face of the embedded
induced graph on S are connected outside S: a curve between outside
vertices that avoids the embedded graph on S can be routed through
outside vertices of the triangles it encounters, since crossing any
edge not wholly in S has an outside endpoint. A forest has one
complementary face on the sphere, so the induced graph on S must contain
a cycle. The only available cycle is the original chordless four-cycle.
Its two complementary faces put all of U on one side and all of W on
the other. The page induced on U plus S therefore triangulates a disk
with outer boundary C4. This disk has 23 edges; its source graph has 43.

In the disk patch a fill can only copy an original edge, because all
nonedges of that patch are the two missing port diagonals. If a copied
edge was originally assigned to the second page, remove its original copy
from the second page. The resulting complementary graph is a planar
subgraph if the second page was planar. It is therefore enough to prove
that no four-disk formed from this local patch has planar complement.

## The finite local proof

Let v be a port. If v uses at least three red spokes to the 6-clique,
its link in the disk, starting and ending at its two boundary neighbours,
contains exactly those spoke endpoints in some order. Removing v leaves
a triangulated polygon with that path and the two incident remaining
boundary edges around the opposite port as its outer boundary. The
unseen bank vertices are now its inner vertices. All bank labels are
interchangeable. This reduces the cases to the following four fixed
label patterns.

| Red spokes at v | Inner vertices after removing v | Residual disk shapes before unavailable-edge filtering | Planar blue complements |
| ---: | ---: | ---: | ---: |
| 6 | 0 | 429 | 0 |
| 5 | 1 | 1,287 | 0 |
| 4 | 2 | 4,620 | 0 |
| 3 | 3 | 17,676 | 0 |

Zero-inner polygons are triangulated recursively at a boundary edge.
For one inner vertex, choose its cyclic boundary neighbours and triangulate
each resulting polygon sector. For two inner vertices, use the spokes
from one of them to boundary neighbours (at least two by minimum degree)
and classify the one sector containing its colleague, distinguishing
whether they are adjacent. For three inner vertices, at least six edges
run from the interior to the outer boundary: subtract the outerplanar
and interior upper bounds from the disk's Euler count. Some interior
vertex thus has at least two boundary neighbours, and the interchangeable
inner labels let us call it the centre. Place the other two in its
sectors, choose and order those adjacent to the centre along its link,
and recurse on polygons with at most two strict interior vertices.
Some sector combinations produce a repeated chord or coincident graph;
they are either discarded if short of the Euler count or deduplicated.
Testing even a relaxation containing additional graphs is safe because
no planar blue complement occurs. Rotation of the local four-cycle
makes the same conclusion hold for every port.

Thus each port uses at most two red spokes. The complementary bipartite
graph between 6 bank vertices and 4 ports uses at least 16 edges and
cannot exceed the planar bipartite bound of 16. Each port must use
exactly two red spokes. The red disk now needs 11 of the 15 bank edges,
so blue takes 4. There are 50,625 possible labelled spoke assignments,
or 132 up to bank relabelling. Exactly 9 have planar blue bipartite
subgraph. Of their 12,285 inner-edge choices, 11,505 already make blue
nonplanar. The remaining 780 all fail the red disk test: adjoining a
synthetic apex outside the proposed disk adjacent to all four ports
would produce a planar graph, but in every one of these cases it does not.

## What this excludes in the complete fill census

There are 132 bridge edges (all 6 times 22 U–W pairs) and 2 port
diagonals. Every completed page needs a fill from these 134 absent
edges. This excludes all **72,101** (0,3) orbit scopes. It rules out
**205,755** of the 213,307 (1,2) orbits, leaving **7,552** before other
screens, of which **4,871** were already excluded by the earlier
[local screen](../2026-12-06-trim-local-geometry/README.md).
Thus **2,681 scopes remain** at this checkpoint, before their exact
individual checks. The exact raw surviving (1,2) count before other
screens is `134 * (C(496,2) - C(362,2)) = 7,694,146`.
All overlap figures are for the two named, indexed screens only.

Run `python3 verify.py` with NetworkX for the complete small disk
enumeration. Use `python3 verify.py --deck path/to/deck.json`
to reproduce the fill count using the
[published orbit generator](../2026-12-05-open-trim-exchange-frontier/README.md).
The source theorem and local enumeration do not rely on SAT timeouts.
