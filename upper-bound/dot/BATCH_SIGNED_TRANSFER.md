# Signed transfer through degree-list batches

29 Dec 2026, 23:42 UTC. Generalizes [SIGNED_PATH_AVALANCHE.md](SIGNED_PATH_AVALANCHE.md) and [FREE_REGION_CYCLE_COMPOSITION.md](FREE_REGION_CYCLE_COMPOSITION.md) from greedy singleton histories to actual non-Gallai batch histories, which matter when the original degree-11 set is independent. No bound on batch sizes or number of batches.

## One-defect batch order

Let D consist of an initial forced degree-11 root x, then disjoint batches B_1,...,B_m. Orient all edges between batches earlier→later. In each batch choose an internal exponent vector t_B of its graph polynomial P_B with nonzero coefficient C_B, and such that
    a(v)=#later-batch neighbors of v + t_B(v) < f_D(v)
where f_D(v)=11−d_G(v)+d_{G[D]}(v), except at x where a(x)=d_{G[D]}(x)=f_D(x). This includes a current-degree≤10 singleton (internal exponent zero), and a connected non-Gallai batch all of whose current degrees are ≤11, by degree-AT (Hladkỳ–Král–Schauz). Some degree-list extensions with surplus also give such a vector. No assertion that every choosable batch is AT.

Define internal transfer matrix
    K_B(u,w)=[X^{t_B−e_u+e_w}] P_B,     M_B=K_B/C_B.
The diagonal of M is one; off-diagonal may be zero or signed rational. For the root use a singleton dummy with C=1. Let the normalized one-unit transfer vector p be computed in batch order:
    p(x)=1,
    q_B(u)=−sum_{v in earlier batches, vu∈E} p(v),
    p(w)=sum_{u∈B} q_B(u) M_B(u,w).
Then the full graph-polynomial coefficient at a−e_x+e_w is
    p(w) * product_B C_B
(up to the fixed orientation sign). In particular any nonzero p(w) is paid by one extra available color at w. If w has actual slack, the patch reduces directly; if a previously deleted neighboring vertex or forced outside identity supplies the extra color, the whole patch can be absorbed. The entire free history can take arbitrarily many batches.

Proof: expand all cross factors; their reversed-edge subset has net transfer one from root batch to sink batch, zero elsewhere after summing exponent balances over each batch. The batch order is acyclic. Hence the selected cross edges form a single directed path of batches (possibly jumping), no cycles; every unvisited batch uses its baseline exponent and contributes C_B. On arrival u and departure w, the internal exponent target is t_B−e_u+e_w, giving K_B(u,w). The sink vertex is the last w; the root emits its unit. Summing over path/endpoint choices and normalizing yields the recurrence. The internal exponent signs/counts include all possible within-batch Eulerian subgraphs; do not replace M_B by a single chosen path.

## Even cycle batch has invertible transfer

Choose a directed even cycle C of length l≥4, with t(v)=1 at all vertices, baseline C_B=2. For u≠w the coefficient at t−e_u+e_w equals (-1)^distance along the directed cycle (the unique forward path of reversed edges). Thus with s_v=(-1)^parity of v around the cycle,
    M_B = (I + s*s^T)/2.
This is invertible: eigenvalues (l+1)/2 along s and 1/2 on its orthogonal complement. Every nonzero entry vector q yields nonzero output p, and along a constant entry profile q (all entries equal), p=q/2 since s sums to zero. No bound on the cycle length is used.

**Even wheel around isolated degree11 seed.** Suppose x has an even union-induced layer link C, all rim vertices low12, and D={x}∪C induces exactly this wheel. Force x (not a legal deletion by itself); C is a degree-list batch after x is removed. Orient spokes out of x, orient the rim as directed cycle. Here q_B(v)=−1 for every rim vertex, so normalized p(v)=−1/2 and actual coefficient target a−e_x+e_v is **−1 at EVERY rim vertex**. At x the target restoring its missing exponent is baseline coefficient2. Thus the free wheel can be paid by one extra list color at any rim vertex, not just at x. This is the same reducibility as an even wheel with one extra low-degree mark, expressed as a nonlocal transfer certificate.

If another already deleted patch touches any rim vertex of this wheel, the wheel can be absorbed (while the touching vertex remains uncolored during restoration), even though the degree11 center was isolated and ordinary singleton avalanche could not start. Conversely two disjoint free wheels joined by exactly two cross edges between rim vertices satisfy the two-bridge composition condition: each actual rim coefficient has sign − and magnitude 1, and the products add rather than cancel. On an induced cyclic interface of such rim-only contacts, every even cycle reduces. More generally all-order free-region composition works with the actual coefficient p multiplied by its common nonzero baseline factor, regardless of normalization.

## Actual unavoidability target

Agent 4's prior closure packing forces interactions or many dormant one-page closures. The even-wheel transfer now supplies nonzero boundary weights in an important dormant/isolated-low case that ordinary greedy signed paths could not reach. Need control high rim members and incompatible chords, prove enough interactions hit nonzero transfer endpoints, or charge separated one-page patches. General batch matrices can be singular/cancel; only the even-cycle invertibility above is established. No universal bound yet.
