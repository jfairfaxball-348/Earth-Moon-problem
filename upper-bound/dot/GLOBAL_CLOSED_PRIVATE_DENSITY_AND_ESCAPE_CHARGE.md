# Closed private core density and two-page charge on disjoint escapes

1 Jan 2027, 15:25 UK. **Universal bound still 12.** Direct all-order obligation: the first-return method needs enough actual exchange representatives, but a residual core might have few degree10 vertices. Instead include ALL core-closed private vertices, using critical density to force a quantitative supply, and charge owners capable of disjoint escape against the original outside region by BOTH planar pages. No BK, no bounded order.

## 1. The degree10-only restriction was unnecessary

For arbitrary globally order-minimal edge-maximal biplanar non11-colourable G, arbitrary H, choose any maximum independent I. R=G-I, U=union of ALL actual induced 11critical cores of R, W=R-U. Let K be ANY such core and write d_R(v)=d_G(v)-t(v), t(v)=|N_I(v)|>=1, z(v)=|N_R(v)-V(K)|. For each v in K,
    d_K(v)=d_G(v)-t(v)-z(v)>=10.

Call v closed in K if z(v)=0, not necessarily degree10-tight. If X is independent, all its representatives are closed in K, |Y|=|X| for Y=N_I(X), then any vertex outside R? Specifically every w in R-K is anticomplete to X. Hence the ENTIRE eligible-vertex exchange identity of GLOBAL_TIGHT_OWNER_HALL_AND_EXCHANGE applies verbatim, including gains outside K, losses inside K, returned owners. Its proof used only this closure, not d_K(x)=10. Its Hall part used I maximum, likewise no tightness needed. The earlier shared frozen-history incidence budget also applies to closed X, with |P(v)|=t(v) rather than necessarily d_G(v)-10. The basic first-return cut inequality holds for all balanced exchanges, while the per-vertex equality for a wholly tight overlap still requires actual degree10.

In particular any closed private vertex x (t=1) can be exchanged for its unique owner s without any other changes to I. It has exactly ONE old-owner neighbour across ALL later pairwise vertex-disjoint cores while frozen, regardless of whether its degree in K is10 or11. Thus original d12 with degree11 in K are just as useful as degree11 roots for this disjoint-history feature.

## 2. All-order critical density forces these closed private candidates unless genuine high excess pays

Write k=|K|, l_K=|L intersect K| for original d11 L, h_K=|H intersect K| for original d>=13, Q_K=sum_{h in H intersect K}(d_G(h)-12). Let p_K count original degree12 vertices in K with t=1 and z=0, i.e. closed private vertices of degree11 in K. Every original d11 vertex in K is closed private of degree10, since d_K>=10 and t>=1.

For original d12 in K:
* if t=1,z=0 then d_K=11;
* otherwise t+z>=2 and d_K>=10 imply d_K=10.
For high h, d_K(h)-10<=q(h)+1 where q=d_G-12. Hence the exact core surplus satisfies
    sum_{v in K}(d_K(v)-10) = p_K + sum_{h in H intersect K}(d_K(h)-10)
                              <= p_K+Q_K+h_K.

Apply the Kostochka–Yancey bound ([Ore's conjecture on color-critical graphs is almost true](https://arxiv.org/abs/1209.1173)) with critical number11. For any 11critical spanning subgraph, 2e>= (11-2/10)k - 11(11-3)/10 = (54/5)k - 44/5. The same lower bound holds in induced K. Thus
    **p_K >= (4/5)k - 44/5 - Q_K - h_K.**

There are therefore at least
    c_K = l_K+p_K >= l_K + (4/5)k - 44/5 - Q_K - h_K
actual closed private candidates from original degree11 or12 in EVERY such K. This is an all-order necessity, not a guess that many degree10 vertices occur. It may be negative if high excess pays; explicitly record that alternative. Original d12 closed representatives contribute to the critical-density surplus without requiring high degree. The preceding method had omitted precisely these candidates.

Let C be the UNION of all these candidates from all cores in the same R; x belongs C iff it is such a closed private vertex in at least one actual K. For each private owner s, let P_s be its FULL private set in R. By maximum independent cardinality, P_s clique (standard observation, also used in [rStation paper59, section3](https://rstation.ai/problems/earth_moon/papers/59)). If any x in C has owner s and is closed in K, then every other member of P_s is adjacent x, hence belongs to K; thus the entire P_s subset K subset U. In particular no private W neighbour at that owner, and the same owner cannot have candidates in distinct vertex-disjoint old cores.

## 3. A simultaneous two-page capacity charges ALL owners that can permit disjoint replacement

Call an owner s of any x in C unsafe for the disjoint-return step if d_W(s)>=10, and safe otherwise. For ANY closed private x whose owner s is safe, singleton exchange I'=I-s+x prevents every replacement 11critical core disjoint from the ENTIRE U. Reason: a disjoint core is contained in W+s, and W is 10-colourable; s has <=9 W neighbours, so any 10-colouring of W extends to s. This is an actual guarantee about disjoint escape, not the whole re-colouring. Safe owners may be few; count them globally now.

Let S be the distinct unsafe owners of candidates C, C_bad candidates owned by S. I is independent, so N(s) partitioned between U and W. Since d_W(s)>=10 and d_G(s)=12+q(s) or11,
    |C intersect P_s| <= d_U(s) <= d_G(s)-10.
In particular unsafe original d11 can own at most ONE such candidate, unsafe d12 at most TWO, original high at most q(s)+2.

The bipartite graph of all S-W contacts in the TWO original planar pages has at most 4(|S|+|W|)-8 edges if S nonempty (the degree condition implies |W|>=10, hence valid planar bipartite edge bound in each page, shared edges only make upper bound looser). Therefore
    10|S| <= e(S,W) <= 4(|S|+|W|)-8,
    6|S| <= 4|W|-8.
Summing actual candidate ownership, no duplicate charge even if many cores overlap, gives
    |C_bad| <= 2|S|-|S intersect L|+Q_S
              <= (4/3)|W|-8/3-|S intersect L|+Q_S  if S nonempty.
In all cases (including S empty),
    **|C_bad| <= (4/3)|W| + Q_I.**

This is one global resource budget on ALL low-degree closed private candidates whose owners can allow a disjoint-to-U replacement; not separate counts for each core or exterior colouring. In fact every S-W neighbour is multi-owned (no private W neighbour at an owner with closed private U candidate), which may give a stronger exchange constraint than the purely planar bipartite count. It is not assumed that all unsafe owners actually produce disjoint cores; bound is on the larger deterministic possible set.

## 4. Universal safe-candidate pressure with high-excess cancellation

Let C_good=C-C_bad. For ANY actual K,
    |C_good| >= l_K + (4/5)k - 44/5 - Q_K - h_K - (4/3)|W| - Q_I.
Original I and K disjoint, so Q_K+Q_I<=Q. Original Euler identity in completed pages |L|=Q+D with D>=24 (D=24+2 number shared edges). Therefore a high-excess-free form is

    **|C_good| >= (4/5)|K| - h_K - |L minus V(K)| - (4/3)|W| + D - 44/5.**

This is an unconditional numerical lower bound for the number of original degree11/12 vertices admitting SINGLETON maximum-independent-set exchanges that preclude all disjoint-to-U returns. It may be nonpositive; do NOT assert such a good vertex always exists. Compared to earlier estimates it uses a common-state original L budget and genuinely two-planar bipartite geometry, not just degree-list existence.

For ANY vertex-disjoint family K_1,...,K_m of actual cores in the SAME R let V_F their union, k_F=sum |K_j|, h_F=|H intersect V_F|. Their candidates are distinct, owners with closed private candidates cannot be shared between these cores, and the bound on C_bad remains one common bound. Hence the identical calculation gives
    **|C_good| >= (4/5)k_F - h_F - |L minus V_F| - (4/3)|W| + D - (44/5)m.**
No assumption that such a family covers U. This is a global unconditional occurrence-pressure inequality for safe exchanges, not a bounded-order exclusion. A packing with most vertices in large cores pays less constant per vertex than many tiny ones; still no guarantee of such a packing.

## 5. Exact remaining obligation

In every hypothetical counterexample either the safe-candidate lower bound is positive (then at least one actual singleton exchange has no replacement core disjoint from U), or the original low vertices outside the chosen core family, its high vertices and W satisfy the explicit opposing inequality. Need now force a SAFE exchange that also defeats every nonempty return, or exclude the opposing inequality and rule out overlap/stopped history. A return to old U may be outside the particular chosen old K; so safe does not automatically mean the previous single-core first-return inequality applies to K. The U-wide first-return/cut analysis must cover all old core supports; do not convert a disjoint-return exclusion to 11-colourability. No universal contradiction yet, bound remains12.
