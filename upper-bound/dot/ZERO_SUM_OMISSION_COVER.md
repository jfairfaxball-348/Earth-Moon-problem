# Zero-sum omission cover of full-payment regions

30 Dec 2026. Conditional on owner BK9 and Theorem16 for low-only residual. An arbitrary-order internal profile criterion beyond counting boundary rank. Uses actual rainbow property and BK apex augmentation.

Let D be a full-payment region in minimum G, H=G−D with original surviving high graph 3-colorable. Let P be its affine profile space. For p∈P, s(p)=sum_D p_v, actual boundary w_u=sum_{v~u,v∈D}p_v has every 11-color class sum s(p). Write b_v∈P* for internal evaluation rows.

Remove three seeded maximal independent sets (high classes), leaving R on ordinary lows with Δ<=9 and no K8. EVERY surviving boundary neighbor of D has current degree<=8 in R. For each v∈D put B_v=N_G(v)∩R, a set rainbow in EVERY proper 8-coloring of R. FULL_PAYMENT_RAINBOW_BK_AUGMENTATION shows |B_v|<=7 by adding an apex adjacent to any eight of them. (This uses ALL surviving boundary neighbors, even those whose aggregate row is zero.)

For any proper 8-coloring R and any one of its colors c, let M_c={v∈D : B_v has no vertex of color c}. Since each B_v is rainbow and the coloring extends H with separate three reserved labels, the actual affine invariant gives

    s = sum_{u∈R,color(u)=c} sum_{v∈D∩N(u)} b_v
      = sum_{v∉M_c} b_v,
    hence sum_{v∈M_c} b_v=0 in P*.

And every v is in at least one of the eight M_c (since |B_v|<=7). Thus **the internal profile rows must admit a cover of D by eight zero-sum subsets**, not necessarily disjoint. More specifically each vertex belongs to at least 8−|B_v| such subsets, and any simultaneous omission sets obey the same actual row identity.

If some internal vertex lies in NO zero-sum subset of internal rows, the region pays as soon as its remaining highs 3-colorable. For instance a profile having total sign positive and only one negative vertex cannot necessarily apply (its positive subsets may cancel negative); but if some row has sign/magnitude that cannot be canceled by ANY subset of the other rows this is immediately applicable, even when the active exterior is huge. In a multiprofile space use row vectors, not just individual scalar sign; a zero-sum subset must cancel simultaneously in EVERY profile.

## Joint omission obstruction

For any S⊆D, put B(S)=union_{v∈S} B_v. If |B(S)|<=9, add one apex adjacent to B(S). Degree <=9 holds, no K9 because R K8-free. BK9 yields a color absent from all B(S), so there exists a zero-sum internal row subset M containing S.

Equivalently **if no zero-sum internal row subset contains S, then |B(S)|>=10**; moreover B(S) contains all eight colors in EVERY proper 8-coloring of R. This can be checked for two or more internal high-weight locations in an arbitrarily large grown D. It is stronger than the singleton rainbow cap; it excludes excessive common boundary overlap of internally nonjointly-omittable positions.

If |B(S)|=10, for EACH u∈B(S) add an apex adjacent to B(S)−{u}; its color must occur in B(S), hence occurs there EXACTLY at u. Therefore for every u in this union there must be a zero-sum row subset M whose intersection with S is precisely S−N(u). If instead |B(S)|=11, for EACH pair u,w in B(S) we can add apex adjacent to remaining nine AND force u,w distinct by adding edge uw if necessary (degree<=8, K9-free as in BK_AUGMENTED_BOUNDARY_RANK). Then at least one of u,w occurs alone in B(S) with apex color. Thus for every pair at least one of its two induced omission patterns on S must admit a zero-sum completion. At most ONE vertex of B(S) may fail that completion test. All these tests are necessary, regardless of how many other vertices in R share apex's color.

## Clean wheel parity and retained zero-growth profile

For fixed parity p_E of clean rim length l=2m, center x weight +1, m even rims weight −1, all other original and zero-grown vertices weight0. A nonempty zero-sum subset involving any nonzero location contains x AND exactly one even rim. Hence in every 8-coloring R the colors missing at x are partitioned into disjoint nonempty omission sets, one for each even rim. In particular |B_x|<=8−m, every even rim |B_v|<=7, and ANY two even rims have union B of size>=10 (indeed their neighbor union must use all eight colors).

If for a pair of even rims B has size exactly10, no member of B adjacent to exactly one of them may be an exterior neighbor of x: force this member alone in B with an apex color. The other even rim omits the color, hence x must omit it, contradiction to adjacency. A member of B adjacent to BOTH even rims cannot also be x-neighbor in actual critical G: its p_E-aggregate would be -1 and it has >=3 D contacts, hence slack nonzero affine transfer pays at original degree<=12. Thus at the minimum union size10, B is DISJOINT from B_x. This is an actual arbitrary-size structural restriction on any parity retained through zero-weight growth absorbing an exterior high. If |B|=11, at most one member adjacent to exactly one even rim can also be x-neighbor (apply pair test to two such bad members, and force them distinct); again no common-to-both center neighbor. This excludes many near-small joint-overlap geometries without bounding order.

For both initial parity profiles simultaneously, a missing color's nonzero-weight omission set either empty or exactly {x,one even rim,one odd rim}. Thus omission colors match parity rims pairwise, with center missing at least m colors, and any two distinct even rims (or two odd rims) cannot jointly omit. This stronger statement holds provided both original parity rows retained unchanged (e.g. further absorbed vertices zero in BOTH profiles); do not assume it after nonzero growth.

Note: if profile has s<0 and only one negative internal coefficient (or s>0 and only one positive), then all same-sign active ordinary exterior vertices are among that internal vertex's <=7 residual neighbors. Adding an apex to those eliminates that sign in one residual color, contradicting nonzero s. More generally choose nine same-sign active ordinary neighbors to exclude: remaining same-sign mass still at least |s|. This combines with the per-vertex rainbow capacities and weighted profile coefficients. It is independent of profile rank.

## Open bridge

Need force a D absorbing an appropriate high set, or derive a contradiction from these simultaneous zero-sum subset covers and geometric neighborhood unions. This is a finite *local profile* condition applying to arbitrary order and arbitrary growth, not a scan of larger graph orders. In general the zero-sum cover is possible (clean wheel itself admits the requisite row subsets), so does not alone solve occurrence.
