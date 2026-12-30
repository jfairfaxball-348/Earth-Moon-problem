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


### Strengthening: a (k−1)-colorable deletion would force K_(k−1)

In the w_v≠0, d(v)=k case above, a (k−1)-coloring of J forces k−2 singleton-colored vertices of B and the one duplicate pair. Any two of the singleton-colored B vertices that are nonadjacent can be simultaneously recolored to the globally unused kth color in J. The new B would use only k−2 colors, contrary to the compulsory at-least-(k−1) colors in every J coloring. Thus all k−2 singleton neighbors form a clique, and with v they give a K_(k−1) in H. For k=11 this is K10, impossible in a biplanar graph. Therefore whenever H is biplanar and w is an 11-color invariant with w_v≠0, d_H(v)=11, H−v is still 11-chromatic. This excludes disappearance of the chromatic obstruction after deleting an active degree-11 vertex, without BK. (It does not prove the linear invariant itself survives.)

An analogous statement for d_H(v)=k−1: every J coloring must make B rainbow. If J is (k−1)-colorable, recolor any nonadjacent pair of B to the unused fresh label, contradicting rainbow. Thus B is a clique and H contains K_k. So an active degree-10 deletion likewise cannot become 10-colorable in a biplanar 11-color invariant carrier.

More generally, fix any proper k-coloring of H and let c=X_v. Call a singleton-colored neighbor of v free if it has no other neighbor of color c outside v. In H−v, any two nonadjacent free singleton neighbors could simultaneously be recolored c, reducing B below its required minimum (k−1 for both d(v)=k−1 and d(v)=k). Hence free singleton neighbors form a clique. With v this clique has order ≤8 in biplanar H. A nonzero invariant weight at d(v)=11 therefore forces at least two of the nine singleton neighbors of v to have another neighbor sharing v's color; at d(v)=10 it forces at least three of the ten singleton neighbors to have such a neighbor. This is an actual coloring necessary condition for arbitrary high neighbors and every coloring, not an order scan.
