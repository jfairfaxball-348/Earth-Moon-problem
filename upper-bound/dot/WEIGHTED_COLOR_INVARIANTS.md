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
