# Dominating high exchanges: all surviving and spent excess in one budget

2 January 2027, 00:25 UK cycle. Universal bound still 12. **All-order obligation:** for arbitrary globally order-minimal edge-maximal biplanar non-11-colourable G and arbitrary high-induced H, force a decrease in the true residual excess objective E, or contradict existence of an actual residual 9-critical graph. This cycle removes the previous restriction to the exactly-three-contact (zero-loss) survivor set T0: even if T0 is empty, all outside original high vertices can be accounted for in one common budget, with an improved coefficient ONE rather than FOUR on spent original excess. The existence of a contradictory budget is not established.

## 1. Same excess-first optimum

Use GLOBAL_EXCESS_FIRST_OPTIMUM_SINGLETON_CAPACITY and GLOBAL_ZERO_LOSS_HIGH_EXCHANGE_PAYMENT. Let S=S1 union S2 union S3, disjoint independent sets FIRST minimizing E=sum_{h in H-S}(d_G(h)-d_S(h)-9)_+, SECOND maximizing original q(A) for A=H intersect S, THIRD maximizing |S|. Here H={d_G>=13}, q(h)=d_G(h)-12, Q=q(H), R=V-S. Every v in R meets each S_i. For h in H-A write
    t_i(h)=d_{S_i}(h)>=1, t=sum_i t_i,
    q'(h)=(q(h)+3-t)_+, ell(h)=q(h)-q'(h),
    z(h)=(t-q(h)-3)_+,  t-z=ell+3.
Let L_H=sum_{H-A} ell=Q-Q_A-E (lost high excess, not original degree11 set). All these facts and the optimization argument below are unconditional; the inference E>0 for this hypothetical G uses BK9/no K9.

Choose X ANY inclusion-maximal independent subset of G[R]. It can in particular start as any independent family in H-A (including zero-excess highs) and be extended greedily; all h in (H-A)-X then have b(h)=d_X(h)>=1. Set M=sum_{X intersect H} q', L_X=sum_{X intersect H} ell, and Y_i=N_{S_i}(X). No singleton-owner hypothesis, no restriction to X subset T0, no assumption about selected high neighbors in each color. Three separate actual feasible swaps in the SAME optimizer are S_i-Y_i+X. For each, subsequently extend the three palettes by moving any exterior vertex into any missed color until all exterior vertices meet all palettes. Such additions cannot increase E, since only original highs enter E; no selected vertices are deleted in extension.

## 2. Exact shared loss bound

For h in (H-A)-X, put u_i=d_{Y_i}(h)<=t_i. The immediate swap (before extension) causes original high excess loss and gain
    loss_i=(u_i-b-z)_+,
    gain_i=min(q', (b-u_i)_+).
If no loss is positive, sum loss_i=0. Otherwise let J={i:u_i>b+z}, j=|J|>=1. Then
    sum_i loss_i <= sum_{i in J} t_i - j(b+z)
                   <= t-(3-j)-j(b+z)
                    = t-3-j(b+z-1)
                   <= t-2-b-z = ell+1-b,
using t_i>=1 for omitted palettes, b>=1 and z>=0. Thus for EVERY exterior high outside X,
    **sum_i loss_i(h) <= (ell(h)+1-b(h))_+
                         = ell(h)-min(ell(h),b(h)-1).**
In particular zero-loss highs never pay for this independent dominating family, and for any other high the three swaps together consume at most its ONE original spent budget, never four copies. If b>=ell+1 it cannot pay any damage at all. Put C_X=sum_{h in (H-A)-X} min(ell(h),b(h)-1). Then
    **sum_{i,h} loss_i <= L_H-L_X-C_X.**
This inequality is valid even when all exterior survivors have ell>0 and T0 is empty. No colorability assumption on the residual.

## 3. Returned owners of arbitrary multiplicity

For each i, let V_i be the returned original high owners in Y_i still outside after the subsequent maximal extension. Those that have been reselected contribute zero new excess. Each y in V_i now meets all three palettes, so its final residual excess is <=q(y). Let D_i=sum_{y in Y_i intersect H}q(y) - sum_{y in V_i} q_i^{final}(y)>=0. For surviving old exterior highs, additions only improve coverage, including possibly selecting them, so their final contribution is at most the immediate post-swap contribution. Original highs in X are all selected. Consequently
    E_final <= E - M - sum_h gain_i + sum_h loss_i
                    + q(Y_i intersect H)-D_i.
Minimality E_final>=E gives the stated comparison; if q(X intersect H)>q(Y_i intersect H), even after extension the selected high weight is strictly larger, forcing E_final>=E+1. Write delta_i=1 in that event, else 0. This avoids an invalid assumption that multi-owner vertices necessarily see both other palettes before extension.

The Y_i are disjoint and contained in S. Define U_A=Q_A-sum_i q(Y_i intersect H)>=0 (unused selected high capacity). Summing the three comparisons and using Section 2 yields
    **3M + L_X + C_X + sum_{i,h} gain_i
                     + sum_i(D_i+delta_i) + U_A <= Q-E.**
The left's leading term is exactly sum_{X intersect H}(q+2q'). This is a necessary constraint for EVERY maximal independent X in the whole actual R, even low vertices in X are permitted, even if T0 is empty. Since any independent X0 subset R extends to such X and all weights q+2q' are nonnegative,
    **alpha_{q+2q'}(G[H-A]) <= Q-E.**
Here the weighted independence number is computed on exterior original highs. The same exact contact inequality is available on independent extensions containing low vertices. This strengthens the previous zero-loss bound (3M <= Q-E+3L_H) to a common original budget Q-E, removes the T0 restriction, and reserves extra nonnegative debits for high excess spent on X, multiple X contacts, unused selected capacity, actual owner recoloring and all gains.

For surviving h with q'>0, a further exact net-loss upper bound is available: loss_i-gain_i=max(u_i-b,-q'), monotone convex in u_i. Using u_i<=t_i, t_i>=1, sum t_i=t, the convex sum is maximized at a vertex of the simplex t_i>=1 (one t_i=t-2, the other two=1). Therefore
    sum_i(loss_i-gain_i)
       <= max(ell+1-b,-q') + 2 max(1-b,-q').
This can force simultaneous negative net damage for highs with multiple actual X contacts; it is not an independent universal repair criterion.

## 4. Arbitrary-order consequence of true vertex minimality

H-A is a proper induced subgraph of G (there are at least 24 degree11 vertices by Euler), hence has a proper 11-coloring by minimality. More generally if its chromatic number is c, partition into c independent sets and apply the weighted independence bound to each. Summing gives
    Q_{H-A} + 2E = 3E+L_H <= c(Q-E),
    **(c+3)E+L_H <= cQ.**
Thus E <= (11Q-L_H)/14 for all such hypothetical counterexamples, with sharper bounds on exterior high chromatic number. This is unconditional (vacuous if H-A empty). It bounds E away from the original Q without requiring high-first ancestry or zero-loss survivors. The actual E-optimal three-palette state must nevertheless contain a 9-critical induced subgraph and, conditional on BK9, that core meets T={q'>0}. The inequality alone allows positive E at unbounded Q; it does NOT contradict that required core.

## 5. Next obligation and route limitation

Use the actual residual critical core to force more charge than Q-E in one independent dominating extension, by exploiting low-degree vertices in that core and two-page geometry. The strongest useful new feature is that adding independent low vertices to X can increase b and thereby eliminate damage without consuming positive high weight. Need force enough simultaneous dominance or another direct contradiction, not enumerate graph orders. Do not infer E=0 from these inequalities. Indeed the main branch's 30-vertex example already rules out a general all-biplanar three-independent-set degree-bound theorem, so criticality (beyond degree bounds) is indispensable; no new universal coloring bound or novelty priority claim.
