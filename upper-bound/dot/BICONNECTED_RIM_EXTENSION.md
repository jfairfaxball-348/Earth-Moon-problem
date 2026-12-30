# Arbitrary biconnected all-low rim extension of an even wheel

30 Dec 2026, 01:07 UTC. New actual-critical-coloring structure, combining [RAINBOW_LOCK_SCC.md](RAINBOW_LOCK_SCC.md), [WHEEL_AFFINE_INTERACTIONS.md](WHEEL_AFFINE_INTERACTIONS.md), and [NEUTRAL_WHEEL_GATEWAYS.md](NEUTRAL_WHEEL_GATEWAYS.md). This is an occurrence restriction on EVERY induced even cycle in an arbitrary biconnected all-low neighborhood of a degree11 root, not a finite graph order check.

## Theorem

Let G be a minimum non-11-colorable biplanar graph. Let x have original degree11 and let J be any induced 2-connected subgraph on neighbors of x, all of original degree12. Suppose J has an induced even cycle C of length≥4. Put T=V(J)−V(C), and k(v)=|N_J(v)∩C| for v∈T.

Then:

1. Every v∈T has k(v)=0 or 2; in the latter case its two C neighbors are adjacent. In particular **no vertex of a biconnected all-low neighborhood can have exactly one neighbor on its induced even cycle**.
2. Partition T into Z (k=0) and U (k=2). Every z∈Z has at most one neighbor in U. Every component of J[Z] has a vertex adjacent to U; if J is 2-connected, a nonempty Z-component has at least two boundary vertices or at least two distinct attachment incidences (more precisely it touches at least two distinct U vertices and, as each z has at most one U-neighbor, at least two distinct z vertices).
3. If C dominates J, then J is C plus neutral bundles on actual rim edges. If two distinct attachment edges share a rim vertex, every bundle is a clique, mutually anticomplete, and the expanded wheel has any-extra-color payment at every vertex, by [NEUTRAL_WHEEL_GATEWAYS.md](NEUTRAL_WHEEL_GATEWAYS.md).

## Proof (actual list coloring; arbitrary graph order)

W={x}∪C is a clean even wheel. By the individual affine gateway rule in NEUTRAL_WHEEL_GATEWAYS, k≥3 gives nonzero aggregate 2−k and enough hub list slack to reduce W∪{v}; k=2 with nonadjacent rim contacts also reduces via actual palette locks. Thus k∈{0,1,2}, with the two-contact case always adjacent. For k=0 the aggregate to W is 2, k=1 gives 1, k=2 gives 0.

Fix any proper exterior coloring of G−({x}∪J). All regions below use the corresponding remaining lists. Each T vertex has list size at least
 
    |L(v)| ≥ d_T(v)+k(v),

because its original degree is12 and its neighbors in the patch are x plus k C vertices plus its T neighbors. Every component of T touches C, so by greedy degree-list coloring with a surplus at a contacting vertex, T is colorable.

Every proper coloring of T must have distinct colors, all of which occur in the list of x before T is colored; otherwise x retains a bonus beyond its base |C|-color list, and W extends by the nonzero root transfer. Further, each list at W must have its exact initial lower-bound size, because actual extra slack persists after T is colored. Apply the affine identity for W with T as connectors, taking its tight full lists. Since G is noncolorable, for EVERY proper T coloring π the interpolation constant C_0 must satisfy

    C_0 = sum_{v∈T} (2−k(v)) c_{π(v)},

with the eleven color labels c chosen rationally independent over Q. The actual integral p coefficients are 2 at x and −1 at every rim vertex. Since each T coloring is injective, the coefficient vector of C_0 splits the T colors into fixed positive palettes A_2, A_1 of sizes #{k=0}, #{k=1}, respectively: each vertex with k=0 always uses a color in A_2, each vertex with k=1 always a color in A_1, and neutral k=2 vertices use outside both. These palettes cannot vary with the chosen T coloring, because their coefficients are respectively 2 and 1.

**Every single color in every T list is attainable.** Precolor arbitrary v∈T using any one of its list colors. In T−v all remaining lists still have size ≥d_{T−v}+k. Every component of T−v must have an edge to C, else v would be a cut vertex of J (because J contains C after removing v). Thus each has a surplus vertex and greedy degree-list coloring extends. This holds even when v has k=0. Consequently L(v)⊆A_{2−k(v)} for k=0 or1, while all k=2 lists are disjoint from both palettes. The three vertex types have pairwise disjoint lists.

Let T_1 be k=1 vertices and T_2 be k=0 vertices. Fix one proper T coloring, name their palette elements by the uniquely colored baseline vertices. For v∈T_h (h=1,2), every permissible color belongs to its CLOSED neighborhood in J[T_h]: otherwise recolor v alone to the baseline color of a nonneighbor, violating the injectivity of every proper T coloring. Hence

    d_T(v)+k(v) ≤ |L(v)| ≤ d_{T_h}(v)+1.

For k=1 this forces NO neighbors in either other vertex type, and L(v) exactly the closed neighborhood list in T_1. Since all T_1 lists are degree+1 and the other types' palettes disjoint, any proper partial T_1 coloring extends. If T_1 had an induced P3, its two nonadjacent endpoints both permit the middle vertex's baseline color, so prescribe that shared color and greedily extend T_1, then the other types (using the existing coloring). This contradicts injectivity. Therefore T_1 consists of clique components, each with one fixed common palette of its own order.

Every vertex v of such a clique has exactly one C neighbor c(v). Any palette color of the clique can be prescribed at any v (permutation extends independently). In any resulting T coloring that color must appear in the list of c(v) before T is colored (else permanent bonus at c(v)), and cannot appear at any other C vertex, since it is removed from the center's palette and no other T vertex uses it. This forces ALL c(v) of a clique component to be the same C vertex c. But c is then a cut vertex of J, as the clique has no T-neighbor outside itself. Contradiction. T_1 empty proves 1.

For k=0, the displayed degree inequality gives at most one outside-type T neighbor (necessarily in U, k=2). Any Z-component must have neighbors in U as J connected and Z has no direct C neighbor. If it touches only one U vertex that vertex is a cut vertex in J, so at least two U attachments. Since each z has at most one U-neighbor, at least two distinct z vertices. This proves 2. If Z empty, T consists entirely of neutral connectors exactly as in the previous gateway classification, proving 3.

## Further precise consequences and remaining obstacle

* Every Z vertex's list lies in the fixed palette A_2 of size |Z|; its list has at least d_{J[Z]} and at most d_{J[Z]}+1, with equality d+1 at every Z-to-U attachment vertex. The induced Z problem is rainbow locked with these actual lists; can be colored separately because U lists disjoint from A_2. Every induced cycle of length≥4 in Z must have no such full-list attachment vertex (cycle's missing-arc supply exactly exhausted, as in RAINBOW_LOCK_TWO_LINKS). Z can nevertheless contain full-list vertices in cliques/diamonds.
* Each connected component of Z has its OWN fixed color palette: since types have disjoint lists, change a component's coloring alone keeping others fixed. Every proper Z coloring must use all A_2 distinctly; hence the component's color set is fixed. Every color in each of its lists is attainable by prior argument. Attachment vertices have degree+1 lists. This is an arbitrary-size induced list structure constraints, not just degrees.
* If J is the full union-induced cyclic link of x in one page and all link members degree12, J has a spanning cyclic link and hence is 2-connected even with chords. So the theorem applies to every induced even cycle within it, with no assumption about high vertices outside J. For all-low chorded even links, what remains is (a) a chordal link with no induced even cycle, or (b) neutral bundles / Z-components behind them. Need use the spanning link, planar edge ownership, and global activation to turn these locks into actual reduction. No universal bound yet.
* Neither claim says every degree11 root has an all-low link, or that all chorded even links have induced even cycles. Those are genuine remaining cases.
