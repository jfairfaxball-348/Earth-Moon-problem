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


## 2. Arbitrarily many rim contacts between uniform saturated cones

30 Dec 2026, 01:21 UTC. Strengthens the generalized payment mechanism and allows it to enter global packing. Let W_A,W_B be disjoint uniform saturated cones with full extra-color payment, constants R_A,R_B as above. Suppose every cross edge is rim-to-rim and there are K>=2 actual cross edges. Fix ANY exterior coloring of their union. We show the union reducible in all the following situations:

* some vertex is incident to >=2 cross edges;
* K>=3 (regardless of matching pattern);
* K=2 and one of the cones has a CHORDAL rim;
* K=2 and both are clean even wheels (previous W formula).

Proof. Since each cone has a rim neighbor in the other, both can individually color before the other is colored. If any initial list has extra slack beyond the baseline+cross counts, pay that cone last and the other first; hence assume all exact. Suppose the union cannot color. For any proper coloring of B from its augmented lists, A must lock. The constant-R affine equality says the multiset of colors sent along the K cross edges from B must be ONE fixed multiset T_A (if no equality solution the union colors), because all cross weights are −1. Every contacted cone vertex has a bonus before the other cone is colored.

If a vertex z on B has >=2 cross contacts (or a zero-weight contact for general nonuniform cases), delete a color c required by T_A from ALL cross-contacted lists of B. At most one lost per vertex, so z still has a bonus; B can color with no c at its ports. The affine equality fails and A extends. This argument works on either side. Therefore remaining K edges are a matching with K distinct rim ports on each side.

In a matching and an uncolorable union, the fixed multiset T_A must be rainbow: deleting any one of its colors c from all B port lists except one leaves that port a bonus, so can color B with at most one occurrence of c among its ports. Also every color of T_A must occur in EVERY B port list, and it can be realized at ANY particular B port in a proper B coloring by deleting it from all other ports. If missing at the chosen port, the same prescription would give none of c, contradiction. Swapping roles gives the corresponding rainbow T_B and port support facts. In fact to analyze A after coloring B we only need the forced realization on B and the fact T_A lies in every A port list: any c in T_A can be realized at the B port contacting a given A port, so absence from that A list would leave a bonus and extend A.

Now fix c∈T_A. After any B coloring, A locks, c is removed at exactly one A port, and originally occurs at all K A ports. For K>=2, at least one occurrence remains, so c belongs to A center palette. In every resulting lock c occurs exactly R_A times in its rim, forming a clique. Its occurrences at NONPORT vertices are fixed and number R_A+1−K. Any one of the K ports may be the removed occurrence. Therefore every nonport occurrence is adjacent to every port, and the nonport occurrences form a clique. If K>=3 then any two ports can simultaneously retain c by choosing a third as removed, so all ports also form a clique. Together this would be a clique of size R_A+1 in rim J_A, impossible by definition of R_A. Thus K>=3 reduces.

When K=2 the two ports on each side must be NONadjacent (if adjacent the same argument gives clique order R+1). For either cone let u,v be its two ports and c∈T sent by other cone. Its augmented port lists both contain c, and c has R−1 other occurrences forming a common-neighbor clique. If J−{u,v} is connected, precolor u,v both c on this cone before coloring the other. Every remaining rim list has at least its degree in J−{u,v}, with strict surplus at any common neighbor of u,v (only one lost color for two lost neighbors). Greedy degree-list coloring extends because J−{u,v} connected and there is a common neighbor (R>=2, since rim non-Gallai connected has edges). The rim now has duplicate colors, so center with l colors can color. This contradicts the forced rainbow port multiset. In 2-connected chordal J any minimal vertex separator is a clique; the nonadjacent pair u,v is not a separator. This proves K=2 when either rim chordal. If both rims are induced even cycles, the previous W formula proves K=2 regardless of ports.

Consequently **every pair of disjoint full-payment uniform saturated cones chosen from clean even wheels and maximal outerplanar six-rims with at least TWO rim-only cross edges is reducible**. This is a direct actual-palette proof (except the prior even-even K=2 coefficient) with no bound on number of cross edges. For a new nonchordal saturated rim type, K=2 remains a genuine condition on deletion of the two nonadjacent ports.

## 3. Mixed stationary packing including one-page triangulated six-rims

Take a family of stationary regions in a fixed edge-disjoint two-page decomposition, each region centered at original degree11, all rims degree12, of one of the two types:
* clean induced even wheel, all edges on one page, that page contains no exterior spoke of center;
* uniform saturated maximally outerplanar SIX-rim cone (all triangles in rim, 2e=3l, R=3), all its edges on one page, no exterior center spoke on that page.

Stationarity means all exterior current degrees>=11 after deleting the region, as in STATIONARY_WHEEL_PACKING. Their centers cannot touch other regions, and shared rim would contradict stationarity at the other center. Thus regions automatically disjoint, all contacts rim-only, at most one contact between each pair by §2. The affine hub color-shift rule applies to any chosen subfamily whose w_i<0, with the same proof as STATIONARY_WHEEL_PACKING §5. We retain the 3Q duplicate charge, with a small modification for R=3.

For exterior high u of excess q, each stationary region has k_i<=q+1 total neighbors of u. Duplicate losses come from repeated contacts on its own page, which are rim contacts because no external center spoke there. For the groups with at least two own-page contacts and negative w_i, the hub theorem gives S_neg=sum(k_i−1)<=q+1. Their duplicate contributions are at most S_neg.

Other positive-duplicate groups have NONnegative aggregate, so must include a center contact. For R=2 this permits exactly center+two rims (k=3, one duplicate), and for R=3 either center+two rims (k=3, one duplicate), or center+three rims (k=4, at most two duplicates). Thus all excluded groups consume at least twice as many contacts as duplicate units.

* q=1: excluded groups impossible; s(u)<=2.
* q=2: only k=3 excluded groups possible, one duplicate each, so the earlier s<=q+4=6 bound still holds (if S_neg=q+1 then at least two negative groups, consume >=q+3 contacts, etc.).
* q>=3: if S_neg=0, s<=floor((12+q)/2)<=3q. If 1<=S_neg<=q, negative groups consume at least S_neg+1 contacts, so s<=S_neg+floor((11+q−S_neg)/2)<=q+5. If S_neg=q+1, at least two negative groups needed (since each k_i−1<=q), consume >=q+3 contacts, so s<=q+1+floor(9/2)=q+5. In both cases q+5<=3q.

Stationary exterior low12 has no duplicate contact; low11 no contact. Therefore global duplicate charge S<=3Q exactly as earlier. Distinct regions lose no cross-region duplicates because pair contacts<=1. A clean wheel contributes planar contraction charge F=l>=4; the saturated six-rim cone is a maximal plane triangulation on 7 vertices with 15 edges, contributes F=3. Euler subtraction yields

    3 r <= sum F_i <= 3 Q + D.

For all r>=1 the page contraction retains ≥3 vertices by the same reasoning as STATIONARY_WHEEL_PACKING. Thus in any minimum counterexample at least

    L−(Q+floor(D/3)) = 24+ceil(5D/3)

degree11 roots must lack a stationary region of EITHER type. This enlarges the occurrence dichotomy to include the dormant one-page triangle-filled hexagonal links, with arbitrary large number of high vertices and arbitrary region interactions. Clean wheel only packing remains stronger numerically (4r <=3Q+D), mixed packing covers more geometry. Remaining stationary nonuniform / smaller chorded rims not yet charged.

## 4. The other small chorded rim: diamond gives partial payment

For J=K4−uv a diamond (a chorded 4-cycle), call u,v the two nonadjacent ear vertices and a,b the adjacent degree3 diagonal vertices. For W cone over J, root baseline list4, ears baseline2, diagonal vertices baseline3. Any uncolorable assignment necessarily has root list exactly4 and both ear lists tight of size2 partitioning the root palette, with all rim lists contained in root palette. Proof: degree-choosability guarantees some J coloring; all colors must rainbow root palette or x can color. Any outside-root color in a list could recolor that vertex alone, so all contained. If ears share a color, give it to both, and diagonal adjacent pair still each have at least two colors after avoiding it, giving duplicate and root extension. Thus ears disjoint exactly2. Conversely such partition, diagonal lists>=3 contained in root palette make every proper J coloring rainbow (only nonedge pair ears), so lock. This gives an exact partial affine equality

    sum center palette = sum ear u palette + sum ear v palette,

and extra-list payment at center or either ear (not necessarily diagonal). Thus use weights +1 at center, −1 at the two ears, 0 at the two diagonal vertices for sufficient connector inequality. Contacts to diagonal vertices alone need not pay. Actual dormant one-page 4-rim triangulated cones therefore need separate charge for the two zero-weight ports. This precise restriction is the next step toward handling all chorded even root links, not an assertion of clean/constant saturation for them.
