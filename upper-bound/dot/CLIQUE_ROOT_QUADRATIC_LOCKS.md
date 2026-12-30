# Quadratic invariants of one-low-root clique locks

30 Dec 2026, 02:58 UTC. Complements [COMMON_LOW_PALETTE_CLASSIFICATION.md](COMMON_LOW_PALETTE_CLASSIFICATION.md), [QUADRATIC_INVARIANT_DUAL_REPAIR.md](QUADRATIC_INVARIANT_DUAL_REPAIR.md) and the new low-terminal exclusions. Targets stationary singleton roots whose even page link is a CLIQUE (not an ordinary free wheel). Arbitrary graph order.

Let D be a clique of l+1 vertices in a hypothetical minimal non-11-colorable G, one original degree11 vertex x, all l others original degree12. For J=G−D, write A=N_G(x)−D (size m=11−l), B_y=N_G(y)−D (size m+1) for each other y. In EVERY proper 11-coloring of J, Hall failure for D has either:
1. all l rim vertices' lists are identical of size l−1 (the l-subset Hall failure), hence ALL B_y rainbow with the same m+1-color palette; no constraint on A needed;
2. whole clique Hall failure, center list exactly l, all other lists subsets thereof. Thus A rainbow m colors, and each B_y multiset equals that rainbow palette plus ONE additional color (which may repeat one of the palette colors).

Indeed subsets of size≤l−1 cannot fail because every rim list size≥l−1 and x list≥l. If a subset of size l fails it is all rim vertices. Full size l+1 fails only if union≤l, giving 2.

For any pair y,z define sums A1=sum_{u∈A}X_u and B_{y,j}=sum_{u∈B_y}X_u^j. In both alternatives we obtain the actual quadratic invariant on J

    B_{y,2}−B_{z,2} = (B_{y,1}−B_{z,1})(B_{y,1}+B_{z,1}−2A1).

Alternative1 both differences zero; alternative2 write B_{y,1}=A1+c_y, B_{z,1}=A1+c_z and B_{y,2}−B_{z,2}=c_y²−c_z². This gives a FAMILY of quadratic invariants for each such clique, including l=4 or6 even-link K5/K7, without a non-Gallai region or original second low11 vertex.

## Exact identically-zero exception

The polynomial for y,z is identically zero iff either B_y=B_z, or BOTH contain all of A (and since sizes m+1 each is A plus one vertex). To see write f(B)=sum_{B}X_u²−(sum_B X_u−sum_A X_u)², and compare f(B_y)=f(B_z). Diagonal coefficients at an A vertex are +1 if it is in B, −1 otherwise; so both B intersect A in same I. Let T=A−I and U_y=B_y−A,U_z=B_z−A, equal size |T|+1. If T nonempty and U_y≠U_z, a cross coefficient between t∈T and u∈U_y−U_z is +2 in f(B_y), zero in f(B_z), impossible. If T empty, U each singleton, and no cross term remains, so f identical.

Hence unless SOME nonzero quadratic invariant survives on J, either all B_y are equal (rim vertices true twins in G), or all B_y contain A. The latter says each of x's other neighbors is adjacent to ALL of D. For l=6 this is already impossible: K7 joined to three independent vertices (subgraph of the supposed join; extra edges can be deleted) is nonbiplanar by the repository's independently checked K10-minus-triangle obstruction. Also when this is specifically a full even layer link and x has all l spokes to it in one page, all m other spokes in other page, the bipartite edges between A and E plus the x spokes (x belongs to A side in first page and E side in other) number lm+l+m=41 for l6,m5, exceeding twice planar bipartite bound 2(2*12−4)=40. The l4 case has 39, not excluded by this count.

This is a sharp algebraic alternative, not yet a proof that the J exterior is 10-colorable/low-only, or that the true-twin cases are impossible. If J does become a 10-colorable K8-free max12 low-only terminal, the previously proved no-quadratic theorem forces the exact twin/common-neighborhood alternatives instead of an arbitrary signed defect. The goal is to combine these clique-lock invariants with the actual global degree11 source packing, not to enumerate orders.
