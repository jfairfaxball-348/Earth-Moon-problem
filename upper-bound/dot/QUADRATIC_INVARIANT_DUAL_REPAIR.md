# Quadratic two-hub invariant and dual palette-separation repair

30 Dec 2026, 01:46 UTC. Actual coloring reformulation of the weighted 11–12 defect, extends [WEIGHTED_COLOR_INVARIANTS.md](WEIGHTED_COLOR_INVARIANTS.md), [TWO_SOURCE_FRONTIER_CONSTRAINTS.md](TWO_SOURCE_FRONTIER_CONSTRAINTS.md), and [COMMON_LOW_PALETTE_CLASSIFICATION.md](COMMON_LOW_PALETTE_CLASSIFICATION.md). All statements unconditional. No bounded graph-order hypothesis.

## 1. Exact exterior count identity for the 11–12 edge

Adjacent x,y with original d(x)=11,d(y)=12. Let H=G−{x,y}, A=N(x)−y (10 vertices), B=N(y)−x (11). In any proper 11-coloring of H in a hypothetical minimum counterexample, precisely one of these alternatives holds:
* B rainbow (all eleven colors). No restriction on A from this two-hub lock alone.
* B uses exactly ten colors, one duplicate and one missing. A is rainbow and uses the very same ten colors.

Proof: if B uses at most9 colors, y has at least2 available and x at least1, so two adjacent hubs extend. If B uses10, y has one available, hence x must also have exactly one available and the same one. This forces A rainbow with same missing color.

Choose distinct numeric labels for eleven colors, write S their sum and S2 their squared sum. Let A1=sum labels on A, B1=sum labels on B, B2=sum squared labels on B. Then EVERY proper H coloring satisfies

    B2−S2 = (B1−S)(B1+S−2A1).

If B rainbow both differences zero. Otherwise let c missing and d duplicated; B1=S+d−c,A1=S−c,B2=S2+d²−c². Identity follows. This is an actual quadratic invariant, matching the leading quadratic two-source frontier (up to sign/factor), with explicit lower-degree constants.

For generic independent color labels the same invariant encodes the count relations. In particular every H coloring uses >=10 colors on B. Thus forcing TWO disjoint equality pairs or a monochromatic independent triple within B in any 11-coloring of H suffices to repair x,y (regardless of A), even if quotient not biplanar provided actual coloring certified. This is different from a one-pair root repair.

## 2. Quadratic invariant elimination

A polynomial of total degree<=2 in vertex-color labels vanishing on EVERY proper k-coloring is a quadratic invariant (palette constants fixed). If H is k-colorable and a vertex v has d_H(v)<=k−3, every proper H−v coloring permits >=3 choices for v. Viewing the polynomial in X_v, each of its coefficients must vanish on every such smaller coloring. If d_H(v)=k−2 and the constant coefficient of X_v² is alpha!=0, then in every coloring H−v there must be EXACTLY two missing neighbor colors (otherwise >=3 roots). Its N_H(v) is therefore rainbow.

Writing P=alpha X_v²+L(X_rest)X_v+R(X_rest), these two missing colors a,b are its two roots at every smaller coloring. This yields an exact new LINEAR invariant and a new quadratic invariant on H−v:

    L + alpha(S−sum_{z∈N_H(v)}X_z)=0,
    R − alpha/2*((S−sum_N X)^2 − (S2−sum_N X_z²))=0.

If alpha=0, two available colors already force L and R separately to vanish. This is actual-coloring algebra, not the claim that every vertex continues to be greedy-eligible.

Special application: choose a common neighbor v of x,y of original degree11. In H it has degree9, and its quadratic diagonal coefficient in the polynomial B2−S2−(B1−S)(B1+S−2A1) is +2. Its linear coefficient is 2(sum_{z∈A−v}X_z−S). The linear invariant after deleting v becomes

    sum_{z∈A−v} X_z = sum_{z∈N_H(v)} X_z.

Both sets have size9 and their colors are rainbow and equal in EVERY coloring of G−{x,y,v}. This also follows from the elementary hub clique argument below. This route makes transparent how the quadratic invariant turns into fixed-palette linear balance at a degree9 common low11, rather than searching for further coefficient sinks.

## 3. General low-clique external palette equality

Let D be a clique of t>=2 original low vertices, with at least t−1 of original degree11 and at most one original degree12. Assume at least two degree11 vertices in D (otherwise equality assertion vacuous). Delete D and fix ANY proper 11-coloring of H=G−D. Every degree11 hub has list size at least t−1; the possible degree12 hub has size at least t−2. Hall failure for the clique cannot occur on a subset of size<=t−1 (one d12 alone could have empty list for t=2, but then the at-least-two-degree11 assumption excludes it; for t>=3 the bound suffices). Thus full union of hub lists has size<=t−1, and each degree11 hub's list is exactly the SAME t−1-color palette. In particular each external-neighbor set of a degree11 hub has size 12−t and is rainbow, and all these external-neighbor color palettes coincide in every proper exterior coloring.

For two degree11 hubs x,v in the clique, put A'=N_G(x)−D and B'=N_G(v)−D. Then in H the two symmetric difference sets U=A'−B', V=B'−A' have identical rainbow palettes, and their signed vector (1_U−1_V) is in I_11(H) with s=0. This holds for arbitrary high vertices outside, no order limit. If U,V each size1, their two vertices must receive exactly the same color in EVERY H coloring.

## 4. Dual repair: add edges, not merge vertices

In the preceding equality setting, select a∈U. If one can ADD all edges ab for b∈V, in H, while retaining an actual biplanar decomposition, then minimality gives a proper 11-coloring of this augmented smaller graph. That coloring of H makes a's color distinct from all of V, contradicting palette equality. Thus G is reducible. Existing edges need not be added again. This is dual to pair identification and can be useful where identifying nonadjacent vertices fails but drawing a star in an exposed face works.

Useful elementary sufficient condition for the added edges: for each b∈V choose a layer where a,b lie on a common face of the embedded H layer; if a is on the given face boundary then a fan of edges from a to all assigned b of that face can be drawn without crossing (use interior arcs from the boundary occurrence of a). For different faces/layers these drawings can be made separately; preserve page ownership for original edges. In particular if a,b have neighbors in the same connected deleted D-layer component, they are cofacial in H via that deleted path. If the entire clique D is connected in both layers and every b shares a contact layer with a, all star edges can be added. For singleton symmetric differences, just ONE such layer suffices. No need for D to be a valid greedy deletion: the palette invariant was obtained directly from actual clique criticality.

This reverse path criterion is not the earlier equality-quotient criterion which needs both layers' cofacial paths. It gives a new way to exploit adjacent degree11 vertices, which may occur if the canonical minimum-weight source set has an edge. Need force a suitable asymmetric neighbor star in an actual counterexample, or control components of D when its edges belong to different pages. No universal bound yet.
