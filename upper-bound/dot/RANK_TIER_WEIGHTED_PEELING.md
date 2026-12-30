# Weighted peeling for rank-tier permutation constraints

30 Dec 2026, 15:14 UTC. Builds on RANK_TIER_PERMUTATION_COMPATIBILITY; actual rank-prefix color assignments, arbitrary original graph size. This extends the acyclic sufficient theorem to incidence cycles with sufficiently few constraints per variable. No guarantee of occurrence in arbitrary G yet.

Let upper connected-component permutations be variables. Mixed tight Gallai components C are constraints (extendibility of actual lists). For each incident variable K let p(C,K) be any bound on probability that C remains bad when K is uniformly permuted, **uniformly over every fixed choice of all other variables**.

From exact matrix result, always p(C,K)<=1-1/q. If some vertex v in C has r>0 upper contacts in K and t>0 in other groups, then for every fixed coloring the bound is improved to

    p(C,K) <= binom(q-t,r) / binom(q,r),

since unless all r free labels avoid the t fixed labels at that v, a surplus list allows entire connected C to be colored. If duplicates are already present within either group, bad probability0 and the bound remains valid. Use the minimum of these estimates over v and the generic matrix bound.

**Weighted peeling theorem.** Suppose remaining mixed constraints can be repeatedly removed in batches: pick a variable K whose incident remaining constraints have sum p(C,K)<1, and remove all those incident constraints along with K. If process removes all constraints, there is a simultaneous satisfying assignment. Proof: solve the remaining constraints first by induction, then restore K with all other variables fixed. Union bound shows some value of K satisfies every removed incident constraint while not affecting any of the already solved constraints. This handles cyclic incidence graphs; for a subgraph of constraints with many private variables it reduces to the earlier leaf argument. Intrinsically bad single-variable constraints remain a separate obstacle.

### Tight singleton components

A singleton C={v} with d_U(v)=q that contacts at least two upper components has bad probability <=1/q under every incident variable, because r+t=q and binom(q-t,r)=1, and 1<=r<=q-1. Thus arbitrary families of singleton constraints are simultaneously repairable if the variable hypergraph is peelable by variables incident to at most q-1 remaining constraints (q=11 gives at most10). This works even with arbitrarily many incidence cycles.

### Stronger bound at the minimum integer level using the two layers

Assume the edge-maximal minimum counterexample is represented by two spanning triangulations as in the repository, and v is a singleton component of the *minimum* integer level. Its overall degree is11 and all neighbors are upper (no lower rank and no same-level neighbor). In each plane triangulation the cyclic link of v connects all its layer-neighbors in the upper graph; every layer-neighbor set thus lies in one upper connected component. If v contacts multiple upper components, there are exactly TWO, one per layer, with no neighbor shared between the two link sets. Each layer degree>=3. Consequently the split of eleven distinct upper neighbors has sizes r,11-r with 3<=r<=8, and

    p(C,K) <= 1 / binom(11,r) <= 1/165.

Thus any collection of these mixed singleton-minimum-level constraints whose two-variable multigraph is 164-degenerate (counting repeated constraints as multiplicities) can be repaired simultaneously by weighted peeling, arbitrary many variables and roots. More generally the exact reciprocal binomial weights can be summed. For several roots on precisely one pair of upper components, at most164 constraints can always be repaired by a single relative permutation regardless of initial upper colorings. No inference that the actual multigraph has the required weighted degeneracy; pure planarity of individual layers does not automatically bound this mixed incidence graph.

The argument uses the true minimum tier, because at higher tiers the layer cyclic link can pass through lower, as-yet-uncolored vertices. It also assumes singleton component so none of its layer neighbors lie at the same tier. If the entire minimum tier is independent, deleting it from a spanning triangulation leaves its remaining graph connected (replace any path through a removed vertex by a path on its all-retained cyclic link), so in that case the two upper components needed here cannot exist; intrinsic single-variable constraints then become the focus.

### Targeted verification

verify_rank_tier_compatibility.js independently computes the exact compatibility matrix by peeling Gallai blocks, then compares every permutation against an exhaustive actual list-colorability solver on targeted synthetic local block interfaces (q4 or q5). Audit: 1540 cases, 79,200 permutation checks, 1406 mixed interfaces, 95 always-bad interfaces (all unmixed), 303 partially bad; no discrepancies. This tests exact local theorem implementation, not Earth-Moon graph order or universal occurrence.

Universal bound remains12. Next objective: use actual topology of minimum-tier Gallai blocks and their upper components to constrain the weighted incidence core or eliminate intrinsic single-upper-component locks.
