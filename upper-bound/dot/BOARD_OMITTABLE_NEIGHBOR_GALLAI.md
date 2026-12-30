# Common deletion intersection imposes Gallai conditions on omittable neighbors

30 Dec 2026. Actual one-defect board K Delta<=8, v degree8 common deletion candidate, J intersection of all induced 8vertex-critical witnesses, N=N_K(v) of size8. Let W=N−J, namely neighbors of v omitted by at least one witness. This local structural consequence does not assume witnesses overlap only modestly, or their total orders bounded.

For every a in W choose witness F_a excluding a. Since v belongs to all witnesses, min degree7 implies F_a contains ALL other seven vertices of N, and d_Fa(v)=7. Every b in N−{a} that is adjacent a then has d_K(b)=8 (loses a but still needs min degree7), and d_Fa(b)=7. In particular any global degree7 neighbor of v is ANTICOMPLETE to W except potential self (no loops): if adjacent distinct omittable a, F_a retains it but loses a, impossible.

Let D_7={b in N:d_K(b)=7}. For each a in W define
    Z_a = (D_7 minus {a}) union (N_K(a) intersect N).
All vertices of Z_a as well as v have degree7 in F_a. Passing to an edge-minimal 8critical spanning subgraph of F_a cannot delete any edge incident these vertices; hence their induced graph is a Gallai forest by standard least-degree theorem. Since v is complete to Z_a, G[Z_a] must be a disjoint union of cliques (any induced P3 among Z_a yields diamond with v, not Gallai). Moreover any clique entirely in N(a)∩N has size<=5 by no-low-K8: together with a,v size6 would make K8. A clique in Z_a generally size<=6 by v+K7 forbidden. This is a structural restriction on the shared local neighborhood even if F_a arbitrary order.

If W=N (J contains no neighbor of v), every neighborhood of a in G[N] is cluster graph (disjoint union of cliques), so G[N] is diamond-free; its global degree7 positions are isolated within N. More generally every omittable vertex has cluster neighborhood in N and can only have adjacent degree8 positions there. In the biplanar completion, actual page link edges joining omittable positions to other K-neighbor positions therefore force those other positions into the degree8 support, whose exterior contacts are all rainbow by BOARD_ALL_EIGHT_VERTICES_RAINBOW.

Potential follow-up: combine the bounded local neighborhood (eight vertices, derived from board not generic graph order) and link cycles to show J contains a universally transferable original overload or a larger clique-support boundary. Need actual geometric/density contradiction; no claim W cannot be large. Universal bound remains12.
