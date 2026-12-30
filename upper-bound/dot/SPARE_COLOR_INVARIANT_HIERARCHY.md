# Spare-color derivative hierarchy and clique-supported invariant tensors

30 Dec 2026, 02:13 UTC. Strengthens [GENERAL_INVARIANT_DESCENT.md](GENERAL_INVARIANT_DESCENT.md) and [WEIGHTED_COLOR_INVARIANTS.md](WEIGHTED_COLOR_INVARIANTS.md). Unconditional; statements concern arbitrary-size graphs. The central benefit is a stronger stopping condition for arbitrary-order polynomial descent, and a structural necessary condition on all possible low-degree descendants.

Let H be r-colorable, C a fixed palette of k≥r labels, and P a nonzero polynomial vanishing on every proper C-coloring. For any reserved label a∈C and vertex v define the divided difference

    Δ_{v,a}P = [P(X)−P(X with X_v=a)]/(X_v−a).

This is a polynomial of degree at most deg P−1. It vanishes on every proper (C−{a})-coloring: that coloring and its one-vertex recoloring v→a are both proper C-colorings, and the denominator is nonzero. If P has positive degree in X_v then Δ is not identically zero. Repeat with distinct spare labels down to r colors. This establishes:

* If I_r(H)=0 (the weighted equal-color-class invariant space), every nonzero invariant on k colors has degree at least k−r+2. Indeed a nonzero invariant of degree≤k−r+1 can be reduced by at most k−r successive divided differences to a nonzero constant or affine linear polynomial. Constants cannot vanish on a nonempty coloring space; permuting the r labels of a proper r-coloring forces equal weighted sums for any nonzero affine linear invariant. (For k−r+1 exact, choose variables along a top monomial.)
* In particular if H is vertex-critical r-chromatic but not K_r, then I_r(H)=0 as proved in WEIGHTED_COLOR_INVARIANTS, so NO degree≤k−r+1 invariant on k colors exists. For k=11 this rules out a nonzero quadratic on *any* 10-critical noncomplete graph and a nonzero cubic on any 9-critical noncomplete graph, not just graphs colorable with 9 or 8 respectively. This is a rigorously stronger terminal target than the chromatic bound alone.
* More generally if all invariants of degree≤s on r colors are zero, the same holds through degree k−r+s on k colors.

## Top-degree coefficient slices and clique support

Consider the borderline degree d=k−r+1≥2. Write c_α=[X^α]P for total degree d. For every multi-index β of degree d−1, repeated divided differences in its variables (using distinct spare labels, repetitions of variables allowed) produce a linear invariant on r colors whose weight vector is exactly

    w^β_v = c_(β+e_v).                                                        (1)

The top-degree action drops one exponent in each selected variable, with no factorial. Consequently all such slices belong to I_r(H).

Moreover any nonzero top monomial of P has clique support. If its support contains nonadjacent u,v, allocate d−1 spare labels to the exponent demands α_w, with one spare shared by u and v and all other spare slots disjoint. As u,v are nonadjacent, every assignment from each vertex's base r-color label plus its allocated α_w spare labels is proper. Lagrange coefficient interpolation at these sizes α_w+1 contradicts c_α≠0. Hence support is clique. This is not merely a condition on pairwise coefficient signs.

**Rank-one obstruction.** If I_r(H) has dimension one, spanned by nonzero w, every slice (1) is a multiple of w. Symmetry across α implies any c_α with a zero-weight coordinate in its support is zero, and otherwise c_α / product_v w_v^α_v is one fixed scalar (use adjacent unit transfers in multi-index simplex, with w entries nonzero). Thus top P is a nonzero scalar times complete homogeneous polynomial h_d(w_v X_v). Since d≥2, all pairs of distinct vertices in supp w occur in some nonzero top monomial and must be adjacent. A nonzero invariant supported on a clique must have exactly r nonzero vertices (its support vertices all have distinct colors, sum per class s; if s=0 all weights would vanish); therefore H contains K_r. If H is biplanar and r≥9, impossible. In particular a minimum r-invariant carrier with a current degree-(r−1) vertex (whose invariant space is rank one by earlier lemma) has no degree-(k−r+1) invariant on k colors. No assumption on its order or high degrees.

## Quadratic specialization (k=r+1)

Write P=constant+sum_v l_v X_v+sum_v α_v X_v²+sum_{u<v} β_uv X_u X_v. By clique support β_uv=0 for nonedges. Slice v yields the symmetric matrix row

    w^v_v=α_v, w^v_u=β_uv  (u≠v).

Each row is in I_r(H). In every proper r-coloring, the row's own color class has only the diagonal α_v, so each of the other r−1 classes has sum of incident β weights equal to α_v (and l_v=−α_v sum_{c∈C}c, from the exact difference formula). Equivalently W times every color-indicator vector equals its diagonal vector. Thus a genuine quadratic invariant is a symmetric edge+diagonal supported matrix whose image lies in the linear-invariant space, not an arbitrary signed quadratic. This is a strong restriction once that space is small.

**Triangle saturation of every nonzero off-diagonal.** If β_uv≠0, in EVERY proper r-coloring of H the common neighborhood N(u)∩N(v) contains a vertex of EACH of the r−2 colors different from the colors on u,v. Proof: fix an r-coloring with spare a, and let v have label b, u label e. Suppose there is another label d for which no d-colored neighbor of v is adjacent to u. Let T be all d-colored neighbors of v. It is independent, and T∪{u} independent by assumption. Recolor T to spare a, and compare with recoloring T∪{u} to spare a. Both resulting k-colorings are proper. In both v can now recolor to d. The divided difference of P at v between b and d must be zero in both colorings. Its values differ by exactly β_uv(a−e), impossible since a≠e. Hence common palette condition. For r=10 this forces at least eight common neighbors of every nonzero edge of the quadratic tensor, and all eight colors occur in EVERY 10-coloring. For r=3 it excludes nonzero quadratic invariants on triangle-free 3-colorable graphs: no off-diagonal survives, and row sums then force all diagonal entries zero.

For biplanar r=10, diagonal weights force at least nine neighbor-color classes, and any nonzero off-diagonal forces at least eight common neighbors. This may be combined with the existing biplanar common-low classification and source geometry; it is an arbitrary-size restriction, not yet a proof that W must vanish. Need handle high common neighbors, rank>1, and 11-chromatic exterior stages where no color is spare.


## Stronger two-endpoint recoloring and low-degree charge

For a nonzero β_uv, consider any proper (r+1)-coloring of H−{u,v}, and available lists L_u,L_v. If each has size≥2 and their union size≥4, they contain disjoint two-element sublists (Hall). The four choices are then all proper extensions of the edge uv and the mixed divided difference extracts β_uv≠0, a contradiction. Thus whenever both lists have ≥2 choices, their union has ≤3 choices.

In a fixed proper r-coloring of H with spare a, write b,e for colors of u,v. For each of the r−2 remaining colors i let U_i,V_i be its neighbor subsets at u,v. For DISTINCT i,j among those colors, there must be an edge between U_i and V_j. Otherwise recolor U_i∪V_j to the spare a after deleting u,v (the union independent), making {b,i} available at u and {e,j} available at v; these are disjoint pairs, contradiction. This is an ordered constraint for each pair i≠j, far stronger than asking merely that the common neighborhood has all r−2 colors. For r=10 it forces 56 ordered color-pair witnesses; one physical edge contributes to at most two, so at least 28 such edges in the union of the other-color boundary vertices. Each pair also has a nonempty common color class by the preceding triangle-saturation proof.

Call i clean if U_i=V_i={w_i}. The clean vertices are pairwise adjacent by the ordered constraint and form a clique with u,v. There are at least

    (r−2) − (d_H(u)−(r−1)) − (d_H(v)−(r−1))
    = 3r−4−d_H(u)−d_H(v)

clean colors (each extra neighbor beyond the one common vertex per color can spoil at most one). For r=10 in a biplanar graph this gives d_H(u)+d_H(v)≥20 on every nonzero off-diagonal, since sum≤19 forces ≥7 clean common vertices, hence K9 with u,v. If current d_H(u)=d_H(v)=10, there are at least 6 clean common vertices forming a K8 with u,v. If all eight vertices have original low degrees in the minimum Earth–Moon counterexample, the previously established no-low-K8 theorem rules it out. The bound is independent of the order of H and does not require maximum degree bounds on other vertices.

More generally, if I_r(H) rank>1, every nonzero edge in its quadratic lift must satisfy these high-common-palette and ordered-witness constraints in EVERY r-coloring. This gives a definite geometric target: force a nonedge in a top coefficient, or a support edge whose two endpoint neighborhoods cannot support the ordered witnesses. No claim all such support edges are excluded.


## Diagonal activity forces high degree; exact degree-12 case (r=10)

If α_u≠0, then in every r-coloring of H every other color class has at least one support neighbor v with β_uv≠0. In particular at least r−1 colors occur in N(u). A singleton-color neighbor necessarily has β_uv=α_u and is therefore in the support. By triangle saturation, every support neighbor is adjacent to every singleton-color neighbor of a different color. Thus the singleton-color neighbors form a clique and all support neighbors from other classes are complete to it.

For r=10 and d_H(u)≤11, there are at least 18−d_H(u)≥7 singleton-color neighbors. If there is any nonsingleton color, choose its support neighbor and obtain K9 with u and seven singletons; if all colors singleton there is K10. Consequently **in a K9-free 10-colorable graph, the diagonal of every quadratic 11-color invariant is zero at every current degree≤11 vertex.**

At d_H(u)=12, nonzero diagonal requires exactly six singleton colors and three double colors (any more singletons yields K9). Let S be six singleton neighbors. Each double class must have exactly one support vertex a_i and one zero-edge-weight vertex b_i: if both supported in one class, any support vertex in another double class sees some member of that class by triangle saturation and creates K9 with u,S. The three a_i are pairwise nonadjacent for the same reason. All a_i are adjacent to u and S, and to b_j for j≠i (triangle saturation). Thus row u has exactly ten nonzero weights, all equal to α_u, on the fixed set {u}∪S∪{a_1,a_2,a_3}; that set is rainbow in every 10-coloring, and induces K7 joined to an independent triple. This is a precise degree-12 diagonal structure. If all these vertices have original low degrees in a minimum Earth–Moon counterexample it contains a forbidden low K8. Hence in the original graph diagonal activity on a low vertex of residual degree12 forces at least one high vertex in the singleton clique or every a_i high.

If all diagonals vanish, every nonzero edge belongs, in every r-coloring, to a nontrivial signed bicolored support component of minimum degree≥2: the row sum to each other color is zero, so a support neighbor requires another neighbor of that color with compensating nonzero weight. Hence it lies in a component containing an even cycle (not necessarily the edge itself on a cycle). In fact any support edge cannot be a bridge of its bicolored support graph: summing zero row sums over one bipartition side minus the other within a component after removing the bridge leaves exactly the bridge weight, contradiction. Every support edge is therefore on some bicolored even cycle. Along a cycle of support edges and a fixed other color, triangle saturation gives common neighbors at each link; if at a cycle vertex there is only one neighbor of that other color, the same vertex serves both links. This is an arbitrary-length track constraint. At max degree12, each cycle vertex has at least eight other neighbor colors and two support-cycle contacts, leaving at most two surplus contacts for changing the tracks. Needs a global planar/criticality argument, not just checking short cycles.
