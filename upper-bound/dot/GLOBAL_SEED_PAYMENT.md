# Global seed payment by capacitated connector interactions

29 Dec 2026, 23:49 UTC. Extends [FREE_REGION_CYCLE_COMPOSITION.md](FREE_REGION_CYCLE_COMPOSITION.md) and [BATCH_SIGNED_TRANSFER.md](BATCH_SIGNED_TRANSFER.md). Agent 4's [closure packing](../agent-4/GLOBAL_CLOSURE_PACKING.md) explicitly leaves the problem of simultaneous seed payment open. Here is a reduction capable of paying arbitrarily many anticomplete free regions through shared boundary vertices, not merely adjacent pairs.

## General interface coefficient

Take r disjoint free ordered regions D_i, with initial forced degree11 root x_i and ordinary greedy or valid AT batch deletions. Let a_i(v) be the baseline exponent profile, and p_i(v) denote the actual internal coefficient at a_i−e_{x_i}+e_v (not necessarily normalized). Thus a_i(v)≤f_i(v)−1 except the root, where a_i=f_i. Let B be a disjoint set of connector vertices: original degree ≥11, each treated as a singleton with no internal edge. Let D be union of all D_i and B. All edges of G[D] not internal to a region are *interface edges*, one recorded edge per relationship between a region/connector and another (including possible connector-connector edges). Let E be their number.

For each connector z choose an integer demand j_z≥d_G(z)−10 and ≤d_{G[D]}(z). Suppose
    E = r + sum_{z∈B} j_z.
Target exponents on D_i are a_i(v)−[v=x_i]+d_cross(v), and on connector z are d_{G[D]}(z)−j_z. The sum is e(G[D]); the targets meet the exterior-list caps. Nonnegative target is automatic if the following coefficient is nonzero.

Expand the interface graph-polynomial factors and orient each edge toward its unselected incidence. Exactly those orientations with indegree 1 at every free region and indegree j_z at every connector can contribute (degree sums in each internal polynomial). Each region contributes p_i(v) at its unique incoming edge endpoint v, each connector contributes 1; multiply by the signs from the interface edge-factor choices. A nonzero signed sum yields the 11-list extension of the entire D. No bound on r, |B|, maximum degree or region size.

## Bipartite connector theorem: matching pays arbitrarily many roots

Now suppose all regions are pairwise anticomplete and B is independent, so every interface edge runs between a region and a connector. This includes the case that the free regions interact only via shared low12/high connector vertices, not directly. Put
    w_{iz} = sum_{v∈D_i, vz∈E(G)} p_i(v).
For each connector define capacity
    cap(z)=d_{G[D]}(z)−(d_G(z)−10).
A connector with negative capacity cannot be used; zero capacity is harmless. Form the bipartite graph of nonzero w_{iz}. If each region i has a common sign on all its nonzero aggregate weights w_{iz}, and there is an assignment of each region to one connector with nonzero weight such that no connector is assigned more than cap(z) regions, then D is reducible.

Proof: fix connector counts b_z equal to their numbers of assigned regions, and choose j_z=d_{G[D]}(z)−b_z. The demands are allowed by capacity, sum j=E−r. Every contributing orientation sends exactly one edge into each free region; the other incidences at each connector give j_z. All such orientations have the same sign up to the fixed choice of edge orientation signs: orient polynomial factors from connector to region, so the number selecting the region term is sum j_z, fixed. For each assignment of regions to connectors, summing choices of the actual incoming edge to region i gives precisely the aggregate weight w_{iz}. Thus the coefficient is, up to fixed sign, the coefficient at product X_z^{b_z} of
    product_i (sum_z w_{iz} X_z).
Under the common-sign condition, all nonzero products have the same sign, so the exhibited assignment gives a nonzero coefficient. This is an all-order capacitated bipartite matching problem (Hall's criterion with cloned capacity slots or max-flow). No finite graph order enumeration. If signs differ, the same linear-polynomial coefficient formula remains exact but can cancel (e.g. (X+Y)(X−Y) with capacities one each).

## Even wheels

For a clean even wheel centered at original degree-11 x_i and with low12 rim, [BATCH_SIGNED_TRANSFER.md](BATCH_SIGNED_TRANSFER.md) gives actual p_i(x_i)=2, p_i(v)=−1 on every rim vertex. Hence
    w_{iz}=2*[z adjacent to x_i]−#rim vertices of D_i adjacent to z.
In particular connectors touching only rims give strictly negative weights, no cancellation. If the regions are individually stationary, a low12 connector outside them has at most one neighbor in each separately; but it may touch three or more different regions. Such a low12 connector with at least three neighbors across the selected regions has cap(z)≥1 and can pay a seed. A degree13 connector needs at least four contacts for positive capacity, etc. This explicitly captures the case of many disjoint free regions whose union (unlike each separately) would activate/slacken a shared higher vertex. Simple pairwise anticompleteness is no longer a barrier.

## Actual remaining unavoidability

Need force a suitable family, enough capacitated connectors and the aggregate sign condition (or a nonzero weighted coefficient without signs) in actual critical graphs. Agent 4's stationary-region packing charges duplicate contacts, but does not automatically guarantee matching slack; degree constraints can distribute contacts on many vertices with only one or two each. The general interface theorem permits connector-connector edges with signed orientation constraints, which may handle those cases. No universal occurrence or 11-color theorem is claimed.

## Aggregate density criterion without first finding a matching

In the bipartite patch/connector setting, assume **every adjacent pair (region,connector) has nonzero aggregate weight**, and each region's weights have common sign. If the total number E of original interface edges (count multiplicity) satisfies
    E ≥ r + sum_{z∈B}(d_G(z)−10),
then some nonempty induced subfamily of regions and connectors is reducible. To see this, put demand 1 on each region node, d_G(z)−10 on each connector. Take a minimal nonempty induced subfamily X with E(X)≥sum demands(X). For every Y⊆X the edges incident to Y within X are at least sum demands(Y), because its complement X−Y has strict negative edge surplus if nonempty (and trivial if empty). This is Hall's condition for an orientation with at least the prescribed indegree (match each node's demand slots to distinct incident edges). Orient extra edges into connectors if needed: equivalently choose exactly one incoming edge per region from any such orientation and direct all other interface edges toward connectors. This only increases connector indegrees. Now the preceding capacitated theorem applies to the subfamily, as sign and aggregate weights on retained pairs are unchanged when dropping whole regions and connectors. Valid for any number of degree11 roots.

Specialize to singleton independent original degree11 roots L and an independent set B among the other vertices H0=G−L. Here p=1, sign trivial, and the inequality becomes
    sum_{z∈B} (10−d_{H0}(z)) ≥ |L|.
Thus a min counterexample with independent L must have weighted independent number less than |L| in H0 for positive weights 10−d_H0. A further numerical necessary condition follows from weighted Caro–Wei (random smallest-priority independent set):
    sum_{z:d_H0(z)≤9} (10−d_H0(z))/(d_H0(z)+1) < |L|.
A root patch may also be a larger free region; then the same weights are 10−d_{G−A}(z) and the demand is the number of disjoint free regions, with the sign/nonzero conditions. This can be useful when collective forced closure substantially reduces degrees of shared exterior connectors. Not an assertion that the density condition is unavoidable.
