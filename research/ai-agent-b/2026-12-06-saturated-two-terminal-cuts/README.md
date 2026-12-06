# Edge-disjoint triangulations force five-connectivity

This rules out unrestricted page reassignment for the universal cone over all ten recorded 21-vertex, 99-edge roots. More generally, any simple biplanar graph at the two-page Euler edge ceiling is 5-connected whenever it has at least six vertices.

**Lemma.** In a simple triangulation on at least four vertices, if the induced subgraph on a vertex set S has no cycle, then deleting S does not disconnect the triangulation (when vertices remain).

**Proof.** Induct on the size of S. A nonempty forest has a vertex v with at most one neighbour in S. By induction, deleting S without v leaves a connected graph. In a plane triangulation the neighbours of v in cyclic order around v form a cycle: each consecutive pair is adjacent because it lies with v on a triangular face. At most one of these neighbours was deleted. The remaining neighbours still form a connected path or cycle, so every path using v can bypass it after v is deleted. This proves the lemma. ∎

**Theorem.** If a graph on n≥6 vertices has a biplanar split and 2(3n−6) edges, then it is 5-connected.

**Proof.** The split consists of two edge-disjoint spanning triangulations. If deletion of a set S of at most four vertices disconnects their union, it disconnects each triangulation. By the lemma S induces a cycle in each page, so the simple graph on S would contain two edge-disjoint cycles. This is impossible on at most four vertices: if either cycle has length four their combined edge count is at least seven, while two triangles on at most four vertices share an edge. ∎

## Consequences for a universal apex

Let the old graph have n vertices and 5n−6 edges. Its cone reaches the two-page Euler ceiling. If the old graph can be disconnected by deleting at most three vertices, deleting those vertices and the apex contradicts the theorem. In particular, partition the old vertices into X, Y and one vertex a, with both X and Y having at least two vertices. Let F be the edges between X and Y. The cone is impossible if |F|≤2, or if |F|=3 and F is not a matching. In these cases the edges in F can be covered by at most two vertices while leaving a vertex on each side: for a star use its centre, for two disjoint edges take one endpoint from each side, and for three edges with a shared endpoint take that endpoint and, if needed, an endpoint on the opposite side covering the third edge. Delete this cover and a.

In every one of the ten labelled roots here F is a star, including single edges. Thus each of the ten has a two-vertex cut, and each universal cone is excluded without any page reassignment limit. The two previously bounded nonthin roots have two-edge stars and the last nonthin root has a three-edge star.

## Replay

Run python verify.py (requires NetworkX). It checks the ten labelled old page pairs, nonisomorphism, the exact crossing edges and the explicit small old cuts. The theorem excludes each universal cone; no conclusion about arbitrary larger additions or changes to old edges is claimed.
