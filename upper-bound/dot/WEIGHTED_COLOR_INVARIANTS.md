# Global weighted color-class invariants and elimination through degree-list batches

30 Dec 2026, 01:40 UTC. Converts the unpaid-region affine obstruction into an invariant of EVERY coloring of the entire remaining graph, not just an AT monomial. Extends [AFFINE_CONNECTOR_CONSTRAINTS.md](AFFINE_CONNECTOR_CONSTRAINTS.md), [AFFINE_GROWTH_AND_WEIGHTED_MACRO.md](AFFINE_GROWTH_AND_WEIGHTED_MACRO.md) and [BATCH_SIGNED_TRANSFER.md](BATCH_SIGNED_TRANSFER.md). All statements unconditional for k=11 (formulas general k). No universal proof yet.

## 1. Invariant space

For any k-colorable graph H define I_k(H) to be the vector space of real/rational weight vectors w on vertices for which EVERY proper k-coloring π has equal weighted sums of all k color classes:

    sum_{v:π(v)=c} w_v = s := (sum w)/k, for every c.

Empty classes count. This is a global property with no order bound; it is linear subspace. Two immediate facts:
* If H is (k−1)-colorable then I_k(H)=0. Choose a coloring with one unused color, forcing s=0; recolor any one vertex to the unused label, also forcing its individual weight zero.
* In EVERY proper k-coloring, a vertex of nonzero weight must see all k−1 other colors (otherwise singly recolor, changing their weighted sums). In particular d_H(v)>=k−1. Every two-color Kempe component has equal weight in its two colors, by swapping it. These give concrete restrictions on actual colorings.

In a minimum biplanar graph G not k-colorable, any original degree-k vertex x gives such an invariant on H=G−x: put weight1 on all N(x), zero elsewhere. Every proper coloring H sees all k colors on its k neighbors, hence s=1. Any general impossibility of such an invariant in a biplanar exterior would prove the upper bound.

More generally, take a free affine region D with weight p, full payment, and a necessary affine balance for any baseline lock. For ANY proper coloring of H=G−D, the residual lists on D must be exactly baseline (otherwise full payment). Thus outside neighbors of each region vertex use distinct colors (tight actual lists). The lock identity is

    sum_{v∈D} p_v sum_{c∈L(v)} e_c = 0
    ⇒ sum_{u∈H} w_u e_{π(u)} = (sum_{v∈D}p_v) sum_{c=1}^k e_c,
       w_u = sum_{v∈D adjacent u} p_v.

Hence w∈I_k(H) with s=sum p. This conclusion also applies to one-defect polynomial profiles with slack only where p=0, by the same list-subset interpolation; every nonzero-transfer vertex must have its exact available list size. Unlike arbitrary connector affine systems, no chosen coloring of H is privileged. For a clean even wheel s=2−l≠0, so its exterior necessarily has χ=11. More generally all negative aggregate / positive aggregates must balance in each Kempe component of the exterior for EVERY actual coloring, a new direct bridge to earlier rainbow and vacancy methods.

## 2. Exact low-degree elimination inside the invariant space

Let w∈I_k(H). If d_H(v)<=k−2, then w_v=0 and restricting w to H−v preserves the invariant, since every k-coloring H−v extends.

If d_H(v)=k−1, every coloring of H−v still extends. If w_v=0, simply restrict. If w_v≠0, in EVERY coloring of H−v the neighbors of v MUST be rainbow (otherwise at least two extensions with different v color would violate invariance). Thus there is exactly one available color at v, and

    e_{π(v)} = sum_{all colors} e_c − sum_{u∈N(v)}e_{π(u)}.

Substitute into the weighted invariant to obtain

    w'_u = w_u − [uv∈E] w_v    on H−v,
    s'=s−w_v.

Therefore w'∈I_k(H−v) exactly. This recovers signed one-defect singleton path recurrence directly from actual arbitrary colorings, and doesn't assume a nonzero coefficient certificate was found. The only way a nonzero invariant turns zero at such a single deletion is if it was w_v times the indicator of N[v] (the entire closed neighborhood is rainbow in every H coloring), or earlier it was zero already. The first possibility is a color-forcing substructure, not necessarily a clique.

## 3. Batch transfer with actual invariant, not merely a monomial

Let J be an induced batch in H all of whose current degrees <=k. Suppose J admits an AT exponent profile t_v<=d_J(v)−1 (e.g. a connected non-Gallai graph). Set C=[P_J]_{t} nonzero and degree |t|=e(J). Let the signed transfer matrix M(u,v)=[P_J]_{t−e_u+e_v}/C as in BATCH_SIGNED_TRANSFER. Then for every w∈I_k(H) define

    q_v = sum_{u∈J} w_u M(u,v),
    w'_z = w_z − sum_{v∈J adjacent z} q_v   on H−J,
    s' = s−sum_{v∈J} q_v.

**Claim:** w'∈I_k(H−J). Also EVERY proper coloring of H−J gives exact residual lists of size t_v+1 at every v with q_v≠0; in particular such a v has original current degree k, t_v=d_J(v)−1, and its exterior neighbors have distinct colors.

Proof. Fix any proper coloring π outside J. All J lists have size≥d_J(v), hence can choose subsets S_v size t_v+1. The batch colors from them by AT. In every extension, the numeric weighted sum within J has one fixed value (depends only on exterior and s), call it V_J. More strongly the color-vector weighted sum is fixed. For the numeric value apply the Lagrange product functional Φ on these lists, as in AFFINE_CONNECTOR_CONSTRAINTS. Since Φ(P_J)=C and every nonzero evaluation of P_J corresponds to a valid proper J coloring,

    C V_J = Φ(P_J Σ_{u∈J} w_u X_u)
          = sum_v [sum_u w_u [P_J]_{t−e_u+e_v}] * sum_{c∈S_v} c.

The last equality uses total degree |t|+1: only monomials t+e_v survive, yielding the sum of their list labels. Divide C to get V_J=Σ_v q_v Σ_{c∈S_v} c. If q_v≠0 and actual list larger than t_v+1, varying that one subset changes V_J (distinct labels), contradiction. Because actual list ≥ k−d_H(v)+d_J(v)≥d_J(v)≥t_v+1, equality of all lower bounds follows. Thus exterior neighbors of each such v have distinct colors, and its full list is the palette minus their distinct colors. Substitute into expression for V_J and the original invariant:

    Σ_{z outside} w_z e_{π(z)} + Σ_{v∈J}q_v(Σ_c e_c−Σ_{z outside adjacent v}e_{π(z)}) = s Σ_c e_c.

Here one may choose generic rationally independent labels or argue coordinatewise (identity holds for any choice of numeric labels); coefficients q_v fixed rational for rational w and matrix. Gives exactly w',s' as above, for EVERY proper H−J coloring. H−J colorable as H is. This proves claim.

For an even cycle all t=1, matrix M=(I+ss^T)/2 invertible. Thus if w_B nonzero, q_B nonzero; some rim vertex of that cycle is at original current degree k and its exterior in EVERY smaller coloring rainbow. If a single even cycle batch is all at degree ≤k−1 except vertices with w=0, the exact condition is on q not w; cancellation can make some q zero, so do not assume support identical.

This theorem allows arbitrary long alternating singleton/batch reductions, and different AT profiles from same batch give DIFFERENT transferred invariant vectors on the identical exterior. We may exploit their differences (I_k is linear) to force additional nonzero support, or derive identities when exterior becomes (k−1)-colorable (then every transferred vector must be zero).

## 4. Why this is a new global target

The actual coloring invariant substitutes for "there exists a nonzero coefficient" and brings in all proper exterior colorings, including Kempe changes, maximal independent set exchanges, and nonplanar quotient flexibilities. To close 11, one possible path is prove every biplanar 11-colorable exterior arising here has I_11=0 (not known in general; a K11 would give a nonzero invariant but forbidden by biplanarity). A weaker goal: show some batch/singleton elimination path forces a contradiction or an impossible kernel as above. If the terminal graph is 10-colorable, transferred invariant must vanish and all original boundary weights satisfy profile-specific equations. Do not claim arbitrary biplanar 11-colorable graphs have no invariant, or that every elimination ends 10-colorable. The next research is to combine profile freedom + arbitrary-size deletion and topology, not to expand the order frontier.


## 5. Quotients, weight-range obstruction, and conditional flexibility

Any identification of disjoint independent vertex groups in H to make a quotient Q preserves the invariant: each proper k-coloring of Q lifts to H, so assign each port the sum of original weights of its group, keep other weights. The total s remains EXACTLY unchanged. In particular if s≠0, ANY such quotient being (k−1)-colorable contradicts the original invariant. This needs no biplanarity of quotient if its actual coloring is otherwise proved.

More generally if an independent set I in H can be forced monochromatic in some k-coloring (e.g. by a smaller biplanar quotient or high/core technique), write R=V(H)−(I∪N(I)). The color class containing I lies in I∪R. Every invariant w,s must therefore satisfy

    w(I)+min_{A independent in H[R]} w(A) <= s
      <= w(I)+max_{A independent in H[R]} w(A).

The cruder bounds using sum of all eligible negative / positive weights suffice in many cases. Apply simultaneously to every invariant obtained by batch-profile choices or multiple affine identities. This is a new test for a jointly drawable identification even when quotient not yet (k−1)-colorable: overloading a weighted color class is itself impossible. For singleton original degree-k root w=1 on its neighbors, s=1, this recovers the standard pair-equality reduction. For signed free regions an overload needs control of compensating opposite-weight vertices; don't assume all weights positive.

**Conditional BK flexibility, arbitrary order.** If H has maximum degree<=12 and no K9, then I_11(H)=0 conditional on BK9. Indeed every family of at most THREE disjoint independent groups of such H can be made monochromatic in an 11-coloring by quotient high/port core (QUOTIENT_HIGH_CORE_BK). Let v have nonzero invariant weight. Its degree d>=10. For d=10,11,12, choose d−9 disjoint nonedges among N_H(v): a maximum matching of fewer than d−9 nonedges would leave at least d−2(d−10)=20−d>=8 unmatched vertices forming a clique, which with v is K9 or larger. Enforce equality on these at most three pairs; v then sees <=9 different colors, hence can be singly recolored, contradiction. (For d<=9 immediate.) No invariant can survive in a terminal max-12 quotient with ordinary vertices no K9 if this flexibility applies. This is stronger than 11-colorability alone, but conditional and does not handle arbitrary high H.

## 6. Higher algebraic necessary identities

For a rational invariant vector w,s and palette of distinct k-th roots of unity, sum all palette jth powers is zero for 1<=j<=k−1. Thus product P_H times each power-sum linear combination L_j=Σ_v w_v X_v^j vanishes on the full k-ary grid (improper assignments vanish via graph polynomial; proper ones via invariant). Equivalently it is in the ideal (X_v^k−1), and its highest homogeneous part is zero in the truncated quotient (X_v^k). This gives all k−1 homogeneous annihilation equations, not just linear L_1. If P_H has some bounded AT monomial, joint annihilation could yield degree/rank constraints on nonzero w. Simple Lefschetz injection for L_1 only forces degree on its support >=(k−1)|supp|/2 in the truncated ring, not yet enough versus biplanar average degree. No assertion that the full invariant subspace is always zero without extra hypotheses.


## 7. Minimal invariant carriers (an induction target rather than a coloring conjecture)

Every vertex-minimal k-chromatic graph F other than K_k has I_k(F)=0: for each vertex v choose a (k−1)-coloring of F−v and give v the one fresh color. A putative invariant forces w_v=s for EVERY v, hence |V(F)|s=ks, and n>k gives s=0. Moreover any nonadjacent pair in such a vertex-critical graph can receive the same color: color F−{u,v} with k−1 colors, assign both the fresh kth color. Thus a k-critical graph has no implicit unequal nonedges in its k-colorings. Both facts follow immediately from criticality and need no external theorem.

Consider an induced MINIMUM-order carrier H' with nonzero I_k among induced subgraphs of an unpaid exterior H. It is k-chromatic, not necessarily k-critical; every proper induced subgraph of H' has zero invariant space. Then:
* H' has minimum degree >=k−1, by restriction through degree<=k−2 vertices.
* If it has a degree-(k−1) vertex v, every nonzero invariant MUST be a scalar multiple of the indicator of N[v]: singleton transfer to H'−v gives zero by minimality, so from w'=w_u−[uv]w_v all weights have precisely that form. Thus the invariant space is 1-dimensional, every degree-(k−1) vertex has EXACTLY the same closed neighborhood N[v] (true twins), and N[v] is rainbow in every k-coloring.
* More generally for any degree-list AT batch J of current degrees<=k in H', the transfer to H'−J MUST vanish for every invariant (unless J=H', in which case empty graph trivially zero). Consequently its support is contained in J∪N(J), and for each exterior z, original w_z=Σ_{v adjacent z} q_v; the total class weight s equals Σ_{v∈J}q_v. For any two different valid batches whose closed neighborhoods are disjoint this immediately forces I_k(H')=0. Different profiles of the SAME batch give identical aggregate q weights at every exterior point and identical sums; their differences constrain w inside the batch.

This isolates a potential all-order proof by studying minimum invariant carriers, not just minimum chromatic counterexamples. It does NOT show every biplanar k-colorable graph has I_k zero: sparse implicit-clique/color-forcing gadgets might exist. For k=11 a degree10 carrier would have a forced 11-rainbow closed neighborhood; if it could be realized as a new adjacent twin insertion in a biplanar graph of order < original minimum counterexample, it would be impossible. Such insertion is NOT generally planar when the degree10 vertex has many neighbors on each page; do not assume it without a separate layer construction.
