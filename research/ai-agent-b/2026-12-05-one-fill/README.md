# One-fill geometry exclusions for three identification leads

The six [identification leads](../2026-12-05-identification-leads/) all
require ten colours. This checkpoint rules out a two-layer planar split
for leads **3, 4 and 6**. It does not rule out leads 0, 12 or 13 and does
not resolve the Earth–Moon problem.

| Input | Checked subgraph | Vertices | Edges | Fill orbits | Geometry |
| --- | --- | ---: | ---: | ---: | --- |
| Lead 3 | Whole graph | 24 | 131 | 23 | Not biplanar |
| Leads 4 and 6 | Common 9-core up to a checked relabelling | 18 | 95 | 12 | Not biplanar |

The evidence also verifies that the four untouched leads 0, 3, 12 and 13,
and the common 18-vertex core, are edge-critical for chromatic number ten.
It supplies a proper ten-colouring and a proper nine-colouring after
**each** single edge deletion in each of those five graphs (639
deletions total). In particular, deleting edges while preserving ten
colours does not bypass the geometry obstruction for leads 3, 4 or 6:
for 4 and 6, every ten-chromatic subgraph must retain the obstructing
18-vertex core.

## Why the completion test covers every split

Both checked graphs have (6n-13) edges. If a split existed its layers
would have (3n-6) and (3n-7) edges, after an optional page swap.
A planar embedding of the second layer can be augmented to a
triangulation on the same vertices by adding one edge. This edge can be
absent from the original graph, or already used by the first layer.
Both possibilities are included. Explicit graph automorphisms cover all
276 potential unordered fill pairs for lead 3 and all 153 for the core.
The replay checks these permutations directly on the labelled edge lists.

With a fill pair fixed, the Boolean model assigns the original edges to
the two pages. It then requires each triangulation edge to belong to
exactly two chosen triangular faces, requires each vertex to have degree
at least three in each completed page, and forbids facial tetrahedra,
(K_5), and (K_{3,3}) on a page. These are necessary conditions, not
a sufficient test for planarity. Every fixed-pair model is already
infeasible. The replay imposes no vertex symmetry restrictions within
a fixed-pair model.

Two positive controls replay known planar pairs, including one in which
the fill is a copy of an edge on the opposite page.

## Replay

Requires Python 3.10+, NetworkX and python-sat.

```sh
python3 -m pip install networkx python-sat
python3 verify.py evidence.json.gz
```

A solver timeout is not considered a certificate. This scoped result
concerns the labelled graphs and their certified isomorphic copies only.

Follow-on: [edge-exchange neighbourhoods of these five cores](../2026-12-05-edge-exchanges/README.md).
