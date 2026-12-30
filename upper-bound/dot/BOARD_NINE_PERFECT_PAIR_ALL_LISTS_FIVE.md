# Nine universal common highs: perfect matching and all eight noncentral lists five impossible

30 Dec 2026. K maxdegree8, chi8, no K8; J common deletion set, M=degree8(J) of size9 with universal v, L=degree7(J) nonempty. Freeze any W=K−J proper coloring obtained by deleting L vertex. Q=complement on eight non-v positions. Q has a perfect matching, and assume ALL eight non-v lists have size exactly5. **This entire list regime excluded analytically at arbitrary order**, even if no perfect-pair coloring feasible. Uses size3 matchings only, plus contact budget. Supplements BOARD_NINE_PERFECT_PAIR_MULTIBLOCK_REPAIR for some-list>=6.

Each of eight non-v sites has two distinct W-neighbor colors, hence at least2 W contacts. Its L-contact cap is d_Q−2<=5. v no L/W contacts, full list7. Total L contacts b_total<=2e(Q)−16<=40. ANY size3 matching (five groups on non-v plus v) list-colors M: pairs common>=3, assign three first, two singleton lists5, then v. For failing C, min internal degree>=2 (six or seven M contacts see <=5 colors otherwise slack). Single K1/K2 impossible, single K3 cost15 or K4 cost16, odd single cycle length>=5 cost>=25, other larger single cliques can't partial/all-full excluded. Multi leaves t2..4 or long odd leaves with t>=4; min contact cost23 (two leaf t2); larger leaf blocks t>=5 all-full excluded and partial impossible. Thus at most two relevant components; if multi + single risk, budget>=38 (see dense case later).

## 1. Split one edge of any perfect matching

Choose any reference perfect matching of Q on eight sites, even if its four pairs do not themselves list-color M. Splitting one edge (remove it from matching) gives four candidate size3 matchings, ALL feasible.

For an exterior private-set test with r required colors: if ANY row has a repeated color group under reference perfect matching, only a split of that repeated pair could remove repetition. Thus at most one split FAILS the test (possibly none if multiple repeat pairs). In particular any r5 test (single K3, odd single/leaf, t2 leaf) has at least one repeat in every row with only four original groups.

If no repeats and original group sets unequal across private rows, refining one group cannot make them equal (coarsen would then be equal); all splits repair. Otherwise each active pair group covers all private vertices either from one full site or two partial sites partitioning them. For t>=3 leaf or single K4 the all-full case is impossible (prior local lemma). Splitting ANY partial pair destroys identical palette across private vertices, repairs C. So at least one repairing split for any such leaf, and exact at-risk counts below.

If only one relevant C (single or multi), choose any split repairing one of its tests. Done.

## 2. Two single components

Every r5 single can fail at most one split. Two such components easily repaired. Consider one or two K4 singles (r4). For K4 with original repetition at most one split fails. Without repeat and with identical palettes, all four reference groups used; j>=1 partial pairs (double-double), others full one+absent. Failure splits only at full groups; j repairing splits.

If two K4s both no-repeat: let each full set F_i size4−j_i, absent A_i same size, partial set P_i size2j_i. Every contacting site has 4 or2 incidences. Per-site total cap5 means any full site of one is absent from other. Hence F1 subset A2, F2 subset A1 => j1=j2, F1=A2,F2=A1,P1=P2. In particular partial-pair indices coincide, split any one repairs both.

If one K4 C1 no-repeat and j>=2, other with at most1 failing split cannot block all repairing splits. If j=1, split sole partial pair z,p of C1. If the other K4 C2 fails here, its singleton z,p cannot touch C2 (would have to FULL4, but already2 C1 contacts, cap5). Also all three full C1 sites absent from C2 (their4 contacts leave cap1 <2 required for any K4 partial/full). Thus C2 has at most3 remaining sites, cannot see4 distinct exterior labels. Contradiction.

If the other single is r5, only possible clash also j=1 with split z,p. If longer odd cycle, both singleton z,p would need full >=5 plus existing2 contacts, cap5 impossible. So only C2=K3. If C2 fails on split, both z,p FULL on it (r5 all groups used). Let C1 full positions a,b,d (original three full−absent pairs). Each has d_Q>=6 because cap=d_Q−2 and4 C1 contacts. Among a,b,d some Q edge exists (each can miss at most1 of its seven possible non-v neighbors). Choose size3 matching consisting that full-full edge, zp, and original pair of third full site (disjoint). Proper M coloring as always. Full-full gives duplicate on C1, zp gives duplicate on C2 (both full), repairs both. This resolves all two-single cases without assuming original perfect matching is feasible.

## 3. One multiblock plus one single => Q almost complete

Such simultaneous risk requires budget>=23+15=38, hence f=e(Q)>=27 on8 vertices. Q is complete or missing one edge. For completeness any relevant multi C min cost23: no t1 leaf in six-group split (v unused, only5 non-v groups, t1 requires6); t>=2, relevant t2/3/4 or odd leaf (larger all-full excluded and partial cap4). At least2 leaves each contribution>=8, so b>=23. Two multiblocks cost>=46>40; three singles >=45>40.

Uniformly choose all size3 matchings of COMPLETE graph on8 sites, number binom(8,6)*15=420, then condition on those using only Q-edges (at least375, since any particular edge is used in exactly45 matchings). For any fixed relevant leaf or single profile we bound failure count over complete matchings, treating site-contact patterns fixed (pair availability not needed for upper bound):

- r=5 (single K3/odd, leaf t2/odd) bad requires all five non-v groups used. Let j partial pairs. If j=0, five full and three absent sites, all three pairs must match absent with full, at most 5*4*3=60 matchings. j=1: specified two partial sites pair; remaining two pairs match two absent to four full, <=12. j=2: four partials pair in complementary-mask types, at most2 choices; remaining one absent to3 full, <=6. j=3: six partials pair by complementary masks, <=3!=6, rest two full singletons. (Pair partitions come from nonempty complementary contact masks, never same mask.)
- r=3/4 with t>=3 (leaf t3/4 or single K4): some partial pair required (all-full excluded). j=1 specifies its pair; other two pairs arbitrary on remaining6, <=45. j=2 gives at most2 complementary pairings on fixed four partial sites, remaining pair <=6 choices, total <=12. j=3 <=6 pairings. Thus <=45.

So EACH relevant component has failure probability <=60/375<1/6 (choose just one private test for multi). Two components total <1, some actual Q size3 matching repairs both. This is analytic, no enumeration of Q or profiles.

Therefore in all-lists5 case with a perfect matching, K colors, contradiction. **m9 with Q matching4 must have at least one list>=6**, if a hypothetical board survives. The remaining matching4/some6 case risks only single K4 under perfect pairs by BOARD_NINE_PERFECT_PAIR_MULTIBLOCK_REPAIR, and matching3-only separate. No global Earth–Moon proof yet.
