# Harmonic-ranked reserved colors: arbitrary-Δ residual sparsity and critical budget

30 Dec 2026, 13:06 session. Unconditional reduction using canonical positive weights with weighted load<6, optimal rank-weighted seeds, and published Kostochka–Yancey critical density. Main purpose: operate at ANY original degree and order, not increase a degree frontier. Consequent residual odd-cycle problem at nine reserved labels has no fixed high-degree hypothesis.

Let G be hypothetical minimum edge-maximal biplanar non-11-colorable, and use positive harmonic c with L(v)=sum_{u~v} c_u/(c_u+c_v) <=lambda=6-eps<6 from CANONICAL_WEIGHT_SOURCES. There L(v)=lambda-sigma_v/2, sigma nonnegative supported on minimum-weight original degree11 sources, sum sigma=24+2b−2eps*n. No BK used here.

## 1. Rank-dominated seed set, arbitrary degree

Rank distinct c values increasingly. Assign exponential weights W(v)=(n+1)^{rank(c_v)}, ties same. Choose globally maximum-W induced s-colorable set S with color classes I_1,...,I_s (or sequential maximum-W independent sets). For any residual v, each seed color contains a neighbor u with c_u>=c_v: otherwise swapping all neighbors in that seed color for v strictly increases W (all ranks at least one smaller, at most n neighbors). Select one such blocker per color, s distinct.

In original G, every vertex has at most11 neighbors of weight >= its own, since each contributes >=1/2 to L(v)<6. Therefore in R=G−S, every vertex has at most 11−s neighbors weight >= its own. In any nonempty induced R subgraph choose a minimum-c vertex, degree <=11−s. Thus R is (11−s)-degenerate, no restriction on ORIGINAL maximum degree. Stronger harmonic inequality: each residual vertex lost s contributions each >=1/2, so L_R(v)<=lambda−s/2< (12−s)/2, and any induced subgraph of R has average degree <12−s (internal fractions sum to number of edges).

In particular s=9 leaves graph R with mad<3 and at most TWO nonlower-weight neighbors at every vertex, so R is 2-degenerate regardless of degrees of original highs. An 11-coloring now equivalent for this choice to R bipartite; any failure has an induced odd cycle. s=10 leaves forest (min c on any cycle would have two nonlower neighbors, impossible) with at most1 upper neighbor, needing it independent. s=8 leaves mad<4 and 3-degenerate R; if non3-colorable, take 4-critical witness. This is all-order reduction, not proof such seeds can avoid odd cycles. Unlike degree-cap reserve arguments, R may still have enormous maximum degree.

## 2. Tight weighted budget for any critical residual witness

Set k=12−s>=4 and suppose R has a k-critical induced vertex-minimal non-(k−1)-colorable F (take spanning edge-critical subgraph if necessary). Write N=|F|. For v∈F select one rank-nonlower blocker p_j(v) per seed label. Define

    D_v = sum_{u NOT in F, uv in E} c_u/(c_u+c_v) − s/2 >=0.

This decomposes into sum over p_j of (c_p−c_v)/(2(c_p+c_v)) plus all other exterior contacts' positive contributions. Summing loads on F gives exact

    e(F)=(lambda−s/2)N − (sum_{v∈F} sigma_v)/2 − sum_{v∈F} D_v.

Published KY critical density (arXiv:1209.1050), e(F)>=(k/2−1/(k−1))N−k(k−3)/(2(k−1)). Therefore

    sum D_v + (sum_{F} sigma_v)/2 + eps*N
      <= N/(k−1) + k(k−3)/(2(k−1)).            (B)

This budgets ALL extra weighted lost contacts and all canonical source slack inside F at once. For s3 k9 the budget is N/8+27/8; for s1 k11 N/10+22/5. No K8/K9 classification needed. Non-Ore improvements can strengthen additive constant when justified. For s9 k3 (odd cycle) same formula actually exact e(F)=N: RHS N/2, constant0, and can directly derive without importing KY.

Consequences: beyond the s designated rank blockers, total count of other exterior nonlower-weight contacts at most twice RHS. More generally each additional contact with c_u>=c_v/t contributes >=1/(t+1), so their count <=(t+1)RHS. Each chosen blocker with c_p/c_v>=t>1 spends >=(t−1)/(2(t+1)) above baseline; count bounded likewise. All statements count incidence multiplicities at F vertices, not unique exterior vertices. The roots' canonical sigma mass within F consumes same limited budget.

## 3. Next all-size target: rank-aware odd cycle repair

With s9, an induced odd cycle F in residual has each vertex with nine selected rank blockers. A minimum-c cycle vertex has two nonlower cycle neighbors, hence exactly11 nonlower neighbors total (nine blockers and the two cycle neighbors) and all other neighbors strictly lower c. In original harmonic load its total lower-contact load is <1/2 (11 nonlower already contribute >=5.5). This strongly constrains ranks but NOT counts of lower neighbors; high degree may have many very light lower contacts. If original degree<=19, at most8 additional lower contacts, so at least one seed label has no such extra contact and hence a unique blocker. At arbitrary degree need a way to exchange a rank blocker while handling an arbitrarily large set of lower-ranked contacts, or use a lex choice preserving higher tiers with lower ranks repaired after swap.

If all seed selection weights rank-exponential, exchange of a vacancy v with same-rank singleton blocker preserves W, but deleting extra lower-weight blockers loses positive W. Prior saturated/near orbit lemma relied on singleton-color and exact total loss, so cannot simply extend to multiple lower rank neighbors. A genuinely new universal target is eliminate rank-dominated residual odd cycles, leveraging weighted budget and criticality rather than constraining full Δ. Could use simultaneous tier recoloring/list extension or choose alternative objective maximizing ranks before residual-cycle potential. Do not equate mad<3 with bipartite (odd cycles survive). No universal proof yet, universal upper bound remains12.
