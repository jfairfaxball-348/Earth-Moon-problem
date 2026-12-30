# Degree-eleven weighted invariant elimination without an AT batch

30 Dec 2026. Extends [WEIGHTED_COLOR_INVARIANTS.md](WEIGHTED_COLOR_INVARIANTS.md) and [QUADRATIC_INVARIANT_DUAL_REPAIR.md](QUADRATIC_INVARIANT_DUAL_REPAIR.md). An arbitrary-order invariant descent step for degree k, not just degree k-1. It trades linear invariance for quadratic invariance; no claim it always yields contradiction.

Let H be k-colorable, w∈I_k(H), s=sum(w)/k. Let v have degree exactly k in H and put J=H-v, B=N_H(v). Fix distinct numeric palette labels and let S,S2 be their first and second sums. For any k-coloring of J, define

    B1=sum_{u∈B} X_u, B2=sum_{u∈B} X_u²,
    L=sS−sum_{u∈J} w_u X_u.

### Case w_v≠0

In EVERY coloring of J the neighborhood B has at least k−1 distinct colors: otherwise v has >=2 possible colors, and recoloring v would change its nonzero contribution to the invariant. Thus either B is rainbow or exactly one color a missing and one b duplicated. In the second case the unique extension gives L=w_v a. In the first B1=S,B2=S2. Hence in all colorings of J the exact quadratic invariant is

    w_v(B2−S2) = (B1−S)[w_v(B1−S)+2L].

This descends the linear invariant to an unconditional quadratic one, irrespective of whether every coloring of J extends. It directly generalizes the earlier two-hub identity (the root indicator w gives L's missing-color expression).

For every fixed palette color c let b_c be its count on B and L_c=s−sum_{u∈J: X_u=c}w_u. Then the stronger coordinate identity is

    (b_c−1)L_c = −(w_v/2)[(b_c−1)²−(b_c−1)].

Indeed if B rainbow both sides vanish; otherwise L_c=w_v at the missing color and 0 elsewhere, and b_c−1 is −1 at missing, +1 at duplicated, 0 elsewhere. Whenever B fails rainbow the entire residual weight vector is exactly w_v times the missing color indicator, not arbitrary. Therefore any forcing of two disjoint equalities or three equal independent neighbors in B in a k-coloring of J is impossible. In particular, in an induced subgraph H of a hypothetical minimum biplanar non-k-colorable graph, a drawable pair-pair quotient of J of this type contradicts a nonzero invariant at v. No need to know how the invariant arose.

### Case w_v=0

Every coloring of J with nonrainbow B extends at v, forcing L=0. Every coloring with rainbow B has B1=S. Thus

    L(B1−S)=0

in every coloring of J, for every numeric palette assignment. More strongly L_c(b_d−1)=0 for all colors c,d. If B can never be rainbow (e.g. J is (k−1)-colorable), w restricted to J is again an invariant: the usual degree-(k−1) deletion extends to this case. If J is (k−1)-colorable and w_v=0, this forces w=0. If J is (k−1)-colorable and w_v≠0, use an arbitrary (k−1)-coloring with empty class; it extends at v using the fresh color, hence s=w_v. Every vertex u∈J that is nonadjacent to v can move to the fresh color in the original extension, so w_u=0. Since the total w is k w_v, weights on B sum to (k−1)w_v. In that coloring B uses all k−1 old colors and is double at exactly one. All single-occurrence B vertices each have weight w_v, and the two duplicate weights sum w_v. This latter necessary structure may help study minimum carriers ending on a (k−1)-colorable deletion.

### Interaction with low-degree quadratic elimination

After this step, the general quadratic elimination from QUADRATIC_INVARIANT_DUAL_REPAIR applies to any vertex of current degree <=k−3, extracting coefficients as invariants. At degree k−2 a nonzero diagonal forces exactly two missing colors and gives a new linear invariant. Thus one path for carriers that resist degree-AT batches is to alternate degree-k quadratic descent with degree-(k−2) linear recovery. In k=11, each nonzero current degree-11 vertex has a compulsory two-defect rainbow lock on its neighborhood, and a nonzero degree-9 quadratic diagonal similarly has a compulsory exact two-missing lock. The central remaining issue is unavoidable geometry/degree propagation, not finite order enumeration.
