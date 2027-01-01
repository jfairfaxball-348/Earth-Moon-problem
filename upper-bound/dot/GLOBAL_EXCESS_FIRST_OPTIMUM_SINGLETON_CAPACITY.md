# Excess-first joint optimum: direct high-survivor exchange capacity

1 Jan 2027, 22:25 UK cycle. **Universal bound remains 12.** Pivot the joint three-palette objective: maximum removed high weight is NOT the goal; minimizing residual high excess is. New necessary constraints from the true exterior-degree objective, rather than prohibiting exchanges which sacrifice high weight but might solve the problem. Arbitrary G,H/order. BK9 conditional only for E>0.

## 1. Actual objective in the opposite order

For arbitrary order-minimal biplanar non11-colourable G, put H={d>=13}, q=d-12, Q=sum q. Among all three disjoint independent sets S_1,S_2,S_3, choose S to MINIMIZE

    E(S)=sum_{h in H-S} (d_G(h)-d_S(h)-9)_+,

then MAXIMIZE q(H intersect S), then MAXIMIZE |S|. This is deliberately DIFFERENT from previous high-weight-first optimum. It allows sacrificing high selection weight if it decreases the actual residual excess. Every outside low vertex and every outside high vertex sees each S_i: otherwise add that vertex to the missed palette, E cannot rise (and if high with q'>0 strictly decreases); if E unchanged, high weight or size increases. Thus every outside low has residual degree<=9 and every exterior high has q'(h)=(q(h)+3-d_S(h))_+<=q(h). Under BK9/no K9, E>0 must hold in a counterexample. We do NOT here conclude every outside high touches a selected HIGH vertex of each palette, so prior high-star budget must not be imported without proof.

## 2. Exact gain/loss (any independent high exchange, no primary Hall requirement)

Let X be any independent subset of exterior HIGH survivors, fix palette i, Y=N_{S_i}(X) (may include highs and lows). Change S_i to S_i-Y+X. This is feasible regardless of cardinality/weight. Write g_h=d_X(h)-d_Y(h) for other exterior high h not in X, z_h=(d_S(h)-q(h)-3)_+; let q^*(y)=(d_G(y)-d_{S^*}(y)-9)_+ for returned high y in Y intersect H. Exact comparison at the TRUE E optimum gives

    sum_{x in X} q'(x) + sum_{h:g_h>0} min(q'(h),g_h)
       <= sum_{y in Y intersect H} q^*(y) + sum_{h:g_h<0} (-g_h-z_h)_+.

Only original highs enter E, so low vertices need not have degree<=9 in the immediate exchanged state; one may then extend all palettes maximally, never increasing E. If q(X)>q(Y intersect H) the inequality is STRICT by secondary tie max selected high weight. This holds for arbitrary independent X in one common E-first optimum. No Hall-tight assumption needed. It specifically allows an exchange that reduces selected high weight but would still contradict minimal E.

## 3. Singleton owner saturation for a surviving high and strict low-owner capacity

For exterior high survivor x with exactly ONE neighbour y in S_i, y necessarily sees both other palettes. Otherwise move y into a missed other palette, put x in S_i: S enlarged by x, E decreases by at least q'(x)>0. So when swapping x for this owner y, y in new residual has at least three selected neighbours (the two other palette contacts plus x), hence q^*(y)<=q(y) for high y; if y low then residual degree<=9. This saturation works even for high x, regardless of primary weights.

Define current critical-contact high set D={h outside S: d_S(h)<=q(h)+3}; these are exactly high vertices where loss of ONE selected neighbour can raise E. T={q'>0} subset D. If y is LOW, and sole owner of x in colour i, the exact exchange inequality becomes

    q'(x) + #{h in T-{x}: hx edge, hy nonedge}
         <= #{h in D-{x}: hy edge, hx nonedge}.

Here g in {-1,0,1}. In fact the inequality must be STRICT, since swapping in a high x for a low y increases selected high weight. Therefore each such low owner pays at least q'(x)+1 distinct actual damaging high contacts OTHER than x, missing x. Its two other-colour neighbours and x also consume original degree. Thus
    **q'(x)+1 <= d_G(y)-3**, or q'(x)<=d_G(y)-4,
    i.e. q'<=7 for original d11 owner; q'<=8 for d12 owner.
Much sharper than arbitrary adjacency to a high guard: direct global optimum forces strict net cost, and a sufficiently large surviving deficit cannot be a singleton-lower-colour escape through a low owner.

If y high, no strictness guaranteed unless q(x)>q(y), but still
    q'(x)+gains <= q(y)+losses.
This is a direct excess-first rather than high-primary replacement account.

## 4. Simultaneous independent family using ONE low palette owner

Let X be ANY nonempty independent family of surviving exterior high vertices whose entire S_i-neighbourhood is the SAME singleton low y. The singleton argument for each x shows y touches both other palettes (actual fixed state). Replace y by all X in palette i; feasible, brings in positive total high weight, and newly exterior y has residual d<=d_G(y)-2-|X|<=9 (indeed its degree does not enter E). Each unaffected exterior high loses at most ONE selected contact. To actually lose excess it must lie in D, neighbour y, and miss ALL X. Let
    Gain_X=sum_{h outside S union X, d_X(h)>1_{hy edge}}
                   min(q'(h), d_X(h)-1_{hy edge}).
Exact strict minimum comparison gives

    **sum_X q'(x)+Gain_X+1 <= |{h in D-X: hy edge, N(h) intersect X empty}|.**

Original y has |X| distinct X contacts plus two distinct other-color contacts plus all these damaging contacts, hence

    **sum_X (q'(x)+1) + Gain_X <= d_G(y)-3.**

For every such low owner y, its entire private surviving-high fibre has weighted independence number (weights q'+1) at most8 for d11 or9 for d12. This is an all-order bound on a simultaneous exchange against ONE owner, not separate incompatible tests. E.g. if all surviving high q'=1, no independent five vertices can share such a low owner (either degree); a degree11 y permits at most four of them. The bound may be far from sufficient to dominate every surviving high.

## 5. Next universal obligation

The E-first optimizer directly encodes the desired high-degree elimination. The previous Q_A-first ancestry budget does NOT apply here: outside high vertices may have only low neighbours in a selected palette. For a singleton low owner, the exact gain-and-loss inequality needs a strict number of other actual critical-contact highs missing the proposed selected highs, and caps independent demands at that owner. Try to charge all such obstructions jointly via original two-page incidence, residual 9-criticality and the original low-root excess. For higher multiplicity palette owners, use Section2 with actual returned-owner degree and simultaneous loss (cannot simply sum singleton inequalities). No proof yet that all surviving high exchanges admit a strict improvement in E, or that the remaining 9-critical graph is impossible by another argument. Universal bound unchanged.
