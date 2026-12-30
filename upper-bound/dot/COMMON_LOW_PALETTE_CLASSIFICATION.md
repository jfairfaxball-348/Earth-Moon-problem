# Exact common-low graph obstruction for an 11–12 edge

30 Dec 2026, 01:11 UTC. An all-order characterization using actual list colorings, stronger than the earlier [TWO_SOURCE_FRONTIER_CONSTRAINTS.md](TWO_SOURCE_FRONTIER_CONSTRAINTS.md) P5-free Gallai restriction. Applies to the unavoidable weighted-minimum defect edge of [WEIGHTED_DEFECT_DEGREE11.md](WEIGHTED_DEFECT_DEGREE11.md), without assumptions on high vertices elsewhere. It is a sharp local result and does not yet force a common-neighbor pattern excluded by it.

## Theorem (abstract lists, no graph order restriction)

Let C be any graph on m vertices. Form D=K2∨C, with adjacent hubs x,y complete to C. Give x a list of size at least m+1, y a list of size at least m, and every v∈C a list of size at least d_C(v)+1.

There exists such a list assignment making D uncolorable **if and only if** C is a disjoint union of cliques, except possibly ONE noncomplete component of one of these two types:

* two cliques sharing exactly one vertex, with no additional edges between their private vertices;
* two disjoint cliques joined by exactly one bridge edge.

Degenerate cases include P3, P4, etc., and pure clique components. In particular C cannot contain an induced C5, or have two noncomplete components, or contain a clique-block tree of three nontrivial blocks unless it reduces to the above cases. No bound on m or clique sizes needed in the abstract theorem.

## Necessity

Fix an uncolorable assignment, A=L(x), B=L(y). Since each C list size is at least degree+1, ANY proper partial coloring of C extends greedily. Every proper coloring of C must be rainbow: if it uses at most m−1 colors, x retains at least two, y at least one, and the two hubs can receive distinct colors.

Let P be the palette of any such rainbow coloring (|P|=m). If B\P nonempty for some P, failure to color the hubs means A\P and B\P are the same singleton. Then |A|=m+1, P⊆A, B⊆A. For every other P with B\P empty, B⊆P forces P=B (because |B|≥m), and otherwise the singleton condition forces P⊆A. If B\P is empty for every P, then all P=B of size m. Thus in either case all proper C palettes lie in one fixed set of size at most m+1. Every single list color can be prescribed, so the UNION of C lists lies in that palette. Every pair of distinct nonadjacent C vertices has disjoint lists; otherwise prescribe their common color, extend greedily, contradict rainbow.

Fix a baseline rainbow coloring of C and call its m colors by the corresponding vertices. If the union palette has an additional color, denote it *. Let S={v:*∈L(v)} (empty if no extra). Then:
* S is a clique by disjointness of nonadjacent lists.
* L(v)⊆N_C[v]∪{*}. A baseline color of a nonneighbor would give a duplicate by recoloring just v.
* Each vertex in C−S has FULL closed-neighborhood list. A member of S can omit at most one closed-neighborhood color.
* Every induced P3 has exactly one endpoint in S: if neither, its two nonadjacent endpoints both list the middle vertex; if both, S not clique.
* More strongly, for any s∈S, among all nonneighbors w∉S, the union of their common-neighbor sets N(s)∩N(w) has size at most ONE: w lists every such color, so s must omit it.

Consequently C−S is a cluster graph (disjoint clique components) and every s∈S has neighbors in at most one of its clique components (or two outside nonadjacent endpoints would share s, impossible). All C components not meeting S are cliques. As S is a clique, at most one noncomplete component exists. To classify it, call s active if it has an outside neighbor. In an attached outside clique K, a vertex of S has either all of K as neighbors or at most one: if it has partial adjacency, every neighbor in K is a common neighbor with every nonneighbor in K, and at most one omitted color available.

If S has an inactive vertex, every active vertex must be omitted by it (choose an outside neighbor of the active vertex). Hence at most ONE active vertex s. If s is complete to its attached K, obtain two cliques sharing s; if it has just one edge to K, obtain two cliques joined by a bridge.

If all S vertices active but assigned to multiple outside cliques, each s must omit every S vertex assigned to another clique, so there can be only two active groups and each has exactly one member (S={s,s'}). Each s already omits s', so must be complete to its own attached clique; partial adjacency would require a second omitted color. Again two cliques joined by bridge ss'.

Finally suppose every S vertex is active and attaches to the SAME outside clique K. If every one is complete to K, the component is complete. If some s has just one neighbor u in K and misses a vertex v of K, then no other S vertex may attach to v: s,v already have common neighbor u, with only one omission. Apply this to each v∈K−u. Thus all S attach just to u, giving two cliques sharing u. This exhausts the cases.

## Sufficiency (sharp local obstruction)

Choose m baseline colors with vertex names, plus *. For a disjoint clique component use its own closed-neighborhood colors. If there is one noncomplete component with two cliques sharing c, denote their private sets U,V. Give each u∈U the list U∪{*}; each v∈V the list V∪{c}; shared c the full set of baseline colors of its component. These all have degree+1 size, and any two nonadjacent lists disjoint. For a bridge between clique endpoints s,s', give the endpoints their own clique colors plus *, and other vertices their closed-neighborhood colors. Again degree+1 sizes, no intersection of nonadjacent lists. Independent components' palettes are disjoint, using * only for the exceptional component. Every proper coloring of C is therefore rainbow, using m of the fixed m+1 colors. Give x that full palette and y any fixed m-subset. If P=B, y empty; otherwise both hubs retain the same singleton (the sole unused full-palette color). Hence D uncolorable. Pure cluster case works by same fixed palette.

This proves the exact list-level boundary. In particular trying AT certificates on these remaining branch structures cannot universally succeed from the stated lower bounds alone.

## Application in arbitrary critical biplanar graphs

Let adjacent x,y have original degrees 11,≤12, and let C be the induced subgraph on ALL of their common neighbors of original degree<=12. In a minimum non-11-colorable biplanar G, delete x,y,C and color the proper exterior. The actual residual list lower bounds are as in theorem (x internal degree m+1 -> m+1 colors, y at least m, rim v internal degree d_C+2 -> at least d_C+1). Thus C MUST have the stated shape. This is unconditional regardless of number of high vertices, except if C empty the patch is trivially insufficient. If y also degree11, its list bound is m+1, and failure of D reduces further: distinct palettes at hubs would extend, but if both retain same singleton, the fixed palette union argument and same classification remain valid.

If no low K8 is available by the repo's audited theorem, every clique in C has order at most5 (adding x,y gives low clique at most7). The theorem needs no such cap. It supersedes the earlier P5-free Gallai forest claim, since C5 is now excluded and components cannot contain two independent nonclique structures. It is exact at the local abstract list level, so further improvement must use how exterior coloring changes, high common neighbors, other neighbors of the hubs, or biplanar geometry. Do not claim this alone repairs the weighted edge.

## Next target

Use the fact that every edge x11-y<=12 has at most one exceptional common-low component and all others full clique palettes. For an optimal edge, two guaranteed facial triangle apexes may be high; if low apexes belong to distinct cliques their color palettes are disjoint in any local lock. Can use actual Kempe shifts preserving exterior properness or one-pair layer paths to break the fixed rainbow palette. Also generalize the palette slack argument to a larger set of low hubs with total degree deficit, so common-neighborhood clique decomposition can constrain the unknown 8-critical carriers without finite order scans.
