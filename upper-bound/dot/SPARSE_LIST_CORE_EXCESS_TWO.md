# Sparse critical list cores of excess at most two

29 Dec 2026, 16:45 UTC. **All-order list lemma:** If each connected component of B has cyclomatic number at most3, equivalently e(S)<=|S|+2 for every connected subgraph S, then every row-good four palette P with total forbidden incidence s_P<=7 admits a proper B list-colouring. Unlike the pseudoforest lemma, saturation s_P8 cannot be included unconditionally.

Proof: a minimal uncolourable induced list subgraph is connected, every vertex degree at least its list size (>=2). If n vertices and e=n+k (0<=k<=2), 4n−s_P<=2e=2n+2k, so n<=4+k even for s_P8. Hence n<=6, purely finite. Two independent complete checks [bpalette_bicyclic.cpp](bpalette_bicyclic.cpp) (all labelled edge masks, canonical representative by vertex permutations, sorted four-column incidence generator, MRV) and [bpalette_bicyclic_alt.cpp](bpalette_bicyclic_alt.cpp) (edge subset recursion, reverse canonical code, prefix row profiles, direct list DFS) enumerate connected min-degree2 graphs and capacity2 column / row weight<=2 profiles with list size<=degree:
|n|k|graphs|profiles|bad|
|---|---|---:|---:|---:|
|3|0|1|7|0|
|4|0|1|6|0|
|4|1|1|39|0|
|4|2|1|182|0|
|5|1|3|26|1|
|5|2|3|310|1|
|6|2|11|136|0|
Other n,k in range have no graph. Both agree exactly; only bad profiles have s_P8. Both bad forms consist of two triangles sharing central vertex with full four-list; their two opposite pairs have complementary 2-lists (the pair on one triangle must use both of its two colours, and pair on other uses the other two, exhausting central vertex). In excess2 form there is one extra edge between the pairs. Therefore **any unsaturated row-good four palette is colourable under the stated sparse-component assumption**. A saturated P can fail only if its induced B core contains the specific pair-of-triangles obstruction (possibly plus one extra cross edge), with the specified complementary lists. No generic saturated guarantee claimed; this is an exact counterexample motivating desaturation.

Note component bound is e−v<=2, not just global average: if a component has more cycles it may create larger minimal core. Requirement e_B<=b in some prior L edge budgets is separate. Next use unsaturated palette protection to transfer target no-large-block elimination to sparse components with e_B<=b, leaving exceptional c_B13/14 or c_B0 as stated. Universal12.
