# Signed block-incidence capacity for one-anchor defect transfers

30 Dec 2026, 15:23 UTC. Extends singleton transfer to arbitrary Gallai root components using exact block palette equations. All-order, any Gallai tree size. This is a bound on actual recoloring failures, not on candidate graph order.

Let X be the minimum discrete rank level in a minimum bad G, so all vertices of X are degree11. Let U=G-X. Each connected component C of X is a Gallai tree. Color U properly with eleven labels. Every v in C has exactly d_C(v)+d_U(v)=11. Fix an upper anchor u currently colored a, and assume C is initially extendible from this U coloring. For each alternative label b!=a that can recolor u properly within U, call b a *bad transfer to C* if that recoloring (and no other change in U) makes C uncolorable.

## Theorem

For singleton C, at most one bad alternative b is possible, as in MINIMUM_RANK_SINGLETON_DEFECT_TRANSFER. For nontrivial C, let M be its vertex/block incidence matrix, r_B=chi(B)-1, and T=indicator vector of neighbors of u in C.

1. If at least two distinct alternatives are bad transfers, T belongs to the column span of M. Its unique block-coefficient vector t satisfies t_B in {-1,0,1}.
2. If T is not in that span, at most one alternative can make C bad.
3. If u contacts C and at least two alternatives are bad, the count of such alternatives is at most

    min_{B:t_B=1} (r_B+1-p'_a(B)) <= 8,

where p'_a is the block membership vector of label a after recoloring u (same for every bad alternative). The minimum is taken over a nonempty set. If a positive t-block is an odd cycle, capacity <=3; if a positive t-block is K2, capacity <=2. NoK9 ensures r_B<=7. The bound counts actual distinct alternative colors at a single u, not distinct upper anchors.

### Proof

Let l_c(v)=1 iff c is available in the original list at v, for every color c. For any bad recolor b, all higher contacts at every v must be rainbow after the move; otherwise a list surplus would color connected C. In particular b is absent from the other anchors at every affected v, hence originally available at all vertices of T. The changed indicators are

    l'_b=l_b-T,
    l'_a=l_a+A,

where A indicates affected vertices at which u was the unique a-colored anchor. Other colors unchanged. A is fixed, independent of b.

Write block palettes of a bad list assignment as binary block vectors p'_c with M p'_c=l'_c. If there are two distinct bad alternatives b1,b2, then for every color c!=a, at least one of those recolorings does not alter l_c. Thus every original l_c, c!=a, has a unique binary solution p_c to M p_c=l_c. The vector l'_a has a unique binary solution p'_a. Each candidate b has binary solution p'_b to l_b-T. Subtract to obtain

    M(p_b-p'_b)=T.

By independent columns, t=p_b-p'_b is the same for every bad b, with entries in {-1,0,1}. Since T is nonnegative nonzero, at least one t_B=1. For such B, every bad b satisfies p_b(B)=1 (p'_b(B)=0). For any one bad alternative, sum of its post-recolor block palette indicators is r_B by the degree-list characterization. Replacing just p'_b with p_b adds t_B, so

    p'_a(B)+sum_{c!=a} p_c(B)=r_B+t_B.

At each positive block this is r_B+1, and the number of bad labels among the c!=a cannot exceed r_B+1-p'_a(B). QED. Column independence proof and list characterization see RANK_TIER_COMPONENT_PERMUTATIONS.

## Signed-contact structure forced by multi-alternative failure

For a block B with noncut vertices, T is constant on them (each has row selecting only B). Thus either u contacts all noncut vertices or none of them. Any partial end-block contact immediately gives capacity at most1. A negative block t_B=-1 cannot have a noncut vertex, since T>=0. Every vertex of a negative block must belong to at least one positive block to compensate its negative coefficient. These positive supporting blocks are distinct for distinct vertices of the negative block because distinct blocks share at most one vertex. For a positive K8 block, u cannot contact all eight vertices (would create K9). If a cut vertex in this block is not contacted then the sum of other incident coefficients there is -1, forcing a negative block; hence the multi-transfer pattern necessarily branches into compensating positive blocks. All conclusions apply to exact induced C, including arbitrarily many block-tree branches.

## Application to a minimum-color-defect state

By coloring G-x for a root x∈X, there exists a coloring of U with exactly one bad Gallai X-component C0 (the one containing x), all other components extend independently. For an anchor u of C0, consider the subset of allowed one-vertex recolorings that repair C0. Each must create a bad component elsewhere, else G extends. For each other adjacent C, at most one such choice can transfer failure unless its actual contact indicator lies in the block-incidence span; otherwise the above exact capacities bound it. Therefore

    #repair alternatives at u <= sum_{other C adjacent u} transfer_capacity(u,C),

where singleton/partial-block contact capacity1, and general capacity<=8 (or finer signed positive-block minimum). This is a necessary local constraint on actual critical upper colorings. It handles arbitrarily large Gallai root forests without assuming a single-vacancy trajectory exists; one recoloring can create several defects.

Unknown: force enough repair alternatives at boundary anchors (d_U<=11), and use full root-component/planar geometry to exceed these capacities globally. This result provides a concrete finite-color, arbitrary-length transfer calculus, not a proof of the universal upper bound.
