# Connected tight Gallai regions cannot separate a critical graph

1 Jan 2027, 06:25 UK. **Universal upper bound remains 12.** Unconditional, arbitrary size, no BK or finite-order search. Directly investigate whether the exclusive separator theorem can be coupled to the actual colour constraints at every low component, not just to geometrically possible cut sets.

## 1. Universal nonseparation theorem

Let G be a vertex-critical (k+1)-chromatic graph, k>=2. Let R be any nonempty connected induced subset of vertices of degree exactly k. If G-R is nonempty, it is connected.

Proof. Suppose the components of G-R are shores X_1,...,X_t, t>=2. Choose any proper k-colouring f of G-R (exists by criticality). Independently apply an arbitrary palette permutation pi_j to the colour classes of each X_j; every tuple gives an actual proper colouring of G-R. At v in R let L(v) be the residual list of colours missing from its exterior neighbourhood.

Because d_G(v)=k, |L(v)|>=d_R(v). If strict at even one v, the connected R colours from these lists by greedy ordering toward v. This is impossible for every tuple. Hence the exterior neighbours of every v have pairwise distinct colours, for every tuple. In particular no v touches two different shores (independently align any two neighbour labels to get surplus).

The singleton R case is now immediate from connectedness of G. Assume |R|>=2. By the degree-list theorem R is a Gallai tree. (Equivalently, use the standard characterization of connected uncolourable degree-size list assignments.) For every tuple of permutations, every block B of R has an assigned palette P_B of size |B|-1 for a clique or 2 for an odd cycle, and
    L(v) = disjoint union_{B incident with v} P_B.
All block palettes are nonempty proper subsets of the k colours, since R has no K_(k+1). A K_(k+1) in R would equal G by criticality, inconsistent with t>=2.

Here is the essential simultaneous argument. Write A for the vertex/block incidence matrix of R. Its columns are linearly independent: a leaf block has a private vertex, which forces its coefficient zero in any linear dependence; strip that block and repeat on the block-cut tree (single block included). Choose any fixed real left inverse M. For each colour c define l^c_v=1_{c in L(v)}, p^c_B=1_{c in P_B}. Then uniquely
    A p^c = l^c,      p^c = M l^c.
Let d_j^c(v,pi_j)=1 iff some exterior neighbour of v in X_j receives c. Since we already established no v touches different shores,
    l^c = 1 - sum_j d_j^c(pi_j),
and thus each block/colour indicator p^c_B is an additive sum of independently variable functions of the shore permutations, taking ONLY values 0 or 1 for EVERY tuple.

A real-valued additive function of independent coordinates with range in {0,1} can have at most one nonconstant coordinate: if two vary, choose minima/maxima of those two, and there are at least three distinct sums. Global colour relabelling commutes with the unique block palettes; because a block palette is nonempty and proper, each p^c_B really varies. Thus it has exactly one active shore. By a simultaneous global relabelling sending c to c', the same shore is active for every c'. Denote this unique shore j(B). The palette P_B depends only on pi_{j(B)}. Moreover it can be permuted by ANY palette permutation by changing only that coordinate: doing it globally has this effect by uniqueness, and the other coordinates have no effect.

If two blocks meeting at a cutvertex had different owners, independently permute their two nonempty palettes to overlap in a colour. This violates disjointness of the block palettes at the cutvertex in that actual residual assignment. Since the block-cut tree is connected, EVERY block has the same owner j0. Hence every vertex list L(v) is independent of all other shore permutations.

Connected G forces every shore X_j to have a neighbour in R. For j!=j0, some v in R touches X_j and no other shore. Its exterior colour set is nonempty and proper (d_R(v)>=1); independently permuting X_j changes its list. Contradiction. QED.

This does not require G edge-critical, planarity, a high-degree bound, or a bounded number of blocks. It uses the whole independent product of actual shore-colourings, not a fixed list instance. The uniqueness of the block palette decomposition was proved explicitly to justify its dependence on the tuple.

## 2. Consequences in the arbitrary Earth–Moon counterexample

Let G be arbitrary vertex-minimal edge-maximal biplanar non-11-colourable, L its original degree-11 vertices, U its original degree-11/12 vertices. For EVERY connected induced R subset of L, G-R is connected (if nonempty). Far stronger than excluding connected all-low separators up to a fixed size or merely excluding an induced cycle separator by biplanar topology. This also applies to ANY fixed spanning edge-critical F subset of G: F remains vertex-critical by global minimality and retains every edge incident to L. Thus F-R connected for EVERY such F and R.

In particular contract each connected component of G[L] to one vertex, deleting loops and duplicate edges. The quotient of EVERY F (and of G) is 2-vertex-connected when it has at least three vertices: deleting an uncontracted vertex corresponds to deleting one original vertex, which leaves connectedness by the ordinary critical-graph non-cutvertex theorem; deleting a contracted L component corresponds to F-R, connected by Section1. Contracting the surviving connected components preserves connectedness. F and G have the same L components since all their incident original degree-11 edges are retained. This is an actual critical-support statement; no assumption that this quotient is biplanar.

In particular any separator made entirely of original degree-11 vertices must have at least two connected components in its own induced graph (even if its size is arbitrarily large). Together with the prior exclusive-cycle result, any such separating set must contain two edge-disjoint page-exclusive cycles AND be disconnected. The same nonseparation obstruction applies to a whole connected original L component containing many paired-clique roots irrespective of how many high vertices, and applies in every lifted critical support F. Thus trying to force a connected low-component separator by closing a Gallai block tree cannot work in an actual counterexample; the unavoidability proof must use either disconnected critical low separators, degree-12 slack, or non-separator recolouring interactions.

## 3. More generally: many shores require independent cycles in each page

For arbitrary separator S of edge-maximal biplanar G, let c=#components of G-S. In each completed triangulation page i, delete ALL shared edges from that page, retaining the other page for the edge-maximality argument. Distinct shores cannot occur in the same resulting face: their nonadjacent vertices could otherwise be joined while preserving the union. Now delete all edges not having both ends in S and remove vertices outside S, retaining only the page-exclusive induced graph E_i[S]. Two distinct shore components still cannot become cofacial: a dual path crossing an edge with a non-S endpoint, after shared-dual components are contracted, can only traverse faces incident to the SAME shore; a face with no shore is incident only to S-edges. Formal equivalent construction: label every shared-dual component incident to a non-S vertex by that shore, all others unset; deleting edges outside S merges only like-labelled cells. Thus each of the c shores occupies its own face of the exclusive induced S graph (possibly several faces for one shore). The graph must have cycle rank at least c-1 by Euler, including disconnected and isolated S vertices.

Let beta(S)=e(G[S])-|S|+components(G[S]) be its cycle rank. The two exclusive graphs have disjoint edges so their cycle spaces form a direct sum inside the cycle space of G[S]. Consequently
    beta(S) >= 2(c-1).
This generalizes two edge-disjoint cycles to arbitrary many shores, without requiring them to be vertex-disjoint or asserting disjoint cycles within one page. If S subset L, its induced graph is a Gallai forest, so beta(S)=sum_{clique blocks K_b} (b-1)(b-2)/2 + #odd-cycle blocks of length >=5. Every separator entirely of L therefore has this total block rank at least 2(c-1), while its induced graph must be disconnected by Section1, independently of its order. Applies to arbitrary c and S, not just the 5/6-separator examples.

## 4. Exact limitation and next global obligation

This is an unconditional all-order negation of a proposed separator-based route: one connected tight low region cannot be the separator in any actual critical counterexample. It does not force the quotient of the low components to have a cutvertex; the quotient can be large and 2-connected. It also does NOT apply unmodified to degree12 vertices, whose lists may be below internal degree, nor to arbitrary disconnected unions of L components (one component may block a colouring rather than all). The next direct target is extend the independent-shore permutation ownership argument to simultaneous disjoint tight regions using full criticality and actual shared high assignments, or exploit the 2-connected quotient to force a non-separator repair. No contradiction to the existence of an arbitrary biplanar counterexample yet. Upper bound remains 12.
