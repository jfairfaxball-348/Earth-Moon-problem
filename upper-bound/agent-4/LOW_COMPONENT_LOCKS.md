# Low-component locks and one-saving reduction

Continuation of MULTIVERTEX_CONTRACTION.md. Hand proof; no claim of literature novelty or improved universal bound.

Let G be minimum-order non-k-colourable biplanar, with fixed planar edge partition P,Q. Every vertex has degree at least k. Call degree-k vertices low. Let R be any nonempty connected induced subgraph consisting entirely of low vertices (not necessarily a whole low component).

## One-saving theorem
For every r in R, every nonadjacent pair x,y in N(r) outside R must have a nonbiplanar identification quotient of G-R. In particular x,y cannot be cofacial in both pages of G-R.

Proof: if the quotient is biplanar, colour it with k colours by minimality and lift. Every vertex s in R has at least d_R(s) available colours because d_G(s)=k; r has at least d_R(r)+1 since x,y have the same colour. Choose a spanning tree of R rooted at r. Colour vertices in decreasing tree depth, root last. Each nonroot has an uncoloured parent and hence at most d_R(s)-1 coloured neighbours in R; the root has a surplus colour. This extends to G, contradiction. The proof includes singleton R. It works for any quotient giving nonnegative slack at all vertices and positive slack at one vertex, even with mixed degrees.

## Consequence: monotone deletion along low components
Let C be a component of the subgraph induced by all low vertices. For every r in C, the external neighbours N(r)-C have no nonedge cofacial in both pages of G-C. This is stronger than testing G-r: deleting more vertices cannot destroy an existing cofacial insertion, and can create new ones. In particular for a pair x,y outside C, if in each page there is an x-y path with all internal vertices in C, then x,y must be adjacent whenever they share a neighbour r in C. Indeed retain the path while deleting other edges incident to C, contract its interior to obtain an insertion of xy in the corresponding page of G-C; the two page paths may overlap inside C. This gives the desired cofaciality independently on both pages.

More generally, for any connected low set R, define B_P(D) as the external neighbours in page P of a connected component D of P[R], and similarly B_Q(E). For each r in R and each such D,E, the set N_G(r) intersect B_P(D) intersect B_Q(E) induces a clique. Every pair in the intersection is cofacial on both residual pages by the connected deletion lemma. Consequently its size is at most eight (classical nonbiplanarity of K9). This does NOT assert the entire intersection B_P(D) intersect B_Q(E) is a clique: the common low neighbour is essential.

## Relation to Gallai
The degree-choosability theorem (Erdos-Rubin-Taylor / Borodin) says a connected graph is not degree-choosable exactly when all blocks are complete graphs or odd cycles. Thus each low component is a Gallai tree, since otherwise colouring G-C extends using lists of sizes at least internal degrees. In addition, the one-saving theorem above says that even these exceptional Gallai trees cannot have a geometrically admissible external neighbour merge anywhere in the component. This is a stronger necessary geometric condition than Gallai structure alone. No assertion that Gallai trees themselves are always reducible.

## Mixed-degree extension
For a connected induced R of arbitrary degrees, write t(s)=d_G(s)-k. For an independent-class quotient of G-R, let sigma(s)=|N(s)-R|-b(s), where b counts external neighbour classes. If sigma(s)>=t(s) everywhere and strictly at one vertex, then the same rooted greedy proof extends. Thus savings can be distributed across a connected mixed-degree block, and a single extra saving anywhere suffices. If equality holds everywhere and R is not a Gallai tree, degree-choosability suffices instead.

## Limits and next target
The new condition is not yet unavoidable: low components could be singletons, and external pairs might be blocked on at least one page. Euler's bound alone does not establish an admissible merge. Need a counting or topological argument forcing a common low-neighbour pair to be connected through the deleted low component on both pages (or a more general cofacial pair). No independent review or external computation performed.
