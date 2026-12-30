# Almost root-anticomplete boundary stall: use twin-gate support with high subsidy

30 Dec 2026. Conditional BK9 for the high-coloring payoff. Connects FIRST_AFFINE_ANNIHILATION, RAINBOW_ONE_SPARE_CLASSIFICATION, and ARBITRARY_REGION_ROOT_SUBSIDY. This is an explicit occurrence/stall obstruction, not a proof all free closures avoid it.

## 1. Relax root-anticompleteness to small exceptional contact set

Let D be actual partial-payment region excluding original highs in hypothetical four-high K4 G. Let P be outside original degree11 roots that have any contact to D, p=|P|. Instead of requiring P empty, exclude these P from the selected unique-root batch for every hub h. Thus T_h consists of its UNIQUE-to-h original degree11 roots outside D∪P. It is still anticomplete to D, and all T_h vertices avoid other highs. Let a'_h count ordinary nonselected neighbors of h outside D (all original low12, repeated roots, plus newly excluded contacted unique roots P). D-neighbors of h still strong separators in cyclic links because no T_h contacts D. Run bound #components≤a'_h+b'_h (same all-T exception). Trim L leaves current degree h=3+a'_h+L in H'=G−D−T.

The *sum* of added separator counts compared to fully root-anticomplete case is at most p, since each newly excluded UNIQUE root is adjacent exactly one high. Let K_sep be count of high incidences to vertices in D that are original degree12 or repeated-high roots. Then

    sum_h(a'_h+b'_h) <= 12−b+x+y−K_sep+p.

If K_sep>=x+y+p+5−b, some a'_h+b'_h<=1, trim at most6, so h is lowered to current<=10. More generally any trim satisfying L<=8−a'_h lowers h to<=11, enough for apex support test. Exact simultaneous class construction of ARBITRARY_REGION_ROOT_SUBSIDY §2 works unchanged: it required D anticomplete to T, not to every outside root. Hence all actual D profiles have w_z=s for remaining 3 high seeds, ordinary active support sees all 3. Nonzero s requires ≥11 support in residual if h current<=11 (apex K9 impossible since all support common3), i.e. total ordinary support ≥11. Original low11 support now permitted in P, so previous m>=30 not automatic, but exact support-count obstruction still applies.

## 2. Greedy preserving-stall boundary is TOO SMALL after a high lowered

Suppose D has a nonzero actual boundary invariant and singleton u greedy-eligible whose absorption annihilates it. Then necessarily d_H(u)=10 in H=G−D, and

    w = s indicator(N_H[u]),  s!=0.

Thus GLOBAL exterior support of this particular profile has precisely ELEVEN vertices, all equal s. If we can perform ANY of the compatible root trims of §1 lowering one of four highs h to<=11, an actual contradiction:
* simultaneous exact class tests force remaining 3 high seed rows all s, so those THREE vertices lie among the eleven support positions;
* residual ordinary support at most8, and all active support current<=11 before seed deletions: original low boundary vertices have a D contact; h lowered<=11.
* all ordinary support sees all three high seeds; after seed sets and trimming roots, residual max Δ9, active degree<=8. Add apex joined to all <=8 support positions. Max degree<=9; new K9 would need 8 of these positions forming original clique, impossible since all see common high triangle. BK9 colors, apex's color class has NO support, violating s!=0. Root batch T paid, so G colors.

This does NOT require m<=29 or any limit on S if h lowered to<=11! The narrow support of actual annihilation does the work. If h current12, S<=26 permits extra compatible seed neighbor as prior subsidy proof; then same contradiction. Need not assume D's profile remains nonzero after absorbing u: apply BEFORE that annihilation.

## 3. Consequence at maximal greedy boundary-preserving stall

At a prefix D where all currently eligible greedy singleton moves annihilate the whole nonzero boundary space, all such vertices form a clique U with identical closed neighborhoods in H=G−D, each current degree10 (RAINBOW_ONE_SPARE_CLASSIFICATION §5). Every outside original degree11 root touching D is currently eligible; thus P⊆U and p bounded by clique size (<=8 universally; <=7 for original all-low by no-low-K8). In fact if h-lowering tests above possible, they force U's support to contain the remaining high K3. All low vertices in P are then mutually adjacent AND adjacent to all three seeded highs, so p<=5 (p>=6 gives K9), independently of no-low-K8.

Therefore a maximal greedy boundary-preserving stall in four-high K4 must fail all compatible lowering trims. In particular, since K_sep>=x+y+p+5−b would give one, actual criticality imposes

    K_sep <= x+y+p+4−b.

This is a direct bound on how much high-separator incidence a pre-annihilation prefix can consume, rather than require D already stationary/root-anticomplete. If no outside degree11 contact, p=0, recovers stationary separator threshold. If there is no eligible greedy move then this file's annihilation-support argument doesn't apply; use ordinary stationary profile bounds instead.

Remaining hard part: force one of the unbounded free histories to reach this consumption threshold with a nonzero boundary or avoid annihilation by alternate AT batch choices. No universal occurrence yet. Also p<=5 assertion is conditional on availability of trim (otherwise no test), not unconditional bound at all stalls; use p<=7/8 for global K_sep inequality. 
