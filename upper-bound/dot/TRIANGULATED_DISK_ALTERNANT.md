# Triangulated disk / hole color alternant reduction

29 Dec 2026. Geometric application of [UNIQUE_THREE_COLOR_PATCH.md](UNIQUE_THREE_COLOR_PATCH.md). A properly 3-colored triangulated disk is uniquely 3-colorable if its triangular faces connect by edge-adjacency and cover every vertex (propagate from one face). All conclusions concern arbitrary sizes of the disk and its boundary. Related bare two-fan choosability is stronger for some special small-interior graphs (e.g. even/even fans without degree-11 bonus, [rStation papers 26 and 29](https://rstation.ai/problems/earth_moon/papers/29/v1)); this is an alternative general disk coefficient, not a claim that those results are new.

Let J be a plane graph with all bounded faces triangles and simple outer boundary, all original G-degrees of vertices in J at most 12. Suppose J is the **union-induced** graph on its vertices (or see the compatible-extra-edge variant below) and is 3-colorable. Let b_i and I_i count boundary and interior vertices in its three color classes. Let b_ij count boundary edges between colors i,j. Proper coloring of the boundary implies b_ij=b_i+b_j−b_k where k is the remaining color. With I=sum I_i, number of triangular faces is 2I+sum b_i−2. Each triangular face contains exactly one edge of each color pair; internal edges counted twice, boundary edges once. Consequently

    e_ij = (number of triangular faces+b_ij)/2
         = I+b_i+b_j−1,
    m_ij = e_ij−(n_i+n_j−1) = I_k.

The color-excess distribution is exactly the interior color-class distribution! Thus for I≤3 the three-color alternant reduces by a direct geometric formula:

* I=3: every such uniquely colored disk is degree-minus-one choosable, with **no degree-11 marks needed**.
* I=2: if one interior vertex has original degree11 and the two interior vertices have distinct colors, mark that degree11 vertex. Its class is not the common class of the two opposite color pairs, so the coefficient is nonzero. In particular two adjacent even-layer-degree interior hubs with no incompatible contacts are covered. If both interiors have same color, a degree11 mark of a different color suffices.
* I=1: any two degree11 vertices on the disk (interior or rim), regardless of color classes, suffice.
* I=0: choose three degree11 marks with color multiplicities 2,1,0.

All require that the triangle region uniquely determines the proper 3-coloring. This is automatic for an ordinary edge-connected triangulated disk, and the conclusion has no bound on rim size.

**Compatible additional contacts from the other layer:** if the disk is a spanning subgraph of G[D], and every extra edge joins two distinct forced color classes, the union graph is still uniquely 3-colorable. Each such edge increments exactly its color-pair m_ij; apply the same alternant with total M=I+#extra edges≤3. Incompatible same-color contacts destroy the proper 3-coloring and are not covered.

For a connected plane patch with q non-triangular/occupied faces (including the outer face when appropriate) and all other faces triangular, let b_i instead count occurrences of color i on the q facial boundary walks (multiplicity). The same Euler/face incidence yields m_ij=n_k−b_k+q−1, if the graph really is properly uniquely 3-colorable. This formula handles multiple holes and repeated boundary occurrences, as long as all non-designated faces are triangles. Do not apply interior formulas naively when holes or incompatible contacts are present.

The structural target is now to force a low triangle-connected uniquely colored region with the appropriate small interior/excess count despite high vertices or incompatible contacts. Triangular face propagation, not an order frontier, is a natural candidate. No universal occurrence theorem yet.
