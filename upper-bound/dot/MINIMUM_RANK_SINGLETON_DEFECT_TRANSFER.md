# Minimum-tier singleton defect transfer and shared-anchor inequality

30 Dec 2026, 15:21 UTC. Direct actual coloring mechanism at arbitrary order, not a graph-order search. Applies if minimum harmonic tier X is independent; then all its vertices are singleton degree11 roots and higher graph U=G-X is connected in either triangulation. The cut-permutation method alone is unavailable, but individual boundary recolorings give exact transfer obligations.

Let G vertex-minimal non-11-colorable biplanar, X the independent minimum integer tier, U=G-X. Every x in X has all eleven neighbors at level1; for any anchor u in N(X), its degree in U is <=11 because all U neighbors are same/higher level and A(u)<=11. Every x is uncolored from an arbitrary proper coloring of U iff its upper neighbors use all eleven distinct labels.

Fix x in X. By criticality there is a proper 11-coloring of G-x, hence a coloring of U with x the unique rainbow/bad root: all other roots have a repeated neighbor label (otherwise they could not be colored). Let a(u) denote the number of alternative labels (different from current c(u)) available for recoloring u **within U**. For u in N(x), every such recoloring repairs x (its neighbors were rainbow, so the new label duplicates another anchor).

But after the recoloring some other root y must turn rainbow, or U could be extended independently to every root and contradict bad G. For any y that turns rainbow under a single recoloring u: a→b, necessarily

- y is adjacent to u;
- y's prior eleven upper labels consist of exactly one double color a, one absent color b, nine other singleton colors;
- one of the two a-neighbors is u.

In particular a fixed y can serve as a newly rainbow root for at most ONE pair (u,b) among all choices of u∈N(x), alternative b: its missing color determines b and its doubled color determines u uniquely because N(x) is rainbow. This remains true when a single move creates several new bad roots.

Thus choosing one witness y for each pair gives an injection. Define T_x=(union_{u in N(x)} N_X(u)) minus {x}. Then

    |T_x| >= sum_{u in N(x)} a(u) >= sum_{u in N(x)} max(0,10-d_U(u)).

Stronger exact shared-contact inequality: let dup_U(u)=d_U(u)-#distinct neighbor labels of u in U (=d_U(u)-10+a(u), nonnegative). For each y in T_x let t_y=|N(y) intersect N(x)|, at least1. Counting incidences gives

    sum_{y in T_x} (t_y-1)
     = sum_{u in N(x)} [d_X(u)-1] - |T_x|
     <= sum_{u in N(x)} [d_G(u)-11-dup_U(u)]
     <= sum_{u in N(x)} (d_G(u)-11).

Consequences:

- Any original degree11 anchor u must have dup_U(u)=0, and every other root adjacent to u is required to pay one of u's alternatives, in the sense that u's incident roots must include distinct transfer targets for each available alternative. There are exactly d_X(u)-1 such other roots and a(u) cannot exceed this by the above injection restricted to u. Since d_G=11, equality holds. Thus no such other root can pay another anchor's transfer in this coloring.
- If ALL eleven neighbors of x have original degree11, then no y!=x in X may share even two anchors with x. All other roots adjacent to those anchors are transfer targets, with unique missing and doubled colors. This is a structural consequence independent of which proper coloring of G-x is used.
- If some u has original degree12, any U color duplication at u consumes part of its sole incidence slack. Across all x anchors, the allowed common-root redundancy is paid only by original degree excess minus actual U neighbor-color redundancies.

No guarantee that any move produces exactly one newly bad root, so a vacancy path need not exist; a move fixing x may create multiple other bad roots. The distinct-target inequality remains valid without assuming such a path. It is weaker than universal repair but turns local recolor attempts into concrete inter-root constraints and uses the harmonic fact that even original high boundary vertices have d_U<=11.

Compare MINIMUM_RANK_CRITICAL_CUT_CAPACITY for disconnected upper graph or non-singleton root components; applying this injection outside the independent case requires an exact Gallai palette transfer classification rather than mere repeated-neighbor criterion. No universal upper-bound change.
