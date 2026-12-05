# The two 26-vertex apex K₄-rim frontier graphs are not biplanar

The [apex K₄-rim catalogue](../2026-12-05-apex-k4/README.md)
left three geometries unresolved. This checkpoint rules out K0
and K5, the two graphs on 26 vertices with 142 edges.
Only the 24-vertex identification lead 0 remains open **in
this construction family**. No Earth–Moon witness is claimed.

| Graph | Distinct fill-pair orbits | Equal missing-pair orbits | Infeasible cases |
| --- | ---: | ---: | ---: |
| K0 | 679 | 10 | 1,368 |
| K5 | 685 | 10 | 1,380 |

## Why the fill cases are exhaustive

In a biplanar split, each planar page can be completed to a
simple triangulation on the same vertex set. Its capacity is
72 edges. The original 142 edges therefore leave two fills
across both pages. After an optional page swap the fill-count
pattern is either (0,2) or (1,1).

In the first pattern the fills are two distinct
edges. In the second pattern an unordered distinct
pair suffices because swapping pages reverses the two fills.
A repeated pair is possible in (1,1) only when the edge is
absent from the original graph: an original edge cannot be
missing from both original pages. An edge already in the
original graph can be filled on the page opposite its
original copy. There are 52,650 choices of two distinct edges
and 183 possible repeated missing edges, for 105,483
page-normalized labelled choices per graph before quotienting.

The replay checks each supplied vertex permutation against the
labelled original graph, then traverses its action on all
unordered pairs of potential fills. The orbits must be
disjoint and cover every eligible choice. Their sizes are
checked individually.

## Geometry constraints

Fix the fills and assign every original edge to one page.
Both completed pages must meet the triangulation edge
capacity. For each page, every present edge is incident with
two chosen triangular faces, every vertex has degree at least
three, and the graph contains neither (K_5) nor (K_{3,3}).
A tetrahedron cannot supply all four chosen faces inside a
larger triangulation.

At a vertex, a triangulation's neighbours must lie on a
single cyclic link. For ordinary vertices the replay computes
possible Hamiltonian cycle supports in the allowed neighbour
graph by exact subset dynamic programming, then rejects
original-edge page choices whose neighbour subsets cannot
support both links. This is a necessary condition and does
not assert that all locally viable cyclic orders are globally
compatible. The pinned instance's permitted twin
transpositions give optional lexicographic symmetry reductions.
A minimal assignment among relabellings of a true split
satisfies these restrictions.

No fill case satisfies the necessary model. The replay
never treats an incomplete solver call as a proof.

## Replay

```sh
python3 -m pip install networkx python-sat
python3 verify.py two_fill_evidence.json.gz
```

Checking all 2,748 cases can take several minutes. Use
`--only K0` or `--only K5` for one graph, and
`--from-case 0 --limit 20` for a scoped check. Use
`--no-lex` to replay without the lexicographic restrictions;
that variant may need longer per case.
