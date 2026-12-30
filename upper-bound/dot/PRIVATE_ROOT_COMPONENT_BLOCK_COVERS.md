# Private root-component contractions and perfect block covers

30 Dec 2026, 16:20 UTC. Arbitrary-order geometric-list reduction for actual connected components of degree11 vertices, not graph-order enumeration. This is a different use of private contractions from prior port-pair clique results: a single apex can force a common available color; Gallai combinatorics decide whether that suffices.

Let G be vertex-minimal non-11-colorable biplanar, and C any nontrivial connected induced subgraph all of whose vertices have degree11 (for example one minimum integer rank component). After any coloring of G-C, the lists at vertices have size>=d_C. If not a Gallai tree, C always extends by degree-choosability, contradiction. So assume Gallai tree; if extension fails, lists exact degree and have disjoint block palette decomposition P_B with size chi(B)-1.

## 1. Only one duplicate is needed; arbitrary private-pair repair

Suppose a,b outside C are nonadjacent in G, and share at least one neighbor v in C. If in each actual plane layer they can be joined by a path internally in C (possibly different paths), contract each such path after deleting the other C material to form the smaller biplanar quotient (G-C)/(a=b). Color by minimality and lift. At v, the two identified neighbors cause one fewer forbidden color than its exterior degree, so its list has size at least d_C(v)+1. Every other vertex has list size at least its internal degree. In any connected graph with these lists, greedily color along a spanning tree toward the surplus vertex, so C extends. Contradiction.

Thus in a counterexample, every C-root's upper neighbors that are linked in both layers through C must be adjacent. In particular if both layer graphs on C are connected, all dual-attached exterior neighbors of any one root form a clique. Unlike common-neighborhood geometric arguments, the linked pair need only be common to ONE vertex of C, not the whole clique or root component. This can leverage connectivity through an arbitrarily long Gallai tree.

## 2. Contract the entire private component to one apex

If T1[C] and T2[C] are each connected, contract C separately in both layers to one new common apex z, suppress parallel edges and loops. The resulting union quotient is biplanar, has |V(G)|-|C|+1 vertices <|V(G)|, and retains all original exterior edges plus an edge from z to every original exterior neighbor of C. Proper11-colorability by minimality implies that after restricting to G-C, z's color a is absent from EVERY upper-neighbor set of C. Thus all C lists share common available label a.

Call a **perfect block cover** of a Gallai tree a collection of its blocks whose vertex sets partition all C vertices (disjoint and cover every vertex; blocks are nontrivial clique or odd-cycle blocks).

If C were uncolorable under these lists, each vertex's block palettes are disjoint and union to its list. Since a belongs to every list, the blocks whose palette contains a form a perfect block cover. Therefore:

**Theorem.** In any minimal bad G, any nontrivial connected degree11 C whose two actual layer restrictions are connected MUST have a perfect block cover. If C has no perfect block cover, a single private apex contraction reduces it, regardless of total graph order.

For a tree C, perfect block cover is a perfect matching. For arbitrary Gallai trees, it is a specific exact cover of block vertex sets. Every block with a noncut vertex MUST be chosen, so in particular two distinct end blocks sharing a cut vertex forbid a perfect block cover.

## 3. Unique cover and exact combinatorial test

The vertex/block incidence matrix M has independent columns as proved in RANK_TIER_COMPONENT_PERMUTATIONS. Perfect block cover iff M t=1 admits a binary solution, necessarily unique. It can be decided greedily by pruning leaf blocks: every leaf block with noncut vertices must be selected, forcing all other incident blocks at its articulation out; continue solving residual demands (subtract selected contributions), reject if any row impossible. Equivalently use exact leaf-block elimination on the integer vector of all ones. Unique binary cover implies any common available color in a bad degree assignment belongs to EXACTLY the same fixed set of blocks, independent of exterior coloring.

If C has a bad list assignment with k common available colors, every one of those colors belongs to that same cover. Thus k<=min_{B in cover}(chi(B)-1). If C is a tree with a perfect matching, at most ONE common available color can occur in a bad assignment. More generally if one selected block is K_t, at most t-1. A quotient forcing two or more common unused exterior labels would exclude such a C, but the one-apex contraction by itself guarantees just one.

## 4. Layer-connectivity constraints

For a Gallai tree, every edge is in a block and its block-cut graph is a tree; a whole layer restriction on C is connected iff every original block's vertices are connected within that layer. Otherwise no alternate route through other blocks can reconnect the missing cuts (block-cut tree). In an EDGE-DISJOINT planar partition, if both C-layer restrictions are connected each block B must contain at least 2(|B|-1) edges. Therefore every block must be clique of size >=4 (no bridge, triangle or longer odd cycle). The actual completed layers may have shared edges; in those they may connect small blocks using shared incidences, so do not apply the edge-disjoint consequence blindly.

If every block has size>=4, the perfect cover further gives a branching restriction: an unselected block must have EVERY one of its vertices a cut vertex connecting to another selected block, since noncut vertices force selection. Those supporting selected blocks are distinct (pairwise block intersections at most one vertex). Thus each unselected block forces >=4 selected adjacent blocks (and there is no articulation shared by two selected blocks). This is a clean global combinatorial restriction on arbitrary many private clique blocks, but not a contradiction itself.

## Status

This adds a topology-independent list obstruction test given actual two-layer connected private components. It does not assert all root components are connected in both layers, nor that all Gallai trees lack perfect block covers; e.g. a whole clique trivially has one. The general quotient reduction in Section1 subsumes the common-neighborhood pair criterion, using only one surplus vertex and arbitrary Gallai component size.

Universal bound remains12. Next: combine component-layer connectivity, cover branching and edge-density deficit to force a useful private pair or a no-cover root component, or exploit common palette labels while doing actual Kempe defect repair.
