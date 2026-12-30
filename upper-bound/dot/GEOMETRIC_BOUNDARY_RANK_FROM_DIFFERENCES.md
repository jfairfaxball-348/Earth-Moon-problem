# Biplanar cut density forces actual boundary rank from internal difference profiles

30 Dec 2026. Unconditional arbitrary-order rank lower bound. This directly addresses earlier warning that internal profile dimension may lie in zero boundary kernel. In large difference-profile groups with many exterior neighbors it CANNOT all vanish; no high graph or BK assumption.

## General bound

Let D partial/full-payment affine region in biplanar G, and S⊆D, |S|=r, with each vertex having between δ and Δ actual neighbors outside D. Suppose profile space contains all differences e_v−e_w (supported only S) for any v,w in S. Let d be dimension of ACTUAL exterior profile space (can restrict to these difference profiles for stronger interpretation). Then

    d >= ceil(((δ−4)r + 8)/(4Δ)) − 1       if r+|N_H(S)|>=3, Δ>0.

In particular for δ=Δ=9, d>=ceil((5r+8)/36)−1.

Proof: view each exterior neighborhood indicator a_v∈{0,1}^{H} as row. Differences a_v−a_w belong to exterior profile space. Span of rows a_v has dimension at most d+1 (choose a reference row), so has basis consisting of <=d+1 actual rows. All coordinates outside supports of their union are identically zero in every a_v, hence |N_H(S)|<=Δ(d+1). On other hand the bipartite subgraph between S and N_H(S) is biplanar: its two planar restrictions bipartite, so total edges<=4(r+|N_H(S)|)−8 (for >=3 vertices; if a layer disconnected same bipartite planar upper bound applies). Actual cross edges>=δr. Rearrange. QED.

Generalization to g disjoint internal groups S_i with difference profiles within each group (not across groups): choose one reference row per group; span dimension <=d+g. Union outside neighbor count <=Δ(d+g), with total r=sum sizes. Same proof yields d>=ceil(((δ−4)r+8)/(4Δ))−g. Counts all groups in one bipartite graph, no multiple charging overlapping boundary neighbors. For heterogeneous exterior upper bounds one can use actual support sizes of chosen basis rows instead.

Also, one equivalence class of vertices with IDENTICAL exterior neighbor sets of size δ cannot have size r with δr>4(r+δ)−8 (when δ>4). For δ=9 maximum r<=5, since K_{6,9} exceeds bipartite biplanar bound. This supplies elementary no-annihilation result independently of profile dimension.

## Application: opposite-parity chorded even cycle absorption

DEGREE_AT_AFFINE_BATCH_MOMENTS proved that when full-payment A absorbs an induced even cycle B of length l plus one opposite-parity chord at degree-list threshold (k_u=d_G(u)−11 contacts A) with ANY uniform nonzero contact aggregate a, all nonendpoint slack alpha give transfer half-a except one zero. Their differences give ALL profiles e_v−e_w on the l−2 nonchord-endpoint vertices. Those vertices have internal B degree2; as k_u=d_G(u)−11, after A∪B deletion their exterior degree is EXACTLY

    d_G(u)−k_u−2 = 9,

even for arbitrarily high original degrees. Consequently exterior profile rank after this batch at least

    ceil((5(l−2)+8)/36)−1.

For EVERY l>=8 this is >=1: **all boundary profiles cannot disappear at this absorption**, even if the retained total scalar becomes zero. At l=8 already six internal difference vertices, common outside set 9 would require K6,9, impossible. Rank increases without bound as length grows; no need small local profile enumeration. For a long enough chorded cycle, combine with exact boundary rank/degree budget to force contradiction even before absorbing more highs. Specifically in exterior K3 case with small incidence surplus, any actual nonzero boundary rank pays by THREE_HIGH_SMALL_SURPLUS_NO_BOUNDARY or SMALL_SURPLUS_GENERAL_HIGH_COVER. This gives unconditional preservation of active exterior profile at the chord batch, conditional terminal high-cover contradiction.

Multiple such attached cycles can retain difference-profile spaces through arbitrary later valid AT transfer (restriction to old positions preserved, new coefficients possibly nonzero). **Caution:** after later growth those old profiles may no longer be differences SUPPORTED on their original group, and original exterior degrees shrink. The rank bound applies at the specified intermediate region, or after zero-extension growth retaining supported differences with actual degree recalculated. Do not invoke it after arbitrary absorption.

Central remaining question: force such batches in a free closure (or another large difference-profile group) in actual minimal G, and retain active boundary through first annihilation/high obstruction. This is a direct nonzero/rank occurrence result where the profile shape is known, not generic finite-order exclusions. Universal upper bound remains12.
