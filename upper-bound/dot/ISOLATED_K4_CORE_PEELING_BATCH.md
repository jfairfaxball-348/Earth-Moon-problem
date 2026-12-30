# Simultaneous 8-core payment of isolated saturated K4s without helper privacy

30 Dec 2026 ~12:57 UTC. Conditional BK9, exact all-order sufficient mechanism extending isolated K4 batch beyond private contacts. No requirement of selecting new low helpers or independent low neighborhoods.

Assume Δ<=13, H components K4-free or isolated K4. Take global max-weight 3-colorable selected S with high weight 1+epsilon, low1, then minimize e(S). All residual degree10 vertices are degree13 saturated highs and by clique orbit theorem each is in an isolated high K4 component B with other three members selected, every member of B anticomplete to exterior S. There is exactly one saturated high per such B. Let B_1,...,B_m enumerate them. Their high vertex sets are pairwise anticomplete (because components of H), so independently choose ANY omitted member v_i of B_i and any permutation of labels on selected triple. These simultaneous swaps preserve global optimum, as no exterior selected edges. Membership of all other highs fixed. Other high components do not change residual degree since no H intercomponent edges. Low seed membership fixed.

Thus every state has the same m degree10 high positions (one per B), no others. It suffices to make each such v_i lose ONE neighbor during ordinary 8-core peeling of residual R: then 8-core maxdegree<=9 (other residual vertices already <=9), BK9 colors it8, restore peeled vertices greedily (degree<=7 at removal). Add reserved3. No necessity to make all of initial R Delta9.

## 1. Independent choice via a partial low multi-contact

Every low z touching B_i belongs R, has fixed exterior selected neighbors covering ALL three colors if z partial to B_i (not universal), in ANY simultaneous optimum state (choose permutation on B_i to make any missing member carry requested label and apply maximality). Suppose some such z has
- original degree11 and at least TWO contacts to B_i; or
- original degree12 and at least THREE contacts to B_i.
Choose omitted v_i among its B_i neighbors. z now has respectively >=1 or >=2 selected neighbors INSIDE B_i plus >=3 OUTSIDE B_i, so degree_R(z)<=7 and z adjacent v_i. It can be peeled, lowering v_i to<=9 in 8-core. This works irrespective of choices at every other saturated clique, even if z also contacts other highs.

Consequently if every saturated isolated B has such a partial low neighbor, one can pay ALL of them simultaneously. A sufficient original-graph condition is every isolated high K4 has such a low neighbor, no privacy assumption at all. This is another all-order Δ13 family excluded conditional BK9.

## 2. Universal low shared contacts can HELP

If z low universal to B_i, it always has exactly three selected B_i neighbors, so z peels whenever it has >=1 other selected neighbor for degree11, or >=2 for degree12. Other selected neighbors that are fixed suffice. Also if z contacts a second saturated clique B_j in at least two members (root11) or three (ordinary12), it receives enough other selected neighbors IN EVERY choice for B_j, hence pays B_i independently. Particularly a shared universal low neighbor between two saturated cliques always pays BOTH, instead of being a blocked helper as in seed addition. This is a different route from the private helper theorem.

## 3. Exact global product feasibility

Let S0=S−union B_i (fixed selected vertices). For each low z contacting any B_i, let
- a(z)=|N(z)∩S0| fixed;
- t_j(z)=|N(z)∩B_j| (0..4).
Under simultaneous choices v_j, its degree in residual is exactly

    d_R(z)=d_G(z)−a(z)−sum_j [ t_j(z)−1_{z adjacent v_j} ].

For EACH i require there exists a low z adjacent v_i satisfying

    a(z)+sum_j[t_j(z)−1_{z adjacent v_j}] >= d_G(z)−7.

If this finite-domain product instance is feasible, all bad degree10 vertices pay with immediately peelable neighbors, and BK9 finishes as above. Can also simulate entire d=8 core rather than require immediate neighbor; this formula is exact initial-degree sufficient criterion. No size bound on number of components or low-neighbor contacts (each individual z bounded by actual original degree). Clauses can be coordinated by Hall, local lemma, or actual high-cluster contact structures; do not assume feasible universally.

If all cliques other than one can be paid independently as in §1/2, remaining obstruction concentrates on one actual cluster, not graph size; choose all other omitted vertices to supply its needed universal contacts when allowed.

## 4. Structure of resistant clusters (not all necessarily resistant)

For a cluster not already payable by §1, every partial root touches at most1 member and every partial ordinary degree12 touches at most2 members. In minimum edge-maximal G, preceding universal-neighborhood lock geometry forces any isolated high K4 at most6 universal lows, so at least16 outside incidences are partial. If cluster resists §1, these spread across >=8 distinct low partial candidates instead of >=6. This may help PRIVATE_K4_BATCH_SEED_REPAIR or a shared-color lifting theorem, but cannot simply combine seed addition and peeling without controlling choices.

In an optimum all isolated saturation cliques anticomplete fixed selected vertices, but their low contact regions may overlap. Formula above is the correct actual simultaneous low-degree calculation. This is stronger than separately showing each cluster has some favorable seed choice. Remaining issue: force a joint satisfying product, or shared helper exchange, or combine with arbitrary high components and higher degrees. No full upper-bound proof; universal upper bound remains12.
