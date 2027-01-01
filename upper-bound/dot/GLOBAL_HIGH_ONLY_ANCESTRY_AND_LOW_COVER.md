# High-only ancestry with loss accounting and optimal low coverage

1 Jan 2027, 17:25 UK. **Universal bound remains 12.** Direct arbitrary-order target: make high-excess transfer charge all lost units as well as surviving units, and use freedom of low independent extensions to force further high depletion. Arbitrary G,H. Unconditional optimization and accounting; BK-dependent survival explicitly marked.

## 1. Stronger high-only weight, arbitrary low extensions

Use the prior degree targets B_j=12-j, q_j(v)=(d_{R_j}(v)-B_j)_+. Instead of weights q+1 on high and boundary vertices, choose a maximum total q_j-weight independent subset A_j of H_j={q_j>0}. Extend A_j with any maximal independent J_j among available low vertices in R_j anticomplete to A_j; I_j=A_j union J_j is maximal (every excluded high already adjacent to A_j by positive-weight optimality). Set R_{j+1}=R_j-I_j. This leaves the entire choice of low extension free without compromising high weight optimality or q_{j+1}<=q_j.

For ANY independent X of surviving original stage-j highs, even vertices that become non-high after this removal, Y=N_{A_j}(X), exchanging X for Y inside H_j proves
    sum_{x in X} q_j(x) <= sum_{y in Y} q_j(y).
For EVERY subset of X, same inequality. Thus FULL old excess units, not just surviving ones, match by Hall to distinct actual adjacent removed high excess units. If X subset H_{j+1}, then q_j(x)-q_{j+1}(x)=t_j(x)-1, where t_j counts ALL actual I_j contacts, so
    sum_X q_{j+1} + sum_X (t_j-1) <= sum_Y q_j.
The repeat-contact loss is exact and these extra units must also have distinct preceding owner capacity. Contrast previous q+1-weight transfer, which only routed surviving units and gave stronger per-owner contact expression but less freedom over low extension. Do not conflate the two optimizers.

## 2. Backward full-capacity expansion accounts for lost units across the entire ancestry

Fix independent Z_s subset H_s, M_s=sum_{Z_s}q_s. For j from s-1 down to0, apply the preceding Hall theorem to the independent Z_{j+1} (if j+1<s this is a subset of I_{j+1}, hence independent in R_j as well). Route ALL q_j units of those vertices into distinct capacities of A_j, and let Z_j be the owners actually used. Then Z_j is high, independent, and M_j=sum_{Z_j}q_j satisfies
    M_j >= M_{j+1}+D_{j+1},
    D_{j+1}=sum_{v in Z_{j+1}}(q_j(v)-q_{j+1}(v))
           =sum_{v in Z_{j+1}}(t_j(v)-1) >=0.
The selected owners may have unused capacity; in the next earlier stage we route their FULL previous demand, not only units used by the later stage. All Z_0,...,Z_s lie in distinct original independent deletion stages (Z_s in surviving graph), and q_j<=original q_0. Therefore

    **Q >= sum_{j=0}^s M_j >= (s+1)M_s + sum_{j=0}^{s-1}(j+1)D_{j+1}.**

This simultaneously charges repeated independent-set contacts at every actual ancestry vertex, weighted by the number of earlier stages to which that old excess must also trace. It does not count unrelated targets or add separate feasible exchange states. Any unused owner capacities produce further nonnegative slack.

Additionally if equality Q=(s+1)M_s, every original high unit is in these stage owner sets, q_j=q_0 at all included vertices, all M_j=M_s and all D=0. Thus all original H partition into the s+1 independent sets Z_j. Conditional on BK9/noK9, H is not 3-colourable, hence for s<=2 equality impossible for a nonempty independent set of surviving high vertices:
    Q >= (s+1)M_s +1.
The more detailed weighted-loss bound still holds; do not add +1 to it automatically when D>0. If s=3 and Q=4M_s, H is 4-colourable and every original high vertex in stage j has exactly one neighbour in each previous I_i, because its q never decreased; all such unique previous neighbours must lie in H whenever it survives high (positive-weight A_i dominates it). This forces an exact directed layer structure in the equality case, not a proof it is impossible. Q may grow without bound.

## 3. Optimize the freely selectable low extension in the SAME state

Fix A_j as above. Available low vertex set P is R_j-H_j minus all neighbours of A_j. For each high h outside A_j, let a_h=|N(h) intersect A_j|>=1, and r_h=(q_j(h)+1-a_h)_+. For independent J subset P, write b_h=|N(h) intersect J|. Then actual next surplus at h is (r_h-b_h)_+. Every low vertex that survives full maximal I_j has q_{j+1}=0, so minimizing sum of next high excess is exactly maximizing the capped coverage potential
    F(J)=sum_{h in H_j-A_j} min(r_h,b_h).
Choose J maximizing F, tie maximum cardinality, so J maximal in P, and I_j maximal in R_j. The high-only Hall/ancestry deductions remain valid, regardless of this additional choice.

For every independent X subset P-J, Y=N_J(X), the balanced-cardinality restriction is unnecessary: J-Y+X independent and does not change A_j or its high objective. Define g_h=d_X(h)-d_Y(h), residual q'_h=(r_h-b_h)_+, oversupply z_h=(b_h-r_h)_+. Exact difference in F yields simultaneous inequality

    sum_{h:g_h>0} min(q'_h,g_h)
        <= sum_{h:g_h<0} (-g_h-z_h)_+.

Any gain in previously unfinished high requests must be paid by actual new deficit at other high vertices, after subtracting already redundant low contacts. This holds for EVERY independent proposed low exchange, arbitrary size, in ONE optimal actual state. It is not an assertion that choices from distinct X are simultaneously compatible.

In particular if q_j=1 for all current highs, any survivor has exactly one selected high owner and zero selected low neighbours. Among high h with r_h=1 let U denote uncovered requests, C covered. For every available low x outside J, the singleton exchange implies the exact count
    |N(x) intersect U| <= |{h in C: N_J(h) subset N_J(x), x notin N(h)}|.
Every uncovered target contacted by x is a gain, and an old covered target can be lost only when ALL its low cover vertices are adjacent to x and h itself misses x. More generally for an arbitrary independent X, each newly covered target requires an actual distinct lost covered-target unit in the matching numerical budget. This identifies the real low-choice obstruction; it cannot be paid by over-covered targets whose remaining cover is not deleted.

## 4. Remaining universal obligation

The high-only choice permits all low coverage optimization while routing full old high excess (including the losses) to one compatible ancestry. Conditional BK9/noK9 still requires H_3 nonempty. No proof that three stages suffice to remove all excess or that the exact capped coverage inequality is impossible in an arbitrary critical biplanar graph. Need use the two page embeddings to force independent low exchange gain without equal loss, or derive a contradictory global high ancestry and original L charge. Do not claim the strict bound in the equality case proves 11. Current universal bound unchanged.
