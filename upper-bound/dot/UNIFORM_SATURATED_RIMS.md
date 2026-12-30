# Uniform saturated rainbow rims: affine payment beyond clean wheels

30 Dec 2026, 01:18 UTC. A new generalization of actual even-wheel lock and affine transfer to NON-wheel chorded rims. Combines [COMMON_LOW_PALETTE_CLASSIFICATION.md](COMMON_LOW_PALETTE_CLASSIFICATION.md), [RAINBOW_LOCK_SCC.md](RAINBOW_LOCK_SCC.md), and [AFFINE_CONNECTOR_CONSTRAINTS.md](AFFINE_CONNECTOR_CONSTRAINTS.md). Unconditional, uses degree-choosability theorem for connected non-Gallai graphs. Arbitrary-order region theorem, not enumeration of graph orders.

## Uniform saturation theorem

Let J be a connected degree-list-colorable graph on l vertices (in particular any connected non-Gallai graph). Let R_v be the maximum clique order of J containing vertex v. Let W be the cone x∨J, and give x lists of size at least l and each rim vertex v lists of size at least d_J(v). These are exactly appropriate baseline lower bounds in G when original d_G(x)=11 and d_G(v)=12 on the rim. Suppose

    2e(J) >= sum_{v} R_v.                               (S)

If strict, W always list-colors. If equality, W list-colors whenever ANY vertex has one extra list color (beyond the stated baseline). Moreover for any uncolorable assignment in the equality case:
* All lists have exact baseline sizes; every proper rim coloring is rainbow using exactly the l center colors.
* Name the colors by any such baseline rim coloring. For every v, its list is closed-neighborhood baseline labels minus ONE missing outgoing label. Every incoming allowed-neighbor set at v is a maximum-size clique in J[N(v)].
* Consequently the rim occurrences of a color (including its baseline owner v) constitute a clique of size exactly R_v. Any two nonadjacent rim vertices have disjoint lists.

### Proof

J degree-list-colorable guarantees an initial proper rim coloring. If W uncolorable, all such colorings must be rainbow using the complete center palette of size exactly l (otherwise center can color). Thus every rim list lies in its closed neighborhood labels; it may omit at most one neighbor. If two nonadjacent rim neighbors a,b of c both allow color c, then c itself allows at least one of the colors a,b (at most one missing arc). The explicit rainbow-lock SCC shift recolors those two to c and shifts c to the allowed neighbor, giving a proper duplicate. Hence all allowed incoming neighbors at c form clique size≤R_c−1. Summing required missing incoming arc counts yields

    number of missing arcs >= 2e(J)−sum_v(R_v−1).

But each rim vertex supplies at most one missing arc, total<=l. This contradicts strict (S). If equality exactly l arcs missing, every rim list omits exactly one, all incoming clique bounds attain equality. An extra color at any rim makes number missing<=l−1, contradiction. Any extra at center is already immediately sufficient. Finally each color contributes to its own list and its incoming-neighbor clique, proving occurrences and disjointness.

## Constant R: actual affine interpolation without polynomial profiles

If every R_v equals a constant R and equality in (S) holds, every uncolorable baseline assignment satisfies the coefficient-vector identity

    R sum_{c in center list} e_c = sum_{v in rim} sum_{c in list(v)} e_c.

Here e_c formal distinct color basis vectors (or choose rationally independent real labels). It follows from occurrence counts in the theorem. In particular this is an exact necessary affine lock and there is payment by a single extra color at any vertex. These properties hold EVEN when there is no single AT profile with all transfer entries nonzero. The clean even wheel is R=2; a maximal outerplanar rim on six vertices, all maximal cliques triangles, has 2e=18=3l and R=3, and is a non-Gallai biconnected graph. Thus **six-vertex triangulated rims** have precisely this full payment/affine lock, with weights center +3, rim −1 (not +2).

As in the earlier affine formulation, let B be any external connector variables, before they are colored choose subsets S_v of the actual lists of size baseline+connector contact count. For a fixed connector coloring, if some connector color is absent from a touched S_v, or two connector neighbors of a vertex have duplicate colors, then one bonus at v survives; W extends. Otherwise each contact removes one distinct color and lists have baseline sizes. Uncolorability requires the above fixed color-vector equality, rearranged as

    C = sum_{z∈B} w_z e_{color(z)},
    C=R sum_{c∈S_x} e_c−sum_{v∈J} sum_{c∈S_v} e_c,
    w_z=R*[xz∈E]−#rim contacts of z.

If equality fails, W extends. This proves the exact same **sufficient actual affine connector constraint** as the one-defect interpolation, entirely from rainbow saturation. No polynomial coefficient search is required. In particular for one connector z with nonzero w_z at most one color can block. A neutral connector now means center plus exactly R rim contacts. The same proof of neutral color comparison applies: if two distinct z colors can block, each is present at all contact lists, and after one is removed the other remains on all touched rim vertices. These must form a clique under the saturated lock. Thus **neutral R=3 low-degree gate with three rim contacts not a clique is reducible**, if hub has at least two list choices (e.g., any original d≤13 at k=4 contacts yields >=2 base colors).

For pairwise disjoint uniform-saturated cones with all inter-region contacts rim-to-rim, the previous hub color-shift budget applies verbatim with m_i=−w_{iu}>0: choosing hub color c increases the constant by m_i e_c, the remaining rim-only interface form is a negative sum of contact colors, and each component can use a chosen root region to be colored last. If at most one physical contact per interface pair then one root bound is 1+floor(r_i/m_i)≤component size, yielding exactly the earlier global condition K−r≥d_G(u)−10 for negative aggregate groups. This holds for arbitrary mixtures of R=2 clean even wheels and R=3 triangulated six-rims (or any other uniform saturated cones) and arbitrary order.

## Scope and next obstacle

The 6-rim triangulated cone has 7 vertices and 15 internal edges. If all its rim chords and spokes are in one original page it is a one-page triangulation, precisely a type of previously dormant minimal packing region (F=3 rather than F>=4 clean wheel). That type now has a concrete all-order affine payment mechanism. Cannot simply assume the previous stationary packing bound transfers unchanged: we proved arbitrary multi-edge interactions for clean even wheels using their special rim-cycle coefficient, not yet for general saturated cones. For a mixed family one may use the hub bound when its contact graph is simple, or try prove the corresponding multi-contact theorem by actual palette constraints. Also if 2e(J)<sum R_v, or local R_v nonuniform, the constant palette identity is not automatic. No universal 11-color proof.
