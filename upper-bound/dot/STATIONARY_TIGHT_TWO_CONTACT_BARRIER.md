# Component-wide repeated-color barrier: at most TWO low boundary contacts at any non-partner tight vacancy

30 Dec 2026. Strengthens STATIONARY_TIGHT_COLOR_OBSTRUCTIONS and small-surplus matching valley analysis. Full high K4, ten reserved classes all highs, optimal residual matching, fixed T=S+x with initial partner y. Consider all reachable tight low vacancies (d_T=10) in fixed T, and stationary vertices d_T=11. For all-return case assume every reachable stationary has SAME partner y. This is an explicit temporary/contradiction hypothesis, not proved.

## 1. Every low neighbor of a non-y-adjacent tight vacancy that sees y uses a repeated y-color

Let v reachable tight low with v NOT adjacent y. Fix any proper 10coloring T−v. Vertex y outside T originally degree12 has ALL neighbors in T (matching partner x plus eleven S neighbors), none v. It sees all ten colors, else could add y to T−v, increasing assigned lows (T−v already same cardinality as optimum S). Thus y's 12 neighbor colors have total excess2, at most TWO distinct repeated labels and at most FOUR repeated positions.

Let t be ANY original-low T-neighbor of v also adjacent y. Since v tight, all its ten neighbors rainbow, t's color UNIQUE at v. Swap v into t's color, t becomes vacancy, highs remain reserved. If t's color had been unique at y, it is now absent at y (v NOT adjacent y), so we could add y to this new S with that color. Contradiction to maximum low assignment. Therefore every such t uses a REPEATED y-label. Crucially **v's neighborhood rainbow means at most ONE t per repeated label**. Hence

    every reachable tight v not adjacent y has at most TWO original-low T-neighbors adjacent y.

This strengthens previous cap4 on stationary neighbors: uses rainbow at v, applies also to other tight y-neighbors, and does NOT itself need all-return hypothesis. Can be only ONE if y has triple repeated color instead of two pairs.

## 2. Component-wide boundary uses a common set of <=4 positions

Let L be connected component of reachable tight-low graph in T (all d_T10 vertices reached along ordinary swaps). In all-return case, any ordinary boundary vertex of L outside it is stationary and adjacent y. Let A be a connected component of L−N_T(y). Every low T-neighbor of A outside A is adjacent y: either tight L position removed by N(y), or stationary outside L (all-return). All other outside T-neighbors of A are original highs (<=4 fixed K4).

Choose vacancy at some v0∈A. Move along ANY path of A by tight unique-color swaps, reaching any other v∈A without changing the color of ANY vertex in N_T(y), since all swapped vertices nonadjacent y. Thus y's repeated-position set is FIXED along the whole family. At each reached v, all its outside-A ordinary neighbors are among this fixed set. Consequently actual low boundary Q_A of A inside T is subset of one set of <=4 repeated positions on N_T(y), with those vertices colored in at most2 colors. EACH v has <=2 neighbors in Q_A, one per repeated label. In particular full arbitrary-size component A has at most four low boundary vertices plus at most four original high K4 vertices, with strict individual low degree to Q_A. Each v has d_T=10, so its total internal A-degree is >=4 (since at most2 low boundary and at most4 high boundary). All A vertices form Gallai tree (induced connected subset of low degree10 component of fixed 11critical witness); G[A] may have no edges only if boundary degree10, ruled out. Thus every private vertex in leaf block has internal degree >=4. Odd-cycle/edge/small clique leaves impossible; only K5/K6/K7 (no-low-K8). This holds for arbitrary A size, not an order scan.

## 3. At least two high neighbors per private K7 leaf vertex; quantitative surplus charge

For leaf clique size t∈{5,6,7}, each private vertex v (internal A-degree t−1) needs 11−t boundary neighbors, at most2 in Q_A. Hence has at least 9−t actual high neighbors:
* K5 leaf private: >=4 highs, four private vertices ⇒ each adjacent whole K4; join forms all-vertex K8 (mixed high allowed; no K9 unless attachment also fully adjacent). Repeat/low12 surplus cost >=3 per private vertex, total>=12.
* K6 leaf private: >=3 highs, five private vertices ⇒ surplus>=2 each, total>=10.
* K7 leaf private: >=2 highs, six private vertices ⇒ surplus>=1 each, total>=6.

Surplus cost is #high neighbors−1 for original-degree11 root, #high neighbors for original12; total S=m+xrep as in Euler. If the whole component A is a single block t, ALL t vertices count private for this inequality, giving at least15,12,7 respectively. If multiple blocks, at least two disjoint leaf private sets, cost >=12. This is a uniform arbitrary-order charge for non-y portions of all-return tight valleys, independent of number of stationary candidates or their complement clique pattern! In particular S<=14 allows at most TWO distinct non-y tight components (each single K7 cost>=7 or larger); if S<=12 at most one unless multiple-block component with exact two leaf K7 costs6+6. Need not count same vertices twice if components from different T or different current initial matching state; this statement within fixed board/reachable graph.

Also from §2 every non-y tight component has MIN internal degree >=4. Since Gallai tree has clique leaves K5+, this alone disallows many rooted paths/odd-cycle valleys around matching. If combined boundary K4+Q_A color patterns require fewer than4 high labels (e.g. some seed high absent boundary), improve min degree and leaf costs. Need derive contradiction using actual high incidence and y-neighbor exceptions, not assume it from leaf count.

## 4. Scope

If an ordinary stationary neighbor NOT adjacent y exists, it is a genuine partner escape, so this theorem provides: either such escape, OR entire non-y tight valleys satisfy strong <=2 individual and <=4 joint low-boundary constraints, with high-rich clique leaf cost. Tight vertices ADJACENT y themselves (at most12−|Z|, since original y degree12) need separate analysis. Switching across them changes y-neighbor palette, so do not use same common repeated set across such positions. Can combine components globally via their few y-neighbor cutpoints and high K4 contacts. Universal bound still12, no all-order repair/escape termination yet.
