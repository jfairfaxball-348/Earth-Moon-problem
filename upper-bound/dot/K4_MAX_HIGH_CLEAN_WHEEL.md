# Maximal high in four-high K4 cannot activate a clean wheel

30 Dec 2026. New nonvacuous arbitrary-order restriction using [EXACT_BOUNDARY_CLASS_BK.md](EXACT_BOUNDARY_CLASS_BK.md) and parity profiles. Conditional on owner BK9 and existing four-high maximum-degree result. No stationarity or order assumption.

Hypothetical minimum G has exactly four original highs inducing K4. Let h maximum-degree high, q=d(h)−12>=4 (main Proposition2 conditional). W any clean induced even wheel of rim length l=4..10, original center x11 and all rim12. h has k contacts to W. If k>=q+3 and nonneutral, full affine payment reduces; fully neutral k=3 only. Thus k<=q+2.

**Claim k cannot equal q+2.** Suppose it does; c=[hx∈E], p=#rim contacts, k=c+p=q+2. Aggregate 2c−p nonzero since q>=4. Tight affine growth gives full-payment D=W+h. Extend TWO parity profiles: e,o=h even/odd rim contacts; coefficient of new h respectively e−c,o−c. Exterior high graph K3. By EXACT_BOUNDARY_CLASS_BK each of three surviving highs z has aggregate profile weight equal to total profile sum. Since z adjacent h, parity equality cancels h coefficient both sides, yielding

    [zx]−#even rim contacts z = 1−l/2,
    [zx]−#odd rim contacts z  = 1−l/2.

Thus rim contacts z=l−2+2c_z, c_z=[zx]; total D contacts k_z=l−1+3c_z including h. EVERY exterior ordinary vertex with nonzero aggregate in ANY retained profile is adjacent to ALL THREE remaining highs. Call active; each has <=2 D contacts (original<=12; if greater than d−10 nonzero transfer pays).

Ordinary fully neutral u:
- If not adjacent h, parity yields e_u=o_u=c_u, so rim contacts at most twice center contacts.
- If adjacent h, neutrality gives e_u=c_u+e−c, o_u=c_u+o−c, total rim p−2c+2c_u and total k_u=1+p−2c+3c_u. But p−2c=q+2−3c>=3, hence k_u>=4. Impossible: h baseline list in D size ONE (has exactly10 exterior neighbors), before coloring u augmented size2 (any slack already pays). u available list >=k_u−1>=3; choose missing at h and pay D. Thus fully neutral ordinary avoids h.

Count all rim boundary incidences: 9l−p (nine per rim before h added). Let C_H=sum_z c_z of three highs, C_A=#active ordinary center contacts. High rim contribution exactly 3l−6+2C_H. Neutral ordinary rim contribution ≤2(11−l−c−C_H−C_A) by center contacts. Active ordinary rim incidence E_A therefore

    E_A >= 8l−p−16+2c+2C_A >= 8l−q−18+3c.

Each active ordinary has <=2 D contacts, thus n_A>=E_A/2. Each exterior high z adjacent every active ordinary, two other exterior highs, and k_z D vertices, so

    q_z+12 >= n_A+2+(l−1+3c_z),
    q_z >= n_A+l−11+3c_z >= 5l−q/2−20.

h maximal ⇒ q_z<=q, so 1.5q>=5l−20. But q+2=k<=l+1 ⇒ q<=l−1, and q>=4 ⇒ even l>=6. Both inequalities entail 3.5l<=18.5, impossible l>=6. QED.

Thus maximum high h cannot become greedily eligible upon deleting ANY clean all-low even wheel: k<=q+1. This is nonvacuous unlike q+1 private-fan saturation at such h (already impossible by incidence alone). It strengthens stationarity at largest highs and exact boundary class method works for any full affine region absorbing one high. Need generalize to grown parity-profile regions and/or force high activation in arbitrary actual counterexample. No universal bound yet.


## Effective-high strengthening before any absorption

Use the effective-high refinement of EXACT_BOUNDARY_CLASS_BK (degree<=11 can be ordinary even if originally high, current12 can be ordinary if profile weight zero). For any clean wheel W in four-high K4 hypothetical G, its parity profiles have s=1−l/2≠0. If TWO original highs each have >=q_z+1 contacts to W, both current degrees in G−W<=11, leaving at most two effective exceptions; the invariant must vanish by conditional exact class forcing, contradiction. Thus **at most ONE original high can lose q_z+1 or more degree to a given clean wheel**, even without any growth/absorption. This is an actual common-contact restriction at arbitrary graph order.

More generally if one high reduced to <=11 and a second to current12 (k_z=q_z), choose profile in two-dimensional parity space annihilating second's aggregate. If its even and odd contact counts differ, the second's two aggregate weights differ, so its kernel contains profile with nonzero total s (since total functional equal in both coordinates). Such nonzero exterior profile is forbidden by effective bipartite high graph. If parity counts equal, kernel instead consists of zero-total parity-difference profiles; still forbidden unless boundary aggregate IDENTICALLY vanishes for that difference. That latter degeneracy means EVERY outside vertex has equal even/odd rim contacts, because center coefficients cancel. Then every low vertex with rim contacts has at least2; original low11 rim-only would pay, low12 rim-only exactly2 tight, center-contact low must have exactly one even and one odd (otherwise nonneutral excess pays). This is a precise all-order residual structure rather than assume parity-difference profile survives.

This improves targeting in maximal region growth: lowering TWO original highs to residual<=11 already suffices without absorbing either; lowering one to<=11 and another to12 suffices given a profile with suitable annihilation. For arbitrary multi-profile regions the same is rank-vs-transversal refinement, with actual boundary rank rather than internal dimensions.
