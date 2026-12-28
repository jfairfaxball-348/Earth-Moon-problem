# Triangle obstruction for the small-carrier survivors

28 December 2026, 22:53 cycle. This strengthens [SMALL_CARRIER_ENUMERATION.md](SMALL_CARRIER_ENUMERATION.md) using biplanarity itself, not merely all-subset density. It is a finite exclusion of four of the eleven remaining carrier graphs, not an exclusion of the remaining overlaps or an upper-bound proof.

## Lemma (near-saturated biplanar subgraph)

Let a finite simple biplanar graph X have N≥4 vertices and 6N−12−s edges, with s∈{0,1}. Then every edge has at least 2−s common neighbours in X.

Indeed in a planar edge partition each layer has at most 3N−6 edges. Each layer therefore has at least 3N−6−s edges. For any edge xy in its layer, contract it and remove parallel edges. This produces a simple planar graph on N−1≥3 vertices, losing exactly one edge plus one for each common neighbour of x,y in that layer. If the common neighbour count is c, the bound gives 3N−6−s−1−c≤3(N−1)−6, or c≥2−s. This is a necessary condition in the full graph, with no need to find the planar layers.

## Application to support masks

For each of the 13 profiles in SMALL_CARRIER_ENUMERATION.md, the actual F*∪B has at least e(F*)+e(B)+4n edges. All inclusion-minimal supporting masks have size four, as checked by joint_support.py. For each vertex of F* retain exactly four incident B edges forming one such mask; discard any others. This reduced graph X on F*∪B is still biplanar and has exactly e(F*)+e(B)+4n edges. Its slack s is either zero or one in these profiles. Every edge within B must still have at least 2−s common neighbours in X. For an edge ij of B, if no supporting size-four mask contains BOTH i and j, there cannot be any common low neighbour of i and j in X. Hence if the edge has fewer than 2−s common neighbours within B itself the entire profile is ruled out.

The exact check [support_triangles.py](support_triangles.py) takes the primary survivor list and uses the independently enumerated support masks from joint_support.py. All four excluded edges have **zero common neighbours**, no possible low support mask containing both endpoints, and are genuine high edges. The graph6 endpoints refer to zero-based generated labels. Results:

| carrier | excluded profile | offending high edge |
|---|---|---|
| HCdcrJd | 15:7 | 0–8 |
| HQhTQjg | 15:7 | 1–8 |
| ICOccdkzG | 17:9 | 0–9 |
| ICOcbZQZO | 17:9 | 1–8 |

Only one 9-vertex carrier remains (HCdcrHd, profiles 15:7 and 15:9); only six 10-vertex carriers remain (seven profiles). The weaker-order and stronger-order regimes still differ. All survivor lists remain necessary filters, not actual graphs F*.

The next geometric condition could strengthen this by requiring enough common neighbours for **all** high edges and low-high edges in a specific support-assignment distribution, and then by requiring the incident triangles around each high vertex to form two cyclic orders (when both layers saturated). Aggregate support counts and necessary cyclic conditions may be tested before trying to represent particular 17-vertex 8-critical F graphs. A first check imposing degree≥6−s at high vertices and independence of degree-six high vertices in saturated graphs did not exclude any of the original 13 profiles; the triangle condition is stronger for this list.
