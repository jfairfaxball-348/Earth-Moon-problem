# Complete perfect-matching regime with some list >=6: simultaneous single-K4 repairs

30 Dec 2026. m9 common high candidates with universal v, Q on eight non-v sites has perfect matching. Freeze W from proper coloring after deleting low L vertex. At least one non-v list>=6. Thus every perfect matching feasible (four pair lists>=3, at least one>=4), every size3 matching feasible (three pair lists>=3, two singleton lists>=5, v full7-list). BOARD_NINE_PERFECT_PAIR_MULTIBLOCK_REPAIR proved that if ANY multi-block component fails under ANY perfect matching, one can repair all components by cross/mixed matching. Hence assume no such failure; only single K4 risks under perfect matching. This note completes them analytically.

Caution: a size3 grouping uses FIVE active colors rather than four, and could in principle create other risks absent from perfect failures. To use it for completion, we need ensure NO other C can fail under that chosen grouping. Below we handle certain cases directly and state exact remaining condition. We do NOT infer "perfect-good => all size3-good".

## 1. Two K4 interface patterns always jointly repairable

A K4 bad under any perfect grouping has each site full (4 contacts), partial double (2), or absent (0); number partial pairs j in1..4 (all-full excluded), full count=absent count=4−j, partial set size2j. Any matching pairing a partial site with full gives repeated color, pairing it with absent or leaving it unmatched gives unequal private palettes. Pairing two partials only works for complementary masks. Every Q edge between a full and double site of same C exists (partial-double lemma).

Let C1,C2 two such profiles. If their partial sets intersect, omit the edge containing a common partial site from ANY perfect matching, giving size3 matching repairing both. If disjoint but Q has any edge between them, include that edge and retain two disjoint edges from a perfect matching after removing its endpoints (at least two remain). Each endpoint partial for its C, paired to nonpartial for that C -> both repaired. If no Q edge across the two partial sets P1,P2, then P1 cannot meet F2 (C2 partial-full edges required), P2 cannot meet F1. Thus P1 subset absent2, P2 subset absent1. For j1,j2>=1, 2j1<=4−j2,2j2<=4−j1, so both j=1. Let R be remaining four sites outside the two partial pairs. Each full set F_i size3 in R; each P_i pair is a Q edge (C_i fails some perfect matching).

If any Q edge lies within R, take it; two remaining R positions can be assigned one in F1 one in F2 (each F covers3/4), and pair them to one member each P1,P2 respectively (guaranteed Q edges). This size3 matching repairs both (full-partial repeat and unmatched partial). If R independent in Q, ANY perfect matching must be fully cross between R and P1∪P2 (4+4, cannot pair R-R), so each P_i site paired nonpartial, repairs both. QED for the two named K4 tests.

## 2. Three K4 risks force dense Q, all size3 local tests small

If three single K4s can fail under perfect matchings, their total L-contact cost=48, b_total<=2e(Q), hence e(Q)>=24 (Q on8 missing at most4 edges). For each K4 profile, in size3 matching failure every partial site must paired to complementary partial, full sites can pair absent or be singleton. Number of failures among complete graph size3 matchings (total420) at most45:
j1: one specified partial pair, other2 edges among remaining6, <=45.
j2: four partial sites paired in at most2 complementary ways, remaining edge among four <=6, <=12.
j3: all six partials complementary pairings <=6.
j4: impossible match all8 partials with 3 pairs (unmatched partial repairs).
Q has >=420−4*45=240 size3 matchings, so union of three failure sets <=135, leaves many good.

Moreover **in this three-perfect-risk case no OTHER relevant C exists**: each K4 uses16, remaining contact budget<=56−48=8. A residual component with b<=8 could be a K7 single block (b7) or tree of K7 blocks (zero contribution beyond base7) but adjacent K7 blocks share vertex degree>=12>7, so only one K7. Any positive block contribution>=5, so no multiple blocks at such budget. Single K7 all-full excluded and partial groups size2 cannot cover7, so always colors. Single isolated low b7 also possible (K1 t=0 block absent), but five active groups<7 contacts needed, automatically extends. Single K2 b12>8. Odd cycles min25. Thus a size3 matching avoiding the three K4s repairs ALL C. Contradiction.

## 3. What genuinely remains with <=two perfect-risk K4s

If ONE or TWO perfect-risk K4s, §1 yields a perfect or size3 grouping repairing them; if resulting grouping is perfect, all other C were by assumption never failing perfect (multi case already excluded), so done. If resulting grouping size3, new bad C could appear due to extra split color (private palette t2 needing5 labels, single K3, etc.). Need bound them jointly, not omit. Low-contact budget remaining after two K4s <=24, allowing one multi>=23 or one K3 cost15, etc. If Q dense enough, the simpler counting argument may apply to all actual risks; if sparse, actual interface constraints help. This is now narrowed to at most one/two K4 with possible transient new risk under size3 split. No claim complete some6 regime yet.

All arguments arbitrary order with only mandatory local contacts. Upper bound remains12.
