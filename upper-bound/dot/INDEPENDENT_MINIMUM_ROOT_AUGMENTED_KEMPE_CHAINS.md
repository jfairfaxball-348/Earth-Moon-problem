# Exact augmented Kempe chains for independent minimum roots

30 Dec 2026, 15:33 UTC. Specializes KEMPE_SIGNED_XOR_GLOBAL and affine-cover theorem to an independent minimum harmonic tier X. This exposes actual pair-disjoint root resources, rather than merely counting attempted recolorings. All graph sizes allowed.

Fix a vertex-minimal bad G, independent minimum tier X of degree11 roots, U=G-X. Fix x in X and a proper coloring of G-x, restricted to U. Root x is unique rainbow root; all others have at least one duplicate. For each unordered label pair {a,b}, denote K_a,K_b the U (a,b)-Kempe components containing x's unique a,b anchors.

A different root y∈X can become bad under swaps of this pair ONLY if its original eleven upper labels have exactly one doubled color (a or b), exactly one missing color (the other), and all other nine colors singleton. Indeed all counts outside the pair are invariant; the two colors must account for exactly two upper neighbors, which have the same original color because y initially good. Call these roots type {a,b}. Each initially good y belongs to AT MOST ONE unordered type pair. If its doubled-label anchors belong to the same U Kempe component, it always stays good for that pair. If distinct, it becomes rainbow exactly when their swap bits differ.

Construct augmented graph A_ab on U Kempe components: for each type-{a,b} root y having doubled anchors in different components, put an edge joining their two components, labeled y. Then:
- all previously good roots remain good after subset swaps iff bits are constant along every edge of A_ab;
- x repairs iff bits of K_a,K_b differ.

**Exact criterion:** if K_a,K_b are distinct, there exists a simultaneous repair using some subset of U (a,b)-Kempe interchanges iff they lie in DISTINCT connected components of A_ab. In a critical G this is impossible, so they MUST be connected in A_ab. Equivalently the two different-color anchors of x admit a path through ordinary U Kempe components linked by roots of this particular unique-double/missing type. If they were already same U component there is no pair repair anyway.

This refines the standard critical Kempe chain requirement: one may disregard roots with multiple missing labels or duplicates, regardless of how they were colored in G-x, because they cannot become rainbow under that one pair. Connectors y used across DIFFERENT unordered color pairs are disjoint sets of roots.

Let R_x be set of unordered pairs for which K_a and K_b are different U Kempe components. If l_ab is length of a shortest augmented-component path between them (>=1), then necessarily

    sum_{ {a,b} in R_x } l_ab <= |X|-1.

Each path uses distinct root edges; paths for different pairs draw on different type classes. In particular |R_x|<=|X|-1, so at least 55-(|X|-1) color pairs at x are ALREADY joined in U (if positive). This holds for every x under its critical G-x coloring. A singleton-anchor recolor opportunity yields a separated pair; if both pair components are isolated anchors, each of the two corresponding individual interchanges requires a different type connector, and their A_ab path must have length>=2 because an edge joins two same-colored anchors, whereas these two isolated components have opposite colors. Thus the actual shortest-path charge improves simple one-unit pair counting.

This is a global arbitrary-length path budget tied to real critical colorings and actual minimum-tier cardinality. The unresolved step is to force enough separated pairs or enough long augmented paths using the two planar layers, the anchor bound d_U<=11, and rank tightness. Min-tier |X| may be unbounded, and ordinary U Kempe connectivity can be dense; no unsupported contradiction. Universal upper bound remains12.
