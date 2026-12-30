# Two-sided fixed-high Lovász partition: all-order degree lists in BOTH palettes

30 Dec 2026. **Arbitrary original high graph H**, no restriction on high degrees, count, or chromatic number beyond 11-colorability by minimality. Independent of BK and no-low-K8 for the basic reduction. This is a distinct all-order route from maximizing the reserved subset; it eliminates degree-minus-one lists on BOTH sides by a single variational choice. Not a proof of 11.

## 1. Set-up and proof

Let G be a hypothetical minimum biplanar 12-chromatic graph, low L = original degree 11 or 12, high H = original degree >=13. Properly 11-color H (proper subset since roots exist). Split labels arbitrarily into palettes A,B of r,p colors, respectively, r+p=11, r,p>=1. High vertices stay on the side of their fixed label. Partition **all** low vertices between sides, with no preliminary colorability constraint. Write S,T for the resulting full vertex sides (including fixed highs); choose a partition minimizing

    Phi = e(G[S]) + e(G[T]) - (r-p) |S intersect L|.

For low v in S, moving it to T changes Phi by d_T(v)-d_S(v)+(r-p). Thus 2 d_S(v) <= d_G(v)+r-p <= 12+r-p = 2r+1, whence d_S(v)<=r. Analogously low v in T has d_T(v)<=p. This remains true with arbitrary high adjacency and unbounded high degrees; only low vertices move. Fix the high colors and give each low vertex its palette minus its same-side high-neighbor colors. Its list size is at least its degree within the induced same-side low graph. Indeed |list|>=r-d_{H intersect S}(v)>=d_{L intersect S}(v), and analogously for T.

The degree-list theorem now gives a full 11-coloring unless at least one connected same-side low component is a **bad Gallai tree**. Every such component has exactly saturated total same-side degree r or p at EVERY vertex and all same-side high neighbors have distinct labels (if it has any). Its bad lists are precisely the union of mutually disjoint incident-block palettes, size clique order minus one or two for odd cycle. This conclusion holds for EVERY choice of high coloring and palette split after optimizing Phi.

For H 4-colorable choose all highs in B, r=7,p=4. Then S is low-only maximum degree7; Brooks gives 7-colorability using no-low-K8. T's actual residual list problem is exactly the previous four-palette Gallai reduction, but now with a stronger TWO-SIDED DEGREE BOUND and a simple potential formula. No need to optimize max size colorable sets. r=8,p=3 likewise for H 3-colorable, excluding K9, independently of BK at this reduction step (residual locks remain).

## 2. Zero-cost switches of original degree-11 roots

For original d=11, equality at saturated same-side degree r or p is precisely a zero-cost single move under Phi. For d=12, saturated degree r or p costs **one** to move; a nonsaturated ordinary costs at least two (root) or three (degree12). This isolates the only free switch mechanism.

Let v be a saturated root in S. Move it to T, keeping Phi at global minimum. All T-low neighbors had same-side degree <=p-1 before the move, since otherwise after the move their total side degree would be p+1, impossible at any minimum. In particular, each low neighbor lies in a GOOD T low component before the move (strict list surplus at that neighbor). All S components formerly connected to v become colorable after deleting v: each nonempty component of C-v has a neighbor of v, which gains a strict list surplus. Thus a root in a bad component can transfer that one obstruction to at most one new bad component of the other side, without creating any obstruction elsewhere.

If minimizing number of bad components as a secondary criterion, then a saturated root in a bad component MUST produce a bad T component on switching. Every T-low neighbor of v had degree p-1 exactly; its high-neighbor labels were distinct; all other vertices in the merged T component were already saturated. The new component is Gallai with the exact bad lists. If it contains any even cycle with at most one chord, any strict list surplus, or any same-label pair of high neighbors, the move instead strictly decreases #bad components (contradiction). Reversing palettes is symmetric.

In particular, two saturated roots on opposite sides cannot be adjacent at a global Phi minimum: switching one would exceed the other's allowed degree. More generally, an opposite-side neighbor of a saturated root has at least one degree of spare capacity, whether or not it is a root.

## 3. Checkable all-order target

For H4 with r7,p4 the S side is always good at EVERY Phi minimum (Brooks, no-low-K8). Therefore after minimizing number of bad components among Phi minima, every bad T component is entirely original degree12: any root in it could be moved to S at zero cost, remove that bad component, and S remains 7-colorable because the degree bound holds at the new minimum. All T-bad vertices have exactly8 S neighbors, S side maxdegree7, T side degree4. This improves the structure over max-size S without requiring S itself maximum-cardinality.

For arbitrary H, bad components can move across the two palettes via saturated roots. To finish, one needs a termination potential for transferable Gallai components or an unavoidable place where the transfer opens a spare or non-Gallai block; otherwise all defects might remain on d12-only components. The root switching relation is a reversible plateau relation, not an automatically terminating algorithm.

An H4 bad component C is always removable by changing the partition only if the resulting S is still 7-colorable; a d12 move is not a zero-Phi move, so no claim that minimization alone gives this. The advantage is exact two-sided degree budgets: S-neighbor supply, rather than mere cardinality, now can be analyzed globally by two-vertex and multi-vertex swaps.

Universal upper bound remains12. This reduction is genuinely arbitrary order, but elimination of bad components is open.
