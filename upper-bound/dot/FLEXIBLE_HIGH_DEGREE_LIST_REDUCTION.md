# Flexible high precoloring eliminates all tight low vacancies when high chromatic number <=4

30 Dec 2026. **New all-order alternative reduction for every 4-colorable original high graph, not merely K4 and not reducing to unknown ordinary 8critical F.** Uses UNIFORM_RESERVE_VACANCY_CHARGE min seed-edge objective. It reduces to actual degree-list Gallai obstructions on residual original-degree12 lows of degree<=4. Not yet universal upper bound. Depends on no-low-K8 Theorem16 (prior computer-assisted) for r=7. No BK needed for basic reduction itself.

## 1. Flexible high set/color optimization

Generalize reserve setup: r+p=11, r>=3. Choose any proper coloring of entire original high graph using reserved r and residual p labels (exists by minimality), and any r-colorable seed set S containing exactly those highs assigned reserved labels plus selected ordinary lows, respecting those labels. Other highs K colored from residual p labels. Optimize over ALL such assignments, allowing high vertices to move between reserved/residual classes (proper high coloring preserved). First MAXIMIZE #original low vertices in S (high membership NOT counted), then MINIMIZE e(G[S]). This differs from choosing fixed high seeds C. For any low movable unique blockers, old uniform vacancy exchange works unchanged (high membership unchanged at such swap).

Let v a TIGHT residual original low (exactly one neighbor in each of r seed colors). If a unique seed blocker h original high, and H0[K+h] p-colorable, move h to residual high labels (recolor all K+h as needed), leave other reserved vertices in their existing colors, and put v in h's vacated reserved color. This preserves proper high coloring (disjoint palettes on remaining C vs K+h), preserves seed independence, and increases assigned low count, CONTRADICTION. Thus every high blocker h of tight low must have H0[K+h] not p-colorable. In particular it sees ALL p residual high colors in any proper coloring of K (>=p original high neighbors there). This is actual high-core critical obstruction, not simply high degree in G.

If original H0 is p-colorable, ALL high blockers of tight v are impossible. More generally even if H0 not p-colorable, any high blocker must complete some (p+1)-critical subgraph within K+h (K p-colorable). This links local vacancy barriers to a critical high-only witness; previous degree-based supply didn't impose such condition.

## 2. For H0 p-colorable, simplify: seed ONLY lows, leave ALL highs precolored in p labels

This is equivalent to dropping high seeds entirely (removing high seeds never restricts low seed assignment; all highs p-colorable). Let L0=G−H0. Choose S⊆L0 inducing r-colorable graph, MAXIMUM cardinality, then MINIMIZE e(G[S]), r+p=11. All highs outside S. For any ordinary residual v, sees every seed class (else increase |S|). If exactly r S-neighbors, tight, UNIFORM_RESERVE_VACANCY_CHARGE fixed (r+1)-critical witness applies with NO high in T=S+v. Every reached low vertex all T-neighbors belong witness and d_T=d_F=r; connected F therefore all vertices reached, r-regular (r+1)-critical. Brooks (r>=3) gives F=K_(r+1). Thus every tight vertex must be supported by such a complete low reservoir. For r>=7, K_(r+1) forbidden (r=7 no-low-K8, r>=8 K9-free). Therefore **NO TIGHT RESIDUAL LOW EXISTS** with optimum S if r>=7.

Now every residual ordinary vertex v has at least r+1 neighbors in S, so residual TOTAL degree in G−S is

    d_(G−S)(v) <= d_G(v)−r−1 <= p,
    <=p−1 for original degree11.

Precolor whole H0 using p colors disjoint from S. All residual low lists at least degree in remaining low graph (because total residual degree<=p). Non-Gallai connected components and any component with a list surplus extend. Any actual bad Gallai component is all original degree12 and has d_(G−S)(v)=p for every vertex, and all its high neighbor labels distinct (no repetitions). All its low blocks clique or odd cycle. This eliminates degree-minus-one defects WITHOUT double-domination or high lowering.

For p=4 original H0 4-colorable, r=7 gives the new main reduction. Any obstruction now consists of original d12 lows with exactly8 seed neighbors (one doubled reserved class), total residual degree4, low induced components Gallai. High graph already 4-colored. Does NOT by itself color such Gallai components.

For p<=3 this also applies, independently of the earlier BK9 high3 reduction; if residual p=3, low bad comps subcubic Gallai as appropriate. For p=5 r6, tight possible only K7 reservoir; p=6 r5 K6; p=7 r4 K5; p=8 r3 K4. Thus flexible high-color choice when p>=chi(H0) eliminates HIGH-attached vacancy regions entirely, leaving only low clique reservoirs for r3..6. For p<chi(H0) use §1 critical high blockers.

## 3. Remaining low obstruction in p=4 made explicit

Let C a connected low component not 4-list-colorable under chosen high 4-coloring. All v originally degree12, d_R=4, exactly8 S-neighbors, high residual neighbors rainbow. Gallai blocks max clique size5. If C contains K5 block, its vertices saturate d_R=4, so C is precisely isolated K5 with NO H neighbor; this obstructs 4 colors no matter high coloring. All other low bad components are Gallai trees with clique blocks up to K4 or odd cycles, with vertex-specific high contact count 4−d_C(v). Standard bad-list characterization tightly constrains which high labels must be forbidden.

Because low graph L0 has maxdegree<=12 and K9-free, owner BK gives ordinary L0 11colorable. Thus there exists a 7+4 color partition on low graph with NO isolated residual K5; but our optimum maximum7-colorable subset/min e(S) may not have residual 4colorable. Do not combine two different optima without proof. New goal is find OPTIMAL-style S with no K5 residual and compatible high boundary lists, or rotate/exchange K5s and packed Gallai components via actual high-coloring masks. This looks closer to a finite-block Gallai obstruction than the unknown abstract Δ8-critical F, but unavoidability/repair still open.

Universal upper bound remains12. All original high graph size/degrees unrestricted under p-colorability; no bounded graph-order exclusions.
