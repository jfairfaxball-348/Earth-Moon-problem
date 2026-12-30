# Arbitrary number of palettes: every bad low can make a zero-cost switch

30 Dec 2026. Generalization of TWO_SIDED_LOVASZ_GALLAI_REDUCTION. This gives genuine arbitrary-order degree-list obstruction mobility EVEN for d12 vertices (provided at least three palettes). No BK/no-low-K8 required for the structural theorem. High set arbitrary.

## 1. Multi-palette optimum

Fix a proper 11-coloring of original high graph H. Partition its labels into k>=2 nonempty palettes of sizes r_1,...,r_k summing to11; keep highs fixed in their label's part. Partition all original lows to minimize

    Phi = sum_i [e(G[P_i]) - r_i |P_i intersect L|].

Moving low v from i to j changes Phi by

    (d_j(v)-r_j) - (d_i(v)-r_i).

Therefore its own excess is the minimum of all k excesses. Their sum is d_G(v)-11 in {0,1}; integrality and k>=2 imply own excess<=0. Thus EVERY low vertex has total same-part degree<=palette size, and deleting/fixing high labels gives a degree list assignment in every same-part low graph. Failures are precisely tight Gallai components with all same-part high labels distinct and exact block palettes.

Among Phi minima choose one minimizing total number of bad (non-list-colorable) low components across ALL palettes, say b. In a hypothetical counterexample b>=1.

For every v in any bad component of part i, own excess=0. By minimality all other excesses>=0. Thus
- original root11: EVERY part degree equals its palette size, and v may switch to ANY other part at zero cost;
- original d12: exactly ONE other part has excess1 (call it its forbidden destination); all k-2 other destinations are zero cost.

This is an actual switch at global minimum; own-degree bounds persist for all lows at the resulting partition.

## 2. A zero switch transports exactly one bad component

For any such destination j, moving v out of C repairs every component of C-v (one neighbor lost in each, hence strict list surplus). In part j, each low neighbor of v had a spare degree before the switch, else its total same-part degree would exceed r_j at the new global minimum. Consequently every previously existing low component touched in part j was GOOD. They merge via v into at most one new component D. No other components/lists change. Minimal b forces D to be bad (otherwise b decreases). In particular:
- every touched low neighbor had exactly r_j-1 same-part degree before moving;
- every untouched vertex in these components had saturated r_j degree;
- all high-neighbor colors distinct at all vertices (including v);
- D is a Gallai tree with the precise standard bad-list block palettes.
- for v, its new part-j blocks have mutually disjoint palettes partitioning its list. Every zero destination must have such a tight Gallai cone in the same current partition.

The reverse switch is available and exactly transports D back to C. All new vertices of D, not only v, are movable to every zero destination they have. Therefore this defines a graph of optimal partitions (finite at any order) with one marked bad component that can wander through arbitrary lengths and palette sequences. It does **not** prove that a wander reaches a repair.

## 3. Local restrictions

If u is saturated in part j, v in a bad component of part i, and j is a zero destination of v, then uv is impossible (moving v exceeds u's cap). Thus every cross-palette adjacency between saturated lows x,y has y's part forbidden to x and x's part forbidden to y. In particular both are d12, and all saturated cross-neighbors of a saturated vertex lie in ONE other palette. Each saturated root has no saturated cross-neighbors at all.

For any low set U flipped in a two-palette subproblem, total change is sum of individual costs plus 2 edges initially same-side within U minus 2 edges initially cross-side within U. A saturated d12 mutual-forbidden pair has individual costs 1+1, so switching both is zero. Its saturated opposite-side neighbors form a clique: if v had two such nonadjacent neighbors u,w, flipping those three costs 3−4=-1. This includes arbitrary H fixed, as all switched vertices are low.

More generally fix i,j and a saturated v in i, forbidden j. If u1,...,um in j are low neighbors of v and pairwise nonadjacent, each has individual j->i cost c_l>=0. Flipping v and all u gives cost 1+sum c_l−2m>=0. Root with zero forbidden is analogous with 0 instead of1. This is a multivertex capacity, useful even when neighbors not saturated.

## 4. A large high-free palette

If H is 4-colorable, choose one palette of size7 with NO highs and split the other 4 labels into two or more nonempty palettes. At EVERY optimum the high-free low side has maximum degree7 and is 7colorable by Brooks plus no-low-K8. Hence a bad component vertex in any other part cannot have zero destination equal to the size7 side. All bad vertices must be d12 with exactly8 high-free-side neighbors (same unique forbidden destination). Every switch among the remaining small palettes transports a bad component; no such transported bad vertex can have its extra neighbor in the small-palette union. The latter union has total degree4 at every reachable bad low. In particular a bad vertex's total degree into all other small palettes equals their exact sizes. This generalizes the 7+4 root-free reduction and lets us use arbitrarily many small-palette degree-list exchange moves while keeping a 7colorable large side.

If H has chromatic number <=3, size8 high-free palette works without no-low-K8 (K9 bound), with analogous small-side mobility.

## 5. Next proof obligation

Use the simultaneous exact Gallai cones in >=k-2 palettes, saturation cross-edges only through mutual forbidden palettes, and the 2-page embedding to show that a moving bad component eventually has a destination with spare degree, repeated high label, or an induced even cycle with at most one chord. Another approach is show all moving defect low vertices lie in a single structural cluster with insufficient root/high boundary capacity. Important: do not assume a nonreturning path, or that local availability of k-2 transfers implies all vertices reachable. The marked defect may remain in a closed orbit supported by only d12 vertices. For H4, the large-side forbidden destination common to every bad vertex is an additional invariant. No full 11 proof yet.
