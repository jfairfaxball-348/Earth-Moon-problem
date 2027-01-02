# Actual nine-critical core forces eight simultaneous dominance debits

2 January 2027, 01:25 UK cycle. Universal bound remains 12. **All-order obligation:** for arbitrary order-minimal edge-maximal biplanar non-11-colourable G and unrestricted H, force an actual decrease in optimized residual excess E or rule out the actual residual 9-critical graph K. Extend the previous dominating-family budget by charging the contacts forced by EVERY proper 8-colouring of K minus ANY vertex. No assumption that K is the whole residual, no finite-order search; BK is only needed to infer that K meets positive residual high excess.

## 1. Stronger explicit per-high debit from the common-state loss and gain

Use the SAME excess-first optimizer and notation as GLOBAL_DOMINATING_HIGH_EXCHANGE_BUDGET. S=S1 union S2 union S3; R=V-S; A=H intersect S, q=d_G-12 for original highs, q'=(q+3-d_S)_+ on exterior highs, ell=q-q', E=sum exterior q'. Let X be any maximal independent set of R. Each h in H-A outside X has b=d_X(h)>=1. Write
    f_h(s)=min(q(h),s)+2 min(q'(h),s)  for s>=0,
    w_h=q(h)+2q'(h).
These nonnegative increasing functions are subadditive: min(c,a)+min(c,b)>=min(c,a+b). In particular f_h(s)<=w_h.

For q'>0 (z=0), the exact net damage at h in the separate swap against palette i is loss_i-gain_i=max(u_i-b,-q'). We have u_i<=t_i=d_{S_i}(h), t_i>=1, sum_i t_i=ell+3. The convex function sum_i max(t_i-b,-q') is maximized on this simplex at a vertex (t_i=(ell+1,1,1) in some order). Consequently
    sum_i(loss_i-gain_i)
       <= max(ell+1-b,-q') +2 max(1-b,-q')
        = ell - min(q,b-1)-2min(q',b-1)
        = ell - f_h(b-1).
For q'=0 (including z>0) gains vanish. The preceding cycle proved sum_i loss_i<=(ell+1-b)_+ with ell=q, so the SAME inequality holds. This converts the previous exact net-loss expression and spent-contact correction into a uniform explicit bound depending on actual common-state b.

Summing the three E comparisons after maximal extension as before, retaining optional nonnegative owner/reselection debits D_i, unused high capacity U_A, and strict secondary indicators delta_i, yields

    **sum_{h in X intersect H} w_h
       + sum_{h in (H-A)-X} f_h(d_X(h)-1)
       + U_A + sum_i(D_i+delta_i) <= Q-E.**       (1)

Explanation: selected exterior high h removes M contribution q' in EACH of three comparisons and does not pay ell as an unaffected high, giving 3q'+ell=w_h once. Every other exterior high spends at most ell-f_h(b-1) on combined net damage. The total original selected high plus spent high capacity is Q_A+L_H=Q-E. This is an inevitable common budget for ANY maximal X of R. Unlike the simpler earlier alpha inequality, even when almost all highs are outside X, low vertices selected in X can consume debit by forcing multiple actual contacts at those highs.

## 2. A partial proper coloring of the ACTUAL residual forces summed debit

Let C be any induced subgraph vertex set of R with an actual proper c-coloring C=C1 disjoint union ... Cc (allow empty labels, c>=2). Independently extend each C_j to an inclusion-maximal independent set X_j of R. These are **separate** variations of the same original state, not simultaneously disjoint extensions. For any h in H-A put a_j=d_{C_j}(h). If a_j>=1 then h cannot be in X_j and b_j=d_{X_j}(h)>=a_j, so its debit in (1) is at least f_h(a_j-1). In all other trials its debit is nonnegative. If h is itself in C, it is necessarily selected in the trial with its own class, paying w_h once; neighbors of h in C occupy at most c-1 labels (not its own). If h is outside C, its neighbors in C occupy at most c labels. Subadditivity gives
    sum_{j:a_j>=1} f_h(a_j-1)
       >= f_h(sum_j (a_j-1)_+)
       >= f_h((d_C(h) - c + 1_{h in C})_+).
Thus sum (1) over the c separate extensions, discarding only nonnegative terms, to obtain the all-order partial-coloring inequality

    **sum_{h in (H-A) intersect C} w_h
       + sum_{h in H-A} f_h((d_C(h)-c+1_{h in C})_+)
       <= c(Q-E).**                              (2)

More precise version retains the actual distribution across color classes and all selected high occurrences outside C. No requirement that C contains all residual high vertices, and no hypothetical compatibility of separately extended X_j is claimed.

## 3. Specialize to EVERY actual nine-critical K and EVERY root v in K

Since S is 3-colorable, R is not 8-colorable, so it has an induced vertex-minimal 9-chromatic K, minimum degree >=8. For every v in K, K-v is 8-colorable; use C=V(K)-{v}, c=8 in (2). Define d_K for internal degree of K. For h in K-v, d_C(h)-7=d_K(h)-7-1_{hv edge}>=d_K(h)-8>=0. For h=v, d_C(h)=d_K(h). For exterior highs outside K, their degree into C is actual original adjacency to K-v. Therefore

    **sum_{h in (H-A) intersect (K-v)} (q(h)+2q'(h))
       + sum_{h in (H-A) intersect K} f_h(d_K(h)-8)
       + sum_{h in (H-A)-K} f_h((d_{K-v}(h)-8)_+)
       <= 8(Q-E).**                              (3)

This is unconditional and holds for every actual K and every v, irrespective of its order and the order or chromatic number of H. If K contains an original low vertex, take v low and the first sum includes ALL its original highs. If K consists entirely of highs, choose a minimum w root to minimize the missing weight, but do not assume any low must be present. For a high h in K which is tight to the residual (all its R neighbors in K) and q'>0, d_K=9+q', so f_h(d_K-8)=min(q,q'+1)+2q'>=3q'. Thus if v is low, each such h automatically consumes at least q+5q' over the eight trials, rather than just q+2q'. Other high deficits and contact terms are accounted in (3), not ignored. An exterior high with nine or more neighbors in K-v pays positive unless q=0 (impossible for original high). The actual critical core imposes these mandatory repeated-contact debits, without presuming global independent low dominators.

Under BK9/no K9, EVERY such K contains h with q'>0, and by choosing v different from h, (3) demands a positive part of the single original budget across the eight comparisons; it need not consume all of it. In particular (3) can still be feasible when Q-E is large or K has small high mass. It does NOT prove that a core is impossible.

## 4. Low-only alternative and exact limitations

Under BK9/no K9, the induced residual low graph R-H is 8-colorable (degree bound <=9, and lower max-degree cases by Brooks). Applying (2) to all residual lows yields
    sum_{h in H-A} f_h((d_{R-H}(h)-8)_+) <= 8(Q-E).
This may be combined with the actual contact distribution in the separate 8 trials, but must NOT be added to (3) as though the same eight X_j had both colorings. For surviving h, d_{R-H}(h)=9+q'-d_{H-A}(h), so the term is f_h((1+q'-d_{H-A})_+). Large high-induced residual degree can make this term vanish; planarity alone does not bound it uniformly.

The new critical-core inequality goes beyond the previous global dominating exchange bound by using genuine residual criticality rather than arbitrary independent families, paying actual repeated contacts in all eight root-deletion color classes. Next obligation is to exploit criticality plus original two-page geometry and |L|=Q+24+2shared to force a core with high mass/contact debit exceeding 8(Q-E), or prove a different global mechanism. Multiple cores and deletion roots make separate colorings; cannot aggregate their inequalities without a proof of shared payment. The main branch's 30v degree-target barrier remains relevant, so do not mistake this necessary accounting for a general three-palette degree-bound theorem. No change in universal upper bound, no priority claim.
