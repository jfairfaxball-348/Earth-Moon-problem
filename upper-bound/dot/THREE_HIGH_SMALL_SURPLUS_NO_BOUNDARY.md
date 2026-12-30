# No nonzero affine boundary invariant in the small-surplus four-high case

30 Dec 2026. Conditional on owner BK9 and no-low-K8. **Global all-order exclusion of ANY full-payment region absorbing one high and retaining an actual nonzero exterior affine profile**, for four-high K4 with small high-incidence surplus. Not merely a bound depending on the size of region or high excess. Combines EXACT_BOUNDARY_CLASS_BK, BK_AUGMENTED_BOUNDARY_RANK and sign-compensation augmentation.

Let G be hypothetical minimum biplanar non-11-colorable with exactly four original highs K4, completed to triangulations with b shared edges. Let y=#degree11 roots adjacent to no high, m=total original high-to-degree12 edges, x=total extra high incidences at degree11 roots beyond their first (for roots with >=1). Then

    m+x = 12−2b+y = S.

Assume S<=21, equivalently y<=9+2b. Let D be any full-payment region containing exactly ONE original high and let w be any actual affine exterior profile. Then **w=0 identically**. In particular if any retained profile has nonzero total s, or any zero-total profile has an active boundary vertex, the region pays. D may be arbitrarily large and grown by arbitrary valid mechanisms.

## Proof

Exterior highs are triangle K3. Exact class theorem forces every high weight=s, every active ordinary vertex adjacent to ALL three highs, and ordinary total=8s. Let C be common ordinary neighborhood of those three exterior highs (all original low). Every degree11 vertex of C consumes at least2 surplus x; every degree12 vertex consumes at least3 surplus m. Thus

    2|C| + (#degree12 vertices in C) <= S.          (1)

In particular |C|<=10. Any nonzero-total profile would require >=11 active ordinary vertices by BK_AUGMENTED_BOUNDARY_RANK (three seeded maximal sets leave R on lows, active degree<=8). Hence s=0, high weights0, all nonzero weight support A ordinary in C.

Every active u must have current H-degree>=10 and <=11; it loses all three high neighbors, and nonzero I8 weight in any seeded residual R requires degree>=7 (recolor one vertex otherwise). More generally in any such R with s=0 and u active, u must have at least 10−d_R(u) NONADJACENT opposite-sign active vertices. Proof: if count <=9−d_R(u), append edges from u to all of them. Each other endpoint has degree<=8, since every active ordinary vertex lost 3 high neighbors from current<=11. Star preserves maxdegree<=9 and K9-free (a new K9 needs original K8 after deleting u). BK9 gives proper8coloring of augmented R, where u cannot share color with ANY opposite-sign vertex. Its class's weight hence has its nonzero sign, contradicts actual I8 total0. This proves opposite-sign nonneighbor bound.

If an active u has d_H(u)=10, earlier exact-class second-neighbor lemma forces all SEVEN ordinary neighbors of u to belong to C: otherwise choose a missed-high seed class containing such a neighbor and lower u residual degree to<=6. Thus d_R=7 and u requires at least 3 opposite-sign nonneighbors, which are also in C. Including u gives |C|>=1+7+3=11, contradiction. Thus every active u current d_H=11, necessarily original degree12 with exactly ONE D contact.

If such u had all EIGHT of its ordinary neighbors in C, then d_R=8 and requires at least2 opposite-sign nonneighbors in C, again |C|>=1+8+2=11. Hence every active u has some incomplete ordinary neighbor, which can be seeded in a missed-high class. u loses that neighbor as well as three highs, so d_R<=7, and nonzero weight requires exactly7. Opposite-sign nonneighbor bound now forces at least THREE opposite-sign nonneighbors for EVERY active u (the nonadjacency is actual G, and all active vertices survive every sequence). Consequently |A|>=6.

Since |C|<=10 and u lacks at least3 ordinary neighbors among C−{u}, its 8 ordinary neighbors include at least 12−|C| >=2 outside C. By EXACT_BOUNDARY_CLASS_BK's second-neighbor lemma, these incomplete neighbors all miss exactly same high and form a clique (if two could be seeded simultaneously, u would have residual degree<=6). In particular they are original low with exactly TWO exterior high contacts, so charge at least1 surplus each (degree11 contributes >=1 to x, degree12 contributes >=2 to m). Also a clique of incomplete neighbors has size at most5 (with u and the other two highs, any six form K9), hence u has at least3 ordinary neighbors IN C.

If |C|=6, A=C, sign groups exactly3 each, every active u nonadjacent to all three opposite vertices and has at most2 ordinary C-neighbors (same sign), contradict >=3. So |C|>=7. For any one active u, charge its >=12−|C| incomplete low neighbors OUTSIDE C, in addition to (1). All active originals degree12, hence at least |A| extra cost over base 2|C|:

    S >= 2|C| + |A| + (12−|C|)
      = |C|+|A|+12 >= 7+6+12=25.

Contradiction to S<=21. QED.

Note zero-total part actually shows no nonzero profile whenever |C|<=10 and S<25; nonzero-total part requires |C|<=10 since support≥11. At S>=22, C may reach11 and argument above does not automatically extend. Do not infer all profiles vanish at S<=24 without new analysis.

## Important applications

* **Every full-payment high cone with nonzero-total profile now pays under S<=21**, irrespective of q, rim length, growth size, or whether it swallowed max-degree high. In particular saturated high-hub Gallai cones with >=2 extractable components (global total r−1>0) contradict, no need all selected roots unique to h. This strengthens HIGH_HUB_GALLAI_ROOT_CONES.
* Any clean wheel or other nonzero-total affine region grown by arbitrary zero-target closure and absorbing one high pays whenever y<=9+2b, irrespective of q. This is stronger than the earlier individual per-high degree/weighted profile bounds in this surplus range.
* Even zero-total internal block differences now have IDENTICALLY ZERO boundary rows in any hypothetical full-payment equality cone. Thus any two private vertices of same Gallai block in such a cone are true twins (their profiles e_u−e_v are valid and all exterior adjacencies identical; their internal neighborhoods agree if both noncut). A leaf clique with >=5 private vertices is excluded by unconditional true-twin theorem. A leaf clique K5 with 4 private true twins also excluded in four-high case via spare palette and Theorem16. For K4 leaf with 3 private twins, if only unique h high contacts and another common degree11 cutvertex, excluded by true-twin triple lemma. This does not automatically eliminate all full-payment cones with zero boundary profiles: singleton component profiles and other structures need separate check.
* The statement is about **actual exterior boundary profile**, not internal profile rank. An equality cone whose every retained total is zero can still have nontrivial internal profile kernel, and must be handled structurally, not declared reducible just because weight map zero.

The remaining hard occurrence question is forcing a full-payment region to absorb h (or lowering a high via common-color root batches), especially when many roots high-free or the original high graph is not K4. No universal proof.
