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


## Generalization to a low clique of hubs; local clique-complex structure

30 Dec 2026, 01:13 UTC. Let X be a clique of t>=2 original low vertices, at least one of degree11, and C the induced graph of their common low neighbors, m=|C|. Delete X∪C and fix a proper exterior coloring. Each d11 hub list has size>=m+t−1, each d12 hub list size>=m+t−2, each common vertex list size>=d_C(v)+t−1.

Every proper C coloring must be rainbow: if at most m−1 colors used, hub lists remaining are all >=t−1 and at least one >=t. Hall gives a proper coloring of the t-clique (subsets of size<=t−1 have enough colors from any member, and the full set has >=t colors from the surplus member). Any proper partial C coloring extends by degree+1, so nonadjacent lists disjoint.

Moreover the union of all C lists lies in one palette of size <=m+t−1. Let P be a rainbow C palette. Hall failure on hub clique can only involve a subset of t−1 or t hubs. A bad t−1 subset must consist of ONLY d12 hubs, and each remaining list exactly the same t−2 colors. Thus every original hub list in that subset has size m+t−2 and contains P. If this type is the only failure ever, the subset is uniquely the t−1 d12 hubs (there is at least one d11), giving a fixed such palette of size m+t−2. Otherwise some coloring P has failure of the entire t-set; its union of residual lists has size <=t−1, while a d11 hub w alone has at least t−1 remaining colors. Therefore original A=L(w) has size exactly m+t−1, contains P, and EVERY other hub's full list is contained in A (its part outside P is subset of A\P). For any later t−1 failure the palette lies in one of those other hub lists; for every full failure the palette lies in A again. Thus every color attainable on C is in A.

Fix a baseline rainbow C coloring. At most s=t−1 extra (unused) palette colors are available. Each vertex's list lies in its closed-neighborhood baseline labels plus these extra colors, and contains at least t−2=s−1 extras, since its size>=d_C+t−1. Consequently:

* **t>=4:** C is a clique: two nonadjacent lists must disjoint, impossible since each contains >=t−2 extras and there are <=t−1 (2(t−2)>t−1).
* **t=3:** C consists of at most TWO disjoint cliques. Nonadjacent vertices must use different singleton extras and include ALL their closed-neighborhood baseline labels; in particular they cannot share a common neighbor. C is therefore a cluster graph (no induced P3); different components require disjoint extra palettes, and there are at most2.
* t=2 gives the sharper classification in the earlier section.

These are necessary actual-critical-list constraints for EVERY qualifying clique X, arbitrary ambient order and arbitrary high H. No finite enumeration. For t>=4 a local K_{t+2} minus one edge with a degree11 universal low vertex is reducible.

## Structural consequences around a low-degree root

Let x original degree11 in a minimum counterexample, let J be its induced neighborhood restricted to original low vertices (degree11 or12). For ANY edge ab of J the common neighbors of a,b INSIDE J induce at most two disjoint cliques, by the t=3 result with hubs x,a,b. Thus each edge of J belongs to at most two maximal cliques of J. For any triangle abc in J, its common neighbors in J form a clique by t=4 on x,a,b,c. Consequently distinct maximal cliques of J intersect in at most two vertices: if they shared a triangle, their union would be a clique using the common-neighbor result.

If an induced biconnected subgraph J0 of J is chordal, its maximal cliques have a clique tree (standard chordal-graph theorem), separators of adjacent tree cliques size exactly2 by biconnectivity and the above intersection bound; no separator edge appears in more than two cliques. This puts chorded even layer links in a very specific edge-clique-tree class when they are chordal. It does not eliminate this case.

There is also a simple missing-arc charge in any actual rainbow lock on a low neighborhood (as in RAINBOW_LOCK_SCC). Each low neighbor has at most one missing outgoing arc (none if original degree11). At any low target c, TWO nonadjacent incoming allowed low neighbors are impossible: c has at most one missing outgoing arc and so reaches at least one of them immediately. Thus its allowed incoming low-neighbors form a clique, irrespective of SCC. On J0 induced on low neighbors let r_v=max clique size in J0 containing v. At least d_{J0}(v)−r_v+1 incoming arcs must be missing there; globally at most |J0| missing arcs. Therefore

    2e(J0) <= sum_{v in J0} r_v.

If a full induced cyclic layer link J0 is maximal outerplanar (triangle clique tree), then r_v=3, e=2l−3; the inequality forces l<=6. In particular an eight-member all-low even layer link whose union-induced graph is maximal outerplanar cannot occur in an actual critical G. If any degree11 neighbor is present, use its zero missing-arc budget to sharpen the inequality. For a general chordal J0 with clique sizes k_i and clique tree T, write l=∑ k_i−2(|T|−1), e=∑ binom(k_i,2)−(|T|−1). The sum of largest clique sizes per vertex is <=∑k_i²−2∑_{ij∈E(T)}min(k_i,k_j) (each vertex's containing subtree has sum of edge-minima at most its vertex-size sum minus its maximum; root that subtree at a maximum). Thus necessary

    2 sum_{ij∈E(T)} min(k_i,k_j) <= l + 4(|T|−1).

This is an arbitrary-order clique-tree restriction; its usefulness in the bounded l<=8 physical link case is a finite LOCAL structural deduction, not an enumeration frontier. Remaining cases include large clique nodes and nonchordal links / high neighbors. No universal upper bound reached.
