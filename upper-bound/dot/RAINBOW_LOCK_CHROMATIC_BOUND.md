# Rainbow-lock chromatic bound from SCC sinks and missing arcs

30 Dec 2026. Unconditional graph theorem extending [RAINBOW_LOCK_SCC.md](RAINBOW_LOCK_SCC.md). Related to degree-list rainbow constraints in [RAINBOW_LOCK_TWO_LINKS.md](RAINBOW_LOCK_TWO_LINKS.md). No size cap; this turns a local list-lock hypothesis into a genuine chromatic theorem for ANY induced subgraph.

## General theorem

Let B be a graph with a fixed rainbow proper list-coloring (distinct owner label at each vertex); every proper list-coloring is rainbow. Lists may include owner labels from other vertices and additional spare labels. On owner labels, form allowed digraph with arc u→v iff v's label allowed at u. All nonloop arcs follow actual graph edges: otherwise recolor one vertex to nonneighbor's label, duplicate. Suppose each vertex misses at most b outgoing arcs along actual graph edges, where b>=1. Let omega(B)<=k, and set d=k+b−1>=3. Then

    chi(B) <= d.

In particular **if b=1 and clique number>=3, B is colorable with its clique number**. Triangle-free induced subgraphs have chi<=3 by using k=3 if needed. This is valid for every induced subgraph (restrict owner arcs; the SCC lock consequence persists, missing-arc budget does not increase).

Proof: Suppose chi(B)>d. Choose induced vertex-(d+1)-critical F of B, hence min degree>=d. Restrict owner digraph to F. The SCC lock theorem remains valid even with extra spare labels: its proof uses only owner-label shifts, which are still available and would extend to a nonrainbow coloring of original B keeping outside baseline. For each vertex c, its internal SCC in-neighbors are a clique of size at most k−1 (add c itself to clique). Take sink strongly connected component C. No outgoing arc to F−C, so each u∈C has at least d_F(u)−b>=d−b=k−1 allowed outgoing arcs inside C. Internal incoming at most k−1 implies equality upon summing incoming/outgoing counts. Thus each u∈C has internal indegree and outdegree exactly k−1, degree_F(u)=d, and all internal incoming neighbors form a (k−1)-clique.

If an external vertex z→c is an incoming arc into C, SCC rainbow condition says z adjacent to EVERY internal in-neighbor of c. Also z adjacent c, giving K_{k+1} together with the k−1 internal neighbors, contradiction. Thus each sink SCC has **no incoming arcs either**. Finite condensation DAG cannot contain any edge (follow a path from an edge to a sink, impossible), so ALL SCCs are sinks and every vertex F has degree exactly d. Since d>=3 and clique number<=k<=d, Brooks gives chi(F)<=d, contradiction. QED.

SCC sink rigidity applies directly to any induced min-degree>=d graph even without criticality: all vertices d-regular, condensation edgeless; incoming in each SCC a (k−1)-clique. This can be independently checked using only the exact rainbow SCC theorem and Brooks.

## Application to low neighbors of a degree11 vacancy

In G minimum non-11-colorable, color G−x for root x degree11. The eleven neighbors use distinct labels. As in RAINBOW_LOCK_SCC, with exterior fixed every coloring of neighbors must remain rainbow. Every original low neighbor misses at most one outgoing arc to another neighbor (degree11 actually zero). Restrict to ANY induced subgraph B of low neighbors; its owner digraph inherits rainbow SCC and b<=1.

Therefore every induced B of low neighbors whose clique number at least3 has chi(B) equal to that clique number; triangle-free ones have chi<=3. In particular **no induced 4-critical K4-free low-neighbor graph can occur**, even with arbitrary high neighbors elsewhere. For all-low N(x), no-low-K8 gives omega(N(x))<=6, so chi<=6.

This is NOT just a local finite-order enumeration. The SCC theorem works at arbitrary size; root neighbor size 11 is just one application. General full-payment regions give many such rainbow interfaces at arbitrary order.

## Tight cut10 full-payment vertex and loose-neighbor obstruction

Let D be full-payment; v∈D has c=10 exterior neighbors. In any 11-coloring H=G−D these ten neighbors rainbow, and one label alpha missing from the cut of v. For B chosen among ordinary loose exterior neighbors of v (d_H=11, original12, exactly ONE D contact v), freeze H−B. Each L(u) contains own label; no label of another cut neighbor outside B can be allowed (duplicate with fixed exterior color). No nonneighbor owner label in B can be allowed either. Thus L(u) subset owner closed neighborhood plus possibly alpha and |L(u)|>=d_B(u). Consequently its missing outgoing arc count along B-neighbors is at most1 if alpha forbidden at u, at most2 if alpha allowed.

The set S of vertices at which alpha is allowed is a CLIQUE: two nonadjacent vertices could simultaneously recolor to alpha, duplicating v's cut color and paying D. On B−S all vertices miss<=1 arcs, so every induced subgraph of clique number>=3 is colorable with that clique number by theorem above; if clique number<=2 it is 3-colorable. In particular if B K4-free, B−S is 3-colorable and every 4-critical member contained in B must meet the single clique S (|S|<=3).

This complements FULL_PAYMENT_RAINBOW_BK_AUGMENTATION: if the loose-neighbor subgraph at v itself obstructs extension of the three high colors without using a K4, its non-3-colorability must depend on vertices allowing v's missing color, in EVERY exterior coloring. If all those vertices are absent from a proposed 4-critical member or that member lies wholly in low-neighbor owner arcs with b=1, it is ruled out without enumerating F. If S=empty and B K4-free then B itself 3-colorable, so any boosted exceptional obstruction must rely on high incidences. In general there may be such incidences or spare-allowed clique; no all-order occurrence proof yet.

## Degree-budget charge for heterogeneous omission bounds

More generally take a (d+1)-critical induced F with min degree>=d, clique<=k, and missing-outgoing budget b_u (not uniform). At any sink SCC C:

    sum_{u∈C} (d_F(u)−b_u) <= (k−1)|C|,
    hence sum_{u∈C} (b_u−(d−k+1)) >= sum_{u∈C}(d_F(u)−d).

If b_u<=d−k+1 on a whole sink, equality forces it d-regular and isolated from all allowed arcs by same clique argument. Any non-isolated sink must therefore contain at least one above-budget vertex. For the cut10 case k=d=3, b=1 except S clique, every nonisolated sink of a 4critical K4-free loose graph contains a spare-allowed vertex, and its degree excess over3 is at most |C∩S|. Since S clique and |S|<=3, this gives small local exceptional-budget structure in EVERY actual exterior coloring, independent of graph order. Isolated cubic SCCs may have edges to others with both arcs missing; do not infer those graph edges absent.

Potential next bridge: replace loose-neighbor K4-free 4critical obstruction by small spare-allowed clique or high-incidence interface, then charge across disjoint loose-neighbor groups of many cut10 internal vertices. Need force enough such vertices in an actual global region, not just local configurations.
