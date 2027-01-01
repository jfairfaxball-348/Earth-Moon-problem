# Joint zero-loss high exchanges charge damage only to already spent excess

1 Jan 2027, 23:25 UK cycle. **Universal bound remains 12.** Direct goal: in the actual excess-first optimizer, combine ALL three singleton-palette exchange inequalities on one large independent survivor family. Exclude the most dangerous source of circular accounting: zero-loss surviving highs paying for swaps of other zero-loss survivors. Arbitrary G,H/order; only BK9-dependent claim is E>0.

## 1. One optimizer, distinguish zero-loss surviving highs from already paid highs

Use GLOBAL_EXCESS_FIRST_OPTIMUM_SINGLETON_CAPACITY: minimize residual E over all three disjoint independent sets S_i, secondary maximize q(A) for selected highs A=H intersect S, tertiary max |S|. Every outside vertex sees all three palettes, so t(h)=d_S(h)>=3, q'(h)=(q(h)+3-t(h))_+<=q(h) for every exterior high. Let
    T_0={h in H-A: q'(h)=q(h)>0},
    L_H=sum_{h in H-A}(q(h)-q'(h))=Q_{H-A}-E.
Use L_H for LOST HIGH excess, distinct from original degree11 set L. A vertex belongs to T_0 iff it has exactly THREE S neighbours, one in each independent class. Every exterior high outside T_0 has at least one lost original high excess unit (including fully covered high vertices q'=0).

Choose X any inclusion-maximal independent subset of G[T_0] (can choose max total q among such, not needed); if T_0 empty, X empty and the substantive conclusions below become trivial. Every h in T_0-X touches X. Let M=q(X)=sum_X q', and for each i let Y_i=N_{S_i}(X), all actual singleton owners in colour i. Each x has exactly one owner in Y_i, so |Y_i|<=|X|. The Y_i are mutually disjoint and each exchange S_i-Y_i+X is feasible. Singleton saturation from previous note: each y in Y_i has at least one original neighbour in X, and at least one in each other selected palette (since it is sole owner in that palette of some surviving x). Therefore every y newly exterior after this exchange has degree at most d(y)-3; in particular each returned high q_i^*(y)<=q(y).

## 2. Exact new fact: ZERO loss from all other zero-loss targets in all three exchanges

For any unaffected exterior high h outside X, in the i-th exchange let
    u_i(h)=d_{Y_i}(h), b(h)=d_X(h),
    z(h)=(t(h)-q(h)-3)_+,
    loss_i(h)=(u_i(h)-b(h)-z(h))_+,
    gain_i(h)=min(q'(h),(b(h)-u_i(h))_+).
Exact formulas; h changes residual degree by u_i-b. Each individual palette exchange occurs in the SAME old optimum as a hypothetical variation, not a simultaneous colouring of X in three colours.

If h in T_0-X, b(h)>=1 by maximality of X, while u_i(h)<=1 for each i by its exactly-one-owner property. Hence **loss_i(h)=0 in ALL THREE exchanges.** No zero-loss residual high outside X can pay even one unit of damage towards this whole independent family's swap.

For all other exterior highs h, t(h) can be larger, but the three Y_i disjoint gives sum_i u_i(h)<=t(h). If any loss positive, sum_i (u_i-b-z)_+ <= max(0,t(h)-z(h)-b(h)); in particular <=t(h)-z(h). (Sum only positive terms; if at least one, subtract at least one copy of b+z.) Now
    t(h)-z(h) = min(t(h),q(h)+3) = q(h)+3-q'(h).
For h outside T_0, ell_h=q(h)-q'(h)>=1, so q+3-q' = ell_h+3 <=4ell_h. Therefore

    **sum_{i=1}^3 sum_{h in H-A-X} loss_i(h) <=4L_H.**

This is one ORIGINAL lost-excess budget for ALL three palette swaps, no per-colour repetition of contact capacity. No selected-owner high hypothesis from earlier high-first optimizer. Sharper subtract b if any paid h touches X; also subtract unused t contacts and repeated slack when several palettes suffer damage. Those refinements retained in exact formula.

## 3. Common original degree budget for all three exchanges

For each i, the exact E-first comparison gives
    M+sum_h gain_i(h)+delta_i
         <= sum_{y in Y_i intersect H} q_i^*(y) + sum_h loss_i(h),
where delta_i=1 if M>sum_{y in Y_i intersect H}q(y) (strict by secondary high-weight maximization), else0. E integer.

Returned high owner capacities are bounded by original q(y), and all three Y_i disjoint. Summing yields the rigorous common-state inequality

    **3M + sum_{i,h}gain_i(h) + sum_i delta_i <= Q_A+4L_H.**

Sharper use only Q_{H intersect (Y_1 union Y_2 union Y_3)} on right and subtract actual returned-owner capacity losses q-q_i^*. In particular if all owners in one palette are low, that palette has no returned high mass and must itself charge M+gain+1 to already lost exterior excess (not to unspent zero-loss rivals).

Since Q_A=Q-E-L_H, the coarse bound also reads
    3M + E + sum gains + sum delta <= Q+3L_H.
This is a necessary all-order dichotomy: if many zero-loss high survivors in an independent family, they need commensurate original removed high capacity or already paid high loss. It does not bound L_H or ensure M large enough to contradict Euler. If all exterior highs are zero-loss (L_H=0), ALL THREE variations have no damage at all, so each colour needs actual returned high q-capacity at least M, and any palette containing only low owners for this X would immediately contradict E optimum. This recovers high-only Hall-like necessity in that special situation without assuming high-first primary optimization.

## 4. Extra exact equality information when absolutely no lost exterior excess

If L_H=0 and Q=4M, then H is exactly X union (H intersect Y_1) union (H intersect Y_2) union (H intersect Y_3), because E>=M, Q_A>=3M, and all capacities paid once. Each set independent, every used high capacity fully returns, every gain zero. In fact T_0=X (since E=M includes all exterior high units). This gives literal four-class high structure; any low owner among the Y_i may still exist but does not pay high capacity. Not a contradiction for unrestricted H. If Q larger, or lost excess positive, no such structure follows.

## 5. Exact next obligation

This advances the direct unavoidability target by excluding damage among *all* unspent high survivors under a maximal independent target family and by charging the three actual swaps against genuinely spent exterior excess and original selected high capacities. Need force contradiction between Q, L_H, residual 9critical density, and original |L|=Q+24+2shared, or choose other targets when T_0 empty (all surviving highs partially reduced). Q may be arbitrarily large and a true optimum can have significant already lost excess. No claim that E=0, no enumeration, current upper bound remains12.
