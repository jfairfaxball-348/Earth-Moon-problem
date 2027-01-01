# Joint three-palette high-star budget, replacing sequential ancestry

1 Jan 2027, 18:25 UK. **Universal bound remains 12.** New direct arbitrary-order obligation: optimize ALL three high-independent colour classes together, not a greedy sequence. Derive simultaneous high-star capacity and actual compatible exchange constraints in the single global optimum. BK used only for requirement of surviving high excess, not optimization.

## 1. Joint high packing and low extension

For arbitrary globally minimum biplanar non11-colourable G, define H={d_G>=13}, q(h)=d_G(h)-12, Q=sum_H q, L original d11. Choose disjoint independent sets A_1,A_2,A_3 of original highs maximizing total q(A) for A=union A_i, equivalently maximum weight 3-colourable induced subset of H. Extend each with low independent J_i so S_i=A_i union J_i are independent and pairwise disjoint. Among all choices of high-optimal A and its low extensions minimize

    E=sum_{h in H-S} q'(h),  q'(h)=(d_G(h)-|N(h) intersect S|-9)_+
        = (q(h)+3-t_S(h))_+,

where S=union S_i; then maximize |S|. Every outside low vertex has at least one contact to EACH S_i, otherwise it can join that class without hurting any objective. Every high h outside S has a contact to EACH A_i by primary weight optimality. Thus t_S>=3 for all exterior vertices; q'<=q and all original low vertices that remain have degree<=9. Conditional on BK9 and no K9, E MUST be positive: if zero then G-S is degree<=9 and 8-colourable, restore the three colours. This is an actual globally optimized joint selection in every hypothetical G, no chosen H size.

## 2. One common high-star routing, original excess and lost units

For ANY independent X subset H-A, and EACH i, let Y_i=N_{A_i}(X). Replacing Y_i by X in A_i preserves a 3-colourable high subset (other two classes unchanged). Hence sum_X q<=sum_{Y_i}q. Same inequality for every subset of X. Match all original q units of X to distinct actual adjacent owner capacity units in EACH of the THREE pairwise disjoint A_i, by Hall on copies. These three matchings coexist because their owner vertex sets are disjoint and have no conflicting constraints across palettes (they are capacity assignments, not additional colourings).

For every independent X of actually surviving highs (q'>0), let M=sum_X q', D_X=sum_X(t_S-3)=sum_X(q-q'). Then

    **4(M+D_X) <= Q.**

There exist M+D_X actual original high stars K1,3 centred at the demand units of X, one independently routed high leaf in each A_i, with distinct original capacity units, not only paths. If original q=1 everywhere these are vertex-disjoint stars. This charges ALL lost excess of the selected target vertices four-fold, and does not require stage compatibility or unequal intermediate targets. It is stronger than a sequential path statement in this DIFFERENT joint optimum. No inference that a star is induced: edges between leaves are allowed. Different independent X sets need not have compatible routings.

At equality Q=4(M+D_X), every original high belongs to X or one of the three owner sets, all their high capacity used, hence H is exactly covered by four independent sets. If equality Q=4M then D_X=0 also and every target has exactly three S neighbours. High weight optimality forces these to be one per A_i, no selected-low contacts. No claim this equality is impossible universally.

## 3. Actual global high-critical carriers

For EVERY high h outside A, A+h is not 3-colourable: otherwise increase primary q weight. Since A itself 3-colourable, each induced 4-critical core F_h of G[A+h] contains h. This holds simultaneously for the whole high exterior and all arbitrary overlaps. If h has exactly one neighbour in each A_i (in particular every surviving h with q'=q), F_h contains all three of those neighbours, and for every pair of palette labels they lie in one common component of the corresponding two-colour graph on A (otherwise swap one component to free a label for h). This is actual high-induced criticality, not inferred that the three owners form a triangle.

## 4. Full-state exact low and balanced-high exchanges

For any original low independent X outside S with no A_i neighbour, replace Y=N_{J_i}(X) in J_i by X. Does not affect high optimum. Let h range over H-A and set g_h=d_X(h)-d_Y(h), z_h=(t_S(h)-q(h)-3)_+ (covered surplus). Secondary optimality gives the precise common-state constraint for EVERY such X and each i:

    sum_{g_h>0} min(q'(h),g_h) <= sum_{g_h<0} (-g_h-z_h)_+.

Thus a low move improving residual high degree must cause at least equal actual deficit elsewhere, even with other palettes fixed. Moreover each unselected low x either has a high neighbour in EACH A_i (three distinct high contacts), or is available for at least one such low exchange. For a zero-loss high target h, all its low neighbours are outside S, so every such neighbour is of one of these two types. This is a shared geometric obligation for actual low coverage, not a sequential feasibility claim.

There is also a genuine joint high swap. Take ANY independent X subset H-S lacking neighbours in J_i, with Y=N_{A_i}(X) and q(X)=q(Y) (primary Hall-weight tight). Replace Y by X in S_i and A_i (keep all low extension and other classes). New S^* still feasible, same primary q. For unaffected exterior high h outside S and X define g_h=d_X(h)-d_Y(h) as above. Newly exterior owners y in Y have q^*(y)=(q(y)+3-d_{S^*}(y))_+; they see at least one high in each new A_j by primary optimality, hence q^*(y)<=q(y). Secondary optimality gives the exact inequality

    sum_X q'(x) + sum_{g_h>0} min(q'(h),g_h)
        <= sum_Y q^*(y) + sum_{g_h<0}(-g_h-z_h)_+.

If all x in X have q'(x)=q(x), then they have no selected-low neighbours, so applicability to every colour automatic. In that case q(X)=q(Y) cancels the full possible owner mass; any gained coverage of unaffected highs or any reduction in newly exterior owner excess must be matched by actual lost coverage elsewhere. This is an arbitrary-size joint exchange constraint from one optimizer. If original q=1 and all X survive, each x has precisely one high neighbour in each class, no low contacts; because X independent and full Hall, each Y_i has exactly |X| distinct owners and q equality, so all THREE such multi-swaps are actual admissible high swaps with this inequality. For arbitrary q the Hall-tight assumption is not automatically guaranteed; record slack rather than assume it.

## 5. What is not settled

Under BK the jointly optimum S leaves a high survivor. The star matching gives four disjoint original capacity accounts for each independent demand unit, and all successful primary-weight-tied swaps preserve the optimum constraints, but Q can grow with graph size. Need use the two original planar embeddings and full criticality to force the joint low-coverage/high-exchange inequality to fail or show no residual high survivor can exist. No proof of universal 3-set high elimination; such elimination need not hold for arbitrary noncritical biplanar graphs. Do not report conditional exchange mechanisms as all-order contradiction. Bound unchanged.
