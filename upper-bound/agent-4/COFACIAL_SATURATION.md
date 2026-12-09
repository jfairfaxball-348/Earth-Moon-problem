# Simultaneous cofacial saturation
9 December 2026. Hand proofs; continuation of SEPARATOR_REDUCTION.md. No novelty claim or improved universal bound.

Let G be minimum-order among non-k-colourable biplanar graphs, k>=2, and P,Q any planar edge partition. Say two distinct vertices are cofacial in a page if some embedding permits inserting their edge (for a nonedge of that page). Equivalently they share a face in some embedding, allowing disconnected components to be repositioned.

## Global saturation
Every nonedge xy of G is noncofacial in at least one page. Otherwise insert xy in both pages independently and contract it in both, suppressing duplicate edges and choosing a single owner for any duplicated edge. The result is exactly the simple quotient G/(x=y), biplanar and smaller. A k-colouring exists by minimum order and lifts to G since xy was absent. Contradiction. Quantifiers: every partition, every nonedge, at least one page forbids insertion in every embedding. No fixed rotation assumption.

Corollary: for any chosen embeddings and any face F of P and H of Q, the intersection of their boundary vertex sets induces a clique in G. Otherwise a nonedge in the intersection contradicts saturation. Since K9 is not biplanar, each such intersection has at most eight vertices. This is an all-order geometric restriction, but triangulated pages can satisfy it automatically, so it is not sufficient to rule out counterexamples.

## Local saturation after deletion
For any v of degree k, in G-v no nonadjacent pair of neighbours can be cofacial in both restricted pages. Proof: identify the pair as above in G-v, colour the smaller quotient, lift to G-v, and extend to v since at most k-1 colours occur on its neighbours. In particular let S be the neighbours of v on P. In the inherited embedding of P-v all S lie on the face opened by deleting v (if components split, use the inherited embedding). For every face H of any embedding of Q-v, S intersect V(boundary H) is a clique of G. Symmetric statement for Q-neighbours. This remains true if P and Q embeddings are independently varied.

Generalization: if deg(v)=k+t, any independent partition of N(v) into at most k-1 classes whose quotient of G-v is biplanar is forbidden. Sequential cofacial identification in both current pages is a sufficient test. Original pairwise cofaciality does not guarantee simultaneous feasibility.

## Stronger constraint using all vertices
For any nonempty independent I of G, no sequence of simultaneous cofacial identifications can identify even its first pair in G itself. This follows directly from global saturation; no extra theorem claimed. In G-v the analogous operation is useful only if enough neighbour colours are saved.

## Explicit negative control
Take G=K4, P the 4-cycle 01,12,23,30, Q the two diagonals 02,13. Global saturation is vacuous because G is complete. More informative: take any planar triangulation T with at least five vertices, and Q empty. Every nonedge of T is noncofacial in T (otherwise adding it violates Euler's edge bound), so global saturation holds even though G is 4-colourable. Thus saturation alone does not imply high chromatic number. Similarly, if both pages are triangulations, the global condition is automatic. Local deletion is potentially stronger because it opens faces.

## Next target
For degree k=11, force a nonadjacent pair among neighbours on one page to share a face in the opposite page after deletion, or force a larger independent partition saving enough colours at degree 12+. Neither is proved. Face-intersection restrictions can be used as necessary conditions in Agent 2's structural analysis or Agent 3's exact reducibility tests. No independent literature priority check or computational replay performed.
