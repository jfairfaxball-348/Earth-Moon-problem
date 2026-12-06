# A two-terminal cut obstruction for saturated cones

This rules out unrestricted page reassignment for the universal cone over all ten recorded 21-vertex, 99-edge roots. In particular, it closes the three roots that have no thin old edge: two have a two-edge cut after deleting one vertex; the third has a three-edge star cut.

## Theorem

Let the old graph have n vertices and 5n−6 edges. Partition the old vertices into X, Y and one vertex a, with both X and Y having at least two vertices. Let F denote the edges between X and Y. The cone obtained by adding a universal vertex u is not biplanar if |F|≤2, or if |F|=3 and its edges all meet the same vertex.

## Proof

Any biplanar split of the cone would consist of two spanning triangulations: the cone has exactly twice the simple planar edge limit. Write A for the page containing au and B for the page without it. Each page must use at least one edge of F, because a triangulation is 3-connected and remains connected after deleting a,u.

For either page P, restrict it to X plus a,u, and to Y plus a,u. Denote the two nonnegative planar edge deficits by d_X and d_Y (for a page on t vertices, its deficit is 3t−6 minus its edge count). The two restrictions together count every edge except the crossing edges in F, and count au twice if present. Their edge ceilings sum to the ceiling of the whole page. Consequently d_X+d_Y equals the number of crossing edges in that page minus 1 if it contains au.

On page B, if there are at most two crossing edges and one restriction is a triangulation, the other has deficit at most two. If one restriction is triangulated and the other is connected with a path from a to u, then that path has interior outside the triangulation (au is absent). Such a path is impossible: in the restriction of a planar drawing to the triangulation it would put a,u on a common face, yet they are nonadjacent. A simple planar graph on t≥4 vertices with at least 3t−8 edges is connected: a disconnected graph has at most 3t−9 edges, by the componentwise planar edge bounds. This guarantees the required path. Thus if B has at most two crossing edges, each restriction has positive deficit. It follows that B uses at least two crossing edges. With at least one on A, |F|≤2 is impossible.

If |F|=3, exactly two edges belong to B and each of its restrictions has deficit one. A simple planar graph on t≥4 vertices with 3t−7 edges is 2-connected: a cut vertex partitions it into subgraphs meeting in the cut vertex, with maximum combined edge bound 3t−8 (one part has order two) or 3t−9 (both have order at least three). Consequently each of B's restricted embeddings has a unique quadrilateral face and every other face is triangular. In either side's restriction, the interior of the other side must lie in one face incident with a and u. Indeed, adding the diagonal au to that other side's quadrilateral gives a triangulation: the face containing both terminals is necessarily the unique quadrilateral, by the path argument above. Deleting a,u from this triangulation leaves that side's interior connected. Its interior attaches to both terminals and hence is contained in the unique quadrilateral of the first side. The two terminals are opposite on each quadrilateral since au is absent. Each crossing edge must therefore join one of the two nonterminal vertices of the first quadrilateral to one of the two nonterminal vertices of the second.

If B's two crossing edges share a vertex, call it p, with other endpoints r,s. Let q denote the second nonterminal vertex on p's side. The same connected-interior property gives a p–q path lying entirely on that side and avoiding both terminals. Its interior avoids r,s. The six vertices a,u,p and q,r,s have all nine cross adjacencies of a subdivision of K₃,₃: the terminal adjacencies follow along the quadrilaterals, p–r and p–s are the two crossing edges, and p–q is supplied by that path. This contradicts planarity. Thus with three crossing edges, the two on page B have distinct endpoints at both ends. In particular, a three-edge star cannot occur. ∎

## Replay

Run python verify.py (requires NetworkX). The verifier checks the ten labelled old page pairs, the incidence of each separator, the exact crossing edges and the theorem's hypotheses. This excludes the universal cone only; no conclusion about arbitrary larger additions is claimed.
