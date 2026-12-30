# Common-low graph at unavoidable low-low defect: a single central clique of leaf cliques

30 Dec 2026. **New actual criticality restriction at the universally guaranteed harmonic minimum 11–11/12 edge.** Complements TWO_SOURCE_DEFECT_FLOW and RAINBOW_LOCK_SCC. Unconditional except where prior no-low-K8 is used for clique sizes. No graph-order bound. The P5-free Gallai forest premise used in section 2 is the previous two-source common-neighbor result, not reproved here.

Let G be hypothetical minimum non-11-colorable biplanar graph. Take harmonic minimum edge xy with original d(x)=11, d(y)<=12 (WEIGHTED_DEFECT_DEGREE11). Let F be the graph induced by their COMMON ORIGINAL LOW neighbors (degree<=12). Every proper 11-coloring G−x has rainbow N(x). Label colors by the root neighbors and use allowed arc digraph D of RAINBOW_LOCK_SCC. Each original low neighbor has <=1 missing outgoing arc along neighborhood edges, degree11 none.

## 1. Clique + disjoint clique clusters

Put S={u∈V(F): allowed arc u→y}. Then:

1. S is a clique. If two nonadjacent u,v in S, low y can miss at most one outgoing arc, so y→one incoming neighbor is allowed. Direct duplicate-color recolor or SCC criterion contradicts rainbow.
2. Every u∈F−S has original degree12 and all its outgoing arcs within F are allowed: its only missing arc is u→y.
3. For ANY low root-neighbor t≠y (in or outside F), its neighbors in F−S form a clique. If two nonadjacent u,v in F−S adjacent t, both incoming arcs u→t,v→t allowed (the only missing arc of u,v aimed at y; t≠y). Low t cannot omit both reverse arcs, giving duplicate-color contradiction. Exception t=y: y has no allowed incoming from F−S, so this assertion explicitly EXCLUDES y.
4. Hence F−S is a disjoint union of cliques: any induced P3 would violate 3 at its middle. Each s∈S touches at most one such clique cluster, because 3 implies all its neighbors outside S form one clique.
5. If s∈S has any allowed outgoing arc to a cluster C of F−S, then s is complete to C. Indeed u→s always (u∈C), so this is a mutual arc and connects s to the SCC of entire mutual clique C. At any u∈C with s→u, every other u'∈C is an incoming SCC neighbor; by the rainbow SCC criterion s,u' adjacent. Otherwise all s→C-neighbor arcs missing, so s has at most ONE neighbor in C and uses its only missing arc there.

This is stronger than a generic P5-free restriction: F has a clique S and disjoint clique clusters outside it, with each S vertex touching at most one cluster, and only full-clique or single-edge attachments to its touched cluster. S is actual-coloring dependent, but existence of such a decomposition is a structural necessity on F in ANY hypothetical G. In particular F has NO induced cycle of length>=5: it would have at most two vertices of S (clique), and a path through a cluster can include at most two cluster vertices without chord. No S vertices => clique, one S vertex => only one cluster, two S vertices consecutive => outside clique path length at most2. This also directly excludes C5, previously surviving the P5-free Gallai filter.

## 2. Combine with prior two-source Gallai restriction

Previous TWO_SOURCE_FRONTIER_CONSTRAINTS / TWO_SOURCE_DEFECT_FLOW work proves F is a P5-free Gallai forest (no induced even cycle or diamond, odd cycles only C5, etc.) for the weighted defect under discussion. Section 1 removes C5, so EVERY block of F is a CLIQUE. By no-low-K8, each F clique has size<=5, since x,y plus clique would be all-low K8 at size6. This size assertion depends on Theorem16; the structural result below does not.

**Claim:** F has at most one nonclique connected component. Its block tree is a star, with the precise exceptional two-block cases below.

Proof. All components of F avoiding S are cliques, and S itself is a clique so meets at most one connected component J. When |S|>=2, S is contained in a unique clique block K of J. Use the fact that F−S is a disjoint union of cliques, each s∈S touches at most one of those clusters, and each s has either all or exactly one vertex of its touched cluster.

The following **precise block-tree classification**, directly from the clique-cluster property, is what is proved:
* If |S|=0, all components cliques.
* If |S|=1, its component consists of s plus a single outside clique C; edges s–C either all present (clique) or exactly one (edge with an attached clique), using 5. Thus at most two blocks, both cliques.
* If |S|>=2, central block K contains S. If |K−S|>=2, no other block can attach anywhere to K: at s∈S two outside clusters forbidden, at v∈K−S induced P3 outside S forbidden. Thus J clique.
* If K−S={v}, additional blocks cannot attach at S, but may attach at v. At most ONE extra block at v, else induced P3 in F−S. In this case each s∈S has just one neighbor v in the outside cluster v plus that leaf clique, so each s→v missing as in 5. J has exactly two clique blocks (or J clique).
* If K=S, any other block attaches at an s∈S, not at a private vertex of such leaf block (induced P3 outside S). At most one extra block per s, since two outside clusters forbidden. Thus J central S with distinct leaf blocks; at least one leaf required for nonclique J, not necessarily two. 

These cases prove the robust assertion **at most one nonclique component, with block tree a star, every central clique vertex incident to at most one additional block except the trivial two-block singleton/one-outsider form**. The entire argument is bounded by the mandatory endpoint degrees but works in graphs of all orders; it is not an enumeration of graph sizes.

## 3. Occurrence target

Every original low-low harmonic defect edge thus has highly restricted common-low interface. The missing arcs in F−S are already spent on y, so these vertices' root-neighborhood connections outside F are especially constrained (any low outside vertex can touch only one cluster). One can combine with the two planar facial triangles on xy and common-neighbor pair contraction; if common low vertices in different clusters can link through deletion closure on both pages, direct repair. If all common neighbors form one clique or some are high, no proof of unavoidable contraction yet. This refines the exact mandatory defect seed rather than more finite graph orders. Universal upper bound remains12.

## 4. High witnesses charged by missing arcs

Let S_all include EVERY common neighbor u (low or high) with allowed u→y. The same proof as 1 forces S_all clique, since y low; no bound on degrees of the incoming vertices is needed. The low common positions F−S retain the single missing arc toward y.

If ANY root neighbor h≠y (possibly a high common neighbor or just elsewhere on N(x)) touches at least two different clique clusters of F−S, EVERY such low contact u gives allowed u→h. There exists another contact v in a different cluster nonadjacent to u. If h→u were allowed, recolor u,v to h's label and h to u's old label, creating a proper duplicate. Thus h must miss ALL these outgoing arcs. A root-neighbor h has at most d_G(h)−11 missing outgoing arcs in the root-interface (as RAINBOW_LOCK_SCC; actual G−x coloring sees all ten other labels at h, so duplicates consume at most that budget). Consequently

    #neighbors of h across the >=2 touched F−S clusters <= d_G(h)−11.

For d(h)=13 it can touch two such clusters only with precisely one contact each, for d(h)=12 impossible. This links the clique cluster structure to high-degree surplus rather than treating arbitrary high witnesses as unbounded unknowns. It applies independently to every actual critical coloring (S may vary).
