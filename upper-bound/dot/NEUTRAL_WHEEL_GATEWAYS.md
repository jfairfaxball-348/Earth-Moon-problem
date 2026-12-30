# Neutral gateways of a clean wheel: actual list-lock structure

30 Dec 2026, 00:46 UTC. Continues [WHEEL_AFFINE_INTERACTIONS.md](WHEEL_AFFINE_INTERACTIONS.md), [AFFINE_CONNECTOR_CONSTRAINTS.md](AFFINE_CONNECTOR_CONSTRAINTS.md), and [STATIONARY_WHEEL_PACKING.md](STATIONARY_WHEEL_PACKING.md). The improved packing forces many nonstationary/nonclean roots in any arbitrary-size critical graph. This note analyzes the neutral activation cases where signed transfer vanishes. All statements are unconditional; below "critical" means a minimum biplanar non-11-colorable graph that can color the proper exterior of every nonempty patch.

## 1. Individual wheel activation barriers

Let W be a clean even wheel with p(center)=2, p(rim)=−1. An outside vertex u of degree d has t=d−10 (>=1), and k contacts to W. The aggregate weight is w=2*[center contact]−#rim contacts. If k>=t+1 and w nonzero, delete W plus u. Its available list has at least 1+k−t>=2 colors and the affine equation forbids at most one, so the patch reduces.

Hence in a critical graph an outside contact excess k>t is possible only at **exactly three contacts, the center plus two rim vertices**, with aggregate zero. This can be a slack gate only for d<=12. All nonneutral activation gateways (eligible after W is deleted) are tight k=t. For degree13+, k<=t automatically. For d=11 or12 the neutral triple is a real fixed-list obstruction in certain cases.

If the two neutral rim contacts are NONadjacent, a d<=12 neutral gate is reducible. Indeed u has >=2 colors. If W fails after choosing either of two distinct available colors c,d at u, all three contact lists must contain both colors or a bonus would remain. After choosing c, both rim-contact lists retain d, which in any actual clean-wheel lock must appear at adjacent rim vertices by WHEEL_AFFINE_INTERACTIONS §1. Contradiction. Thus at most one bad u color and extension. Any surviving neutral low gateway must touch the center and an ADJACENT rim pair.

## 2. A full neutral connector family

Let B be an arbitrary nonempty set of neutral connectors of original degree<=12, each adjacent to precisely the center and two distinct rim vertices of W; edges within B may be arbitrary. Fix any proper exterior coloring outside W∪B. Each connector u has residual list

    |L(u)| >= d_B(u)+2

(the lower bound is d_B(u)+3 when original degree11). Assume this patch fails to list-color. Because these connector lists have surplus>=2 relative to d_B, any proper assignment of colors to a subset of B extends to a proper coloring of B by elementary greedy coloring. Also one can delete any one fixed color from any subset of the connector lists and still greedily color B.

**(i) All proper B colorings use pairwise distinct colors.** Otherwise fewer than |B| distinct colors are removed from the center list, leaving a bonus there that pays W. In particular nonadjacent connectors have disjoint lists: prescribe a shared color at the two nonadjacent vertices and extend B greedily.

**(ii) Each color in L(u) occurs in both u-rim-contact lists and in the center list BEFORE B is colored, and nowhere else on the rim.** To prove, prescribe that color at u and greedily extend B. By (i) no other connector uses that color. If it were missing at one of u's three contact vertices, that vertex would retain an extra color and W could color. If it occurred at a rim outside u's two contacts, it would remain after removing the B colors, while absent from the residual center palette, violating the actual wheel lock classification. Also every W list before B is colored must have its exact degree lower-bound size, because any slack survives coloring B and pays W.

Group the neutral connectors by their unordered pair of rim contacts. Write X_e for a nonempty group, k_e=|X_e| and U_e=union_{u in X_e} L(u). Distinct groups have disjoint U_e by (ii), since one of the two pairs has a rim vertex outside the other. In fact for EVERY nonempty Y subset B,

    |union_{u in Y} L(u)| >= |Y|+1.                         (U)

Otherwise delete an arbitrary color from those lists and greedily color B; their distinct colors by (i) cannot fit. In particular |U_e|>=k_e+1.

For any proper B coloring, its assigned colors to X_e are k_e distinct elements of U_e. At least one unused color from U_e remains in both associated rim vertex lists, and no other group can remove that color. The actual wheel palette classification requires these two positions be adjacent. Thus every neutral pair e is an actual rim edge (even for a multi-hub family).

At a rim vertex v, its augmented list has exact size 2+sum_{e incident v}k_e. It contains all the pair-group unions for those incident edges, and these are disjoint. If two distinct groups meet at v, both unions must be of exact size k_e+1. Furthermore, in any proper B coloring, the two corresponding residual group colors at v occur at DIFFERENT neighboring rim positions. The doubled matching lock is impossible, so the wheel must use the edge-palette pattern. Therefore EVERY group in the family (even elsewhere on the rim) has

    |U_e|=k_e+1

in that case: every unused group color lies on its edge and there is exactly one color per rim edge, so |U_e|−k_e=1.

**(iii) Equality groups are isolated cliques, with identical lists.** Suppose |U_e|=k_e+1. If a group vertex u has s>=1 nonneighbors Y in its own group, then d_{X_e}(u)=k_e−1−s and |L(u)|>=k_e+1−s. By (i) all lists on Y are disjoint from L(u), but (U) requires their union size>=s+1 in a complement of size<=s. Contradiction. Hence X_e is a clique. Every member therefore has |L(u)|>=k_e+1 (all other group members adjacent), so L(u)=U_e and it can have no neighbor in B outside its own clique, since that would increase the list lower bound above k_e+1. Original degree11 is also impossible for an equality-group member because its list would have one further color. Thus equality groups consist entirely of original degree12 vertices.

Consequently if TWO neutral connector groups occupy consecutive rim edges, every group is an isolated clique of degree12 vertices with a common (k_e+1)-color palette; groups mutually anticomplete. The whole patch produces an edge-palette lock with its group colors removed. The graph on group X_e, center, and the two adjacent rims is K_{k_e+3}, all original low vertices, so if the repository's reviewed no-low-K8 theorem is used then k_e<=4 (not necessary for anything else here).

## 3. Sharpness and a potential enlarged-region mechanism

The structural constraints above are real and sharp at the local list level. For clique bundles X_e on some rim edges, assign each group a private (k_e+1)-color edge palette, assign each unsubdivided/unbundled rim edge its own one color, set a rim list to union of its two adjacent edge palettes, and give the center their full union. Any proper group coloring removes k_e colors of each bundle palette, leaving exactly one on each rim edge; the remaining wheel is its edge-palette lock. In particular simply deleting neutral gateways does not automatically produce a paid region.

However if at least two bundle edges share a rim vertex, this geometry rules out the doubled-matching pattern for ANY uncolorable exterior lists. Then the equality-group characterization proves a stronger **any-extra-color payment lemma** for the entire extended region W∪B: if any member's actual exterior list exceeds the ordinary baseline bound, the region can be colored. For W vertices this follows from the original wheel payment after B coloring. For a bundle vertex it would contradict |U_e|=k_e+1 and the forced isolated clique degree. Thus such an enlarged neutral-wheel region has nonzero *list-payment ability everywhere*, even though a simple signed-path transfer p at some neutral gateways is zero.

This additional claim is restricted to bundle families with two distinct overlapping rim edges. If all bundle edges are disjoint, the doubled-matching obstruction can instead use a private (k_e+2)-color palette for each matched edge group, identical lists of size k_e+2 at its rim endpoints, and any proper bundle coloring leaves two shared colors. Bundle vertices can even have an extra color while the wheel remains locked; a generic claim that any extra at any neutral gateway pays would be false.

## 4. Next all-order obligation

In a true critical graph, negative-transfer activation gates of disjoint rim-only wheel families interact under the affine hub theorem; neutral low gateways either have consecutive paired contacts forming these clique-bundle/rainbow locks or permit a reduction. Try to enlarge free regions through overlapping bundle edges, retaining list-payment at all vertices, and charge dormant disjoint-matching neutral bundles to center/opposite-page degree budgets. Still must force clean wheels or some replacement core near the weighted-minimum 11–12 defect in the presence of arbitrary high vertices. No universal upper-bound claim.
