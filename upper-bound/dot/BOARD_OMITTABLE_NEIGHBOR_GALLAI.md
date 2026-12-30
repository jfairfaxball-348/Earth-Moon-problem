# Common deletion intersection imposes Gallai conditions on omittable neighbors

30 Dec 2026. Actual one-defect board K Delta<=8, v degree8 common deletion candidate, J intersection of all induced 8vertex-critical witnesses, N=N_K(v) of size8. Let W=N−J, namely neighbors of v omitted by at least one witness. This local structural consequence does not assume witnesses overlap only modestly, or their total orders bounded.

For every a in W choose witness F_a excluding a. Since v belongs to all witnesses, min degree7 implies F_a contains ALL other seven vertices of N, and d_Fa(v)=7. Every b in N−{a} that is adjacent a then has d_K(b)=8 (loses a but still needs min degree7), and d_Fa(b)=7. In particular any global degree7 neighbor of v is ANTICOMPLETE to W except potential self (no loops): if adjacent distinct omittable a, F_a retains it but loses a, impossible.

Let D_7={b in N:d_K(b)=7}. For each a in W define
    Z_a = (D_7 minus {a}) union (N_K(a) intersect N).
All vertices of Z_a as well as v have degree7 in F_a. Passing to an edge-minimal 8critical spanning subgraph of F_a cannot delete any edge incident these vertices; hence their induced graph is a Gallai forest by standard least-degree theorem. Since v is complete to Z_a, G[Z_a] must be a disjoint union of cliques (any induced P3 among Z_a yields diamond with v, not Gallai). Moreover any clique entirely in N(a)∩N has size<=5 by no-low-K8: together with a,v size6 would make K8. A clique in Z_a generally size<=6 by v+K7 forbidden. This is a structural restriction on the shared local neighborhood even if F_a arbitrary order.

If W=N (J contains no neighbor of v), every neighborhood of a in G[N] is cluster graph (disjoint union of cliques), so G[N] is diamond-free; its global degree7 positions are isolated within N. More generally every omittable vertex has cluster neighborhood in N and can only have adjacent degree8 positions there. In the biplanar completion, actual page link edges joining omittable positions to other K-neighbor positions therefore force those other positions into the degree8 support, whose exterior contacts are all rainbow by BOARD_ALL_EIGHT_VERTICES_RAINBOW.

Potential follow-up: combine the bounded local neighborhood (eight vertices, derived from board not generic graph order) and link cycles to show J contains a universally transferable original overload or a larger clique-support boundary. Need actual geometric/density contradiction; no claim W cannot be large. Universal bound remains12.

## Strong common-set degree and missing-neighbor pair (independent of reachability count proof)

At ANY x∈J of global degree8, any proper7coloring of K−x has exactly six singleton neighbor colors and one doubled color. Each of the six singleton neighbors can become the sole omission by taking its color at x, so they lie in J. Thus |N_K(x)∩J|>=6. Any degree7 x∈J has its ENTIRE degree7 neighborhood in J. Therefore

    delta(K[J]) >= 6,   |J| >=7,
    every boundary vertex of J is global degree8, with <=2 outside-J neighbors.

In particular W=N_K(v)−J has size<=2 (rather than arbitrary up to8). If |W|=2, the two vertices are forced same color in EVERY proper7coloring K−v (the unique doubled pair), and are nonadjacent. If |W|=1 its color is always repeated at v (not necessarily same partner across colorings). Combining with previous local Gallai proof, no global degree7 position retained in N(v) can be adjacent either omitted position, and the common-degree7 cluster tests apply to one or two explicit exceptional vertices only.

If J has no existing S overload, all its degree8 vertices lie in {v} union saturated S-neighbors of v, so v universal to its high set (and that high set has at least6 members by BOARD_SIX_REACHABLE_HIGH_CANDIDATES). If J has ONLY degree8 vertices in this case, 7<=|J|<=9, min degree>=6: |J|7 forces K7, |J|8 is K8 minus a nonempty matching, |J|9 complement maxdegree2. This is a forced local intersection classification, not a bound on board K or on its witnesses outside J. If J also has degree7 vertices, their neighborhoods all stay in J and their induced subgraph is Gallai by least-degree theorem. Need exploit this boundary / universal-high structure to force an actual common overload or reduce the defect. No assumption all J candidates reach one another by single moves (though all actual reachable omissions belong J).
