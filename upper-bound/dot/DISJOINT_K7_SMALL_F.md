# Overlapping K7s impossible in small unknown 8-critical members

29 December 2026, 01:35 UTC. **Derived structural lemma, not yet externally refereed.** Applies to an 8-critical graph F with max degree ≤8, no K8 and order ≤22, using the new finite classification through order 19 only through its small-order consequence (K8 is the only 8-critical graph maxdeg≤8 on ≤14 vertices). It is relevant to the still-open K7-containing order20 profile.

## 1. Clique components

Use the standard Kostochka/Hajnal maximum-clique intersection lemma (see King [arXiv:0911.1741](https://arxiv.org/abs/0911.1741), Section 2). For a graph with clique number ω>2(Δ+1)/3, each connected component of the intersection graph of maximum cliques has nonempty total intersection Z; |Z|+|D|≥2ω for their union D. Every vertex of Z is adjacent to all others of D, so |D|≤Δ+1. Here ω=7, Δ≤8, so any component containing distinct K7s has |D|∈{8,9}, |Z|≥14−|D|.

If |D|=9, either |Z|=6 with three independent fringe vertices, or |Z|=5 with four fringe vertices inducing a triangle-free graph of min degree≥1 (each fringe vertex is in a maximum clique, so it has a fringe neighbour). Since Z is the TOTAL intersection, the latter fringe cannot be K1,3 (its centre would belong to every maximum clique). Thus the fringe can be split into two independent pairs (all triangle-free min-degree-one graphs on four vertices except K1,3 have balanced bipartition). For any 7-colouring of F−D, the six- or five-vertex core has all seven colours available (each has degree eight within D). In the |Z|=6 case each fringe vertex has ≥5 available, so the three lists share at least one colour, and the core uses the other six. In the |Z|=5 case each fringe vertex has ≥5 available, each independent pair has ≥3 common choices, choose distinct pair colours and use the other five on the core. This extends the colouring, contradiction.

Therefore an overlapping component must be D=K8 minus one edge xy, with core Z=K6 (the total intersection of its two constituent K7s). Every core vertex has seven neighbours within D and at most one outside D; x and y each have six within D and at most two outside.

## 2. Forced common colour outside

Take any proper 7-colouring of F−D (vertex-criticality). Both fringe lists have length≥5, hence a common choice p. Give x,y colour p. The K6 core has lists of length≥6 before p removed, ≥5 after; Hall can fail only if all six have exactly the same five-set afterwards. Thus failure for EVERY common fringe choice and every exterior colouring requires that, for each exterior colouring, all six core vertices have exactly one outside neighbour and all those neighbours have the same colour c, and that c is not a common fringe choice. In particular all six core vertices have degree eight in F.

Let S be the distinct outside neighbours of core vertices. They are independent (forced same colour in every exterior 7-colouring). If |S|=1, its sole vertex has six core neighbours, so degree≤2 within F−D. It is adjacent to neither fringe vertex (otherwise K8 with the core and that fringe). Recolour it with a colour unused on its ≤2 exterior neighbours and the ≤4 exterior neighbours of the fringe pair. At most six forbidden colours, so possible. Then its chosen c is a common fringe colour and the core lists have length six after assigning c to both fringes, contradiction.

If |S|≥2, every s∈S has degree at least six in F−D: otherwise colour F−D with seven colours and recolour s to another available colour (at most five neighbours), violating forced agreement with another S vertex. Therefore each s has at most two neighbours in D. As there are exactly six core-to-S edges, |S|≥3.

## 3. Force an isolated exterior component by a small critical graph

For any distinct s,t∈S, add edge st to F−D. This graph is not 7-colourable (s,t forced same colour), has max degree≤8 (both lose at least one core edge when D is deleted, so after adding st their degrees≤8), and order≤14 since |F|≤22. It contains a vertex-8-critical subgraph, which must be K8 by Gallai's join theorem as in ORDER_15_17_EXCLUSION (Catlin has order 15, not relevant). In particular, the K8 includes the new edge st because F−D was 7-colourable. Thus s and t have in F−D a shared K6 of neighbours P_st.

Fix s∈S and distinct t,u∈S−{s}. Both P_st and P_su are 6-subsets of N_{F−D}(s) of size at most seven. If they differ, their union has size seven and a common vertex p (there are ≥5). It is adjacent to the other six union vertices (each set is a clique), and all three distinct s,t,u, giving degree≥9 in F, impossible. Hence P_st=P_su. It follows that one K6 P is adjacent to all of S. Each p∈P has ≥5+|S| neighbours in F, so |S|≤3. Therefore |S|=3; each has exactly two core neighbours and all six P neighbours and no others in F. Each p∈P has degree eight already in P∪S. Consequently P∪S is an isolated component of F−D, and no vertex of S is adjacent to x or y.

Take any 7-colouring of F−D and permute the colours on that isolated component, giving the shared S colour c a choice among all seven colours. The two fringes have together at most four exterior neighbours, none in S, so choose c absent from all these neighbours. Then both fringes can use c, and the K6 core can use the other six, contradiction.

## Conclusion

For every vertex-8-critical graph F with no K8, maxdegree8 and order≤22, **all K7 cliques are pairwise vertex-disjoint**. More generally union-nine maximum clique components are reducible at any order by the direct list-colouring step; the overlapping union-eight case forces the exterior monochromatic-set structure, and the small-order argument rules it out through order 22.

Application: in the carrier-11 order20 K7-containing case, there are at most two K7s and they must be disjoint. Any proposed second K7 arising in the complement/Hall matching obstruction must be disjoint from the chosen clique. This offers a structural route that may avoid scanning the remaining strict q=36,37 graph-generation ranges; however it does not alone show a seven-colouring when there are one or two disjoint maximum cliques. No all-order closure claimed.
