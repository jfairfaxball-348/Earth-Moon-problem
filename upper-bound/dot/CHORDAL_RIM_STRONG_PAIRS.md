# Chordal rim locks via stable clique transversals

30 Dec 2026, 01:24 UTC. This extends [COMMON_LOW_PALETTE_CLASSIFICATION.md](COMMON_LOW_PALETTE_CLASSIFICATION.md) and [UNIFORM_SATURATED_RIMS.md](UNIFORM_SATURATED_RIMS.md) from uniform saturated rims to arbitrary chordal edge-clique-tree rims. No graph-order enumeration needed. It identifies partial-payment ports and the full algebraic structure of allowable neutral contacts. Actual occurrence of these rim types at all roots still unresolved.

## Setting

J is a 2-connected noncomplete chordal graph, with maximal cliques pairwise intersecting in at most two vertices and every edge belonging to at most two maximal cliques. These conditions hold for an all-low chordal induced rim of a degree11 root by the generalized common-low palette theorem. Any clique tree of J has all its separators of size exactly two (2-connected and at most two shared vertices). Let l=|J|, W=x∨J with baseline lists l on root, d_J(v) on every rim vertex (as for x original degree11, all rim degree12). J is degree-list-colorable as a non-Gallai biconnected graph. If W uncolorable then all proper rim colorings are rainbow using the root palette, and any nonadjacent rim vertices have disjoint lists (incoming-arc lemma in UNIFORM_SATURATED_RIMS).

## Strong pairs and active vertices

Call a stable set I strong if it hits every maximal clique. Such a set containing ANY prescribed vertex v exists in chordal J. Elementary proof: root the clique tree at a clique containing v, select v; traverse from root outward. In a child clique, if parent's selected representative belongs to child, retain it. Otherwise select a vertex of the child outside parent separator. This new vertex cannot occur in any earlier clique by running intersection; if adjacent to an earlier selected vertex, that old vertex must occur in the current separator (its cliques connected across the parent edge), impossible because parent's only selected representative is absent from separator. Thus preserve independence and exactly one selected vertex per processed clique. This is also the known very-strongly-perfect theorem for Meyniel graphs (Hoàng; chordal subclass), but no external theorem beyond the standard clique tree is needed.

Write maximal clique sizes k_C. Since separators size2,

    l = 2 + sum_C (k_C−2),
    d_J(v) = 1 + sum_{C contains v}(k_C−2).

Second identity follows by traversing the clique subtree containing v, adding k_C−2 new neighbors from each later node (shared separator contains v and one other neighbor). For ANY strong stable set I,

    sum_{v∈I} d_J(v) = |I| + l−2.

Since I lists are pairwise disjoint in a lock and all lie in root palette size l, |I|<=2. A singleton strong transversal is exactly a universal vertex of J. Every NONUNIVERSAL vertex therefore belongs to a strong stable PAIR {u,v}. Its two degrees sum l; their actual lists must be exact baseline and partition root palette.

**Consequences:** If any independent transversal has >=3 vertices, W reducible. If W can lock at all, any extra list color at root OR at ANY nonuniversal rim vertex pays W in every exterior coloring. A universal rim may have baseline d=l−1 and can retain one extra without contradiction, two extras pays. This gives precise active (nonuniversal) and possible zero (universal) port split, including diamond, l5 fan, and larger chordal rims. For each strong pair {u,v}, an actual affine lock equality is

    sum root palette = sum L(u) + sum L(v).

After accounting for connector colors (or bonus if a contact color absent/duplicated), this is a sufficient affine constraint with weights center +1, u,v −1, other rims zero. One may choose ANY strong pair to suit desired contacts; no graph polynomial profile needed. The identities hold simultaneously for every strong pair in any uncolorable assignment.

## Full combinatorial classification of the strong-pair pattern

Define F on the NONuniversal rim vertices: edge uv iff {u,v} a strong stable pair in J. No isolated vertices by the preceding construction. Every maximal clique K in J contains exactly one endpoint of each F edge. Thus F is bipartite, and for each connected component its maximal cliques choose one full bipartition side or the other. Both sides occur among maximal cliques since both contain vertices. Each component of F is actually complete bipartite: any two opposite-side vertices never co-occur in a maximal clique, and every maximal clique contains exactly one of them, hence they form a strong pair too. Every side is a clique of J. Within one side, all actual lock lists are IDENTICAL (each opposite-side list must be their complement in the root palette), and the two side palettes partition root palette.

Every clique of J is the union of all universal vertices and one side from each F component. In a clique tree, the cliques containing a given side of F are connected (running intersection for any of its vertices), and the cliques containing opposite side also connected. They partition the clique tree nodes, so distinguish exactly ONE tree edge (the cut between the two subtrees). DISTINCT F components cannot distinguish the same tree edge: their side choices would always be perfectly correlated or anticorrelated, creating additional strong pairs connecting the F components. Conversely each tree edge joins different cliques, so flips at least one F component. Therefore F components correspond bijectively to clique tree edges.

If J has b maximal cliques and u universal vertices, each separator of adjacent clique tree nodes consists of the u universal vertices and one chosen nonempty side of each of the b−2 other F components. As separators have size2,

    u + b−2 <= 2,      hence b<=4−u.

This is a strong all-order obstruction to long chordal rim clique trees. Full classification of actual lists: every F-component side has a fixed common palette complementary to the opposite side; every nonuniversal list is tight. Universal vertices use arbitrary subsets of root palette of size>=l−1. Different F-component palette choices must additionally be disjoint on every nonedge of J (necessary for rainbow lock under low degree-list omission bounds). This is not claimed to be a full sufficient assignment characterization.

**Neutral connector structure.** A connector z is neutral for ALL strong-pair affine tests iff [xz]−|N(z)∩{u,v}|=0 on every edge uv of F. If not adjacent to center, this means it touches NO nonuniversal rim vertex. If adjacent to center, it must be adjacent to exactly one ENTIRE side of every F component, and to none of the opposite side. Any universal rim contacts are invisible to these equations. Thus fully neutral connectors cannot distribute their active contacts arbitrarily. If any equation has nonzero aggregate, at most one color can block, via actual palette sum + arbitrary color labels as before.

## Application to ordinary one-page triangulated rims

If J is maximal outerplanar with all maximal cliques triangles and l rim vertices, b=l−2. The preceding bound gives l<=6+? b<=4−u ⇒l<=6−u. More precisely:
* l=4: diamond (b2, u2), one strong-pair component of two ears, partial payment exactly previous diamond model.
* l=5: b3, u<=1. The maximal outerplanar pentagon is a fan with one universal vertex (its two diagonals must share endpoint). All other rims active.
* l=6: b4 forces u=0, all rim vertices active (consistent uniform saturation).
* l>=7: impossible lock, directly reducible.

In a general chordal rim with no universal vertices, all rims active even if not uniform saturated and even if clique sizes differ. In a one-page maximal outerplanar rim with l4/5, universal rims are the only remaining zero ports. This is a route to absorb the earlier dormant 4/5-rim configurations, using all strong-pair equations rather than just one affine sum. It does not assume all even links chordal or all low; a chordal clique rim (complete J) is excepted because degree-list coloring can already fail on J.

## Next target

Select strong-pair test per contact set and develop global packing for such partial-payment cones. Interactions solely through universal zero ports of diamonds can have actual local list obstructions (they may have one extra without paying), so geometry/actual exterior constraints needed there. For fully active chordal cones, use arbitrary cross matching and their several strong-pair equations to force a reducible interaction (not just special uniform R=3 case). This is a potential route to cover chorded even links universally without a finite search. No 11-bound claim.
