# A triangle barrier for global vacancy reachability

29 Dec 2026, 23:15 UTC. Critical-coloring route independent of bootstrap identification. A reachable region may be arbitrarily large and is defined by the actual state graph, not a bounded-radius test.

Let G be a finite non-11-colorable graph, and assume G−x has a proper 11-coloring. A state is a proper coloring of all but one vertex. From a state with vacancy v, one can shift the color of neighbor u to v, leaving u vacant, iff that color occurs uniquely in N(v). One may also allow arbitrary Kempe interchanges on the colored vertices. Define S as the set of all vacancy locations reachable from the initial state under these reversible operations, and T=V(G)−S. The arguments apply to singleton shifts alone as well as the enlarged state graph with Kempe moves.

## Lemma 1: outside-neighbor color classes

For every v∈S, choose any reachable state at v. Its neighbors see all eleven colors, or G would be colorable. Every neighbor in T belongs to a duplicate color class in N(v) (otherwise shift there). There are at most d_G(v)−11 such classes, and at most 2(d_G(v)−11) vertices in all duplicate classes. Every class is independent.

In particular:
* a reachable degree-11 vertex has no neighbor in T;
* a reachable degree-12 vertex has at most two T-neighbors; if two, they share the one duplicate color and are nonadjacent;
* **no triangle with exactly one vertex v in S and two in T can have d_G(v)≤12.**

This last condition is strictly stronger than a bound on the cut degree alone.

## Lemma 2: every nontrivial unreachable layer component requires a high witness

In an edge-maximal biplanar G, complete both planar layers to triangulations. Let S be nonempty. In either triangulated layer, any connected component K of T of order ≥2 has a triangular face with two vertices in K and its third vertex a reachable **high** vertex in S.

Proof: since the layer is connected and K is proper, some u∈K has a layer neighbor in S. As K is nontrivial, u also has a K-neighbor. In the cyclic link of u there is a transition between a K-neighbor and an S-neighbor (outside K is S for a neighbor of u). This gives the required face, whose S apex must be high by Lemma 1.

Consequently if S contains no high vertices, T is independent in each layer and therefore in G. In particular H, the graph of all original high vertices, is independent. Under the repo's conditional BK reduction (H not 3-colorable), **from every initial degree-11 vacancy state some high vertex is reachable**, regardless of total graph order, with singleton shifts alone. This is a genuine global occurrence/reachability statement, not a proof of extendibility: moving a vacancy to high degree does not make it colorable.

If the layers are edge-disjoint, distinct nontrivial T-components in each layer require distinct high-to-T incidence pairs. Each reachable high h has at most 2(d(h)−11) T-neighbors across both layers. Therefore the total number of nontrivial components of T across the two layers is at most sum_{h∈S, d(h)≥13}(d(h)−11). With shared edges count the layer incidences separately. For a degree-13 reachable high witnessing such a face, its vacancy-neighborhood must have two distinct duplicated colors, each occurring exactly twice (not one triple), since the two T face vertices are adjacent and cannot share a color.

## Next structural obligation

Use the global reachable-region triangle barrier together with the deficit/occupied-face charge from [BOOTSTRAP_DEFICIT_BARRIER.md](BOOTSTRAP_DEFICIT_BARRIER.md), and actual Kempe information to control high witnesses. Unlike the bootstrap D-set, S is a set of possible vacancies (not a set greedily deleted and simultaneously uncolored). The constraint is on a reachable low vertex's *outside* neighbors, so the direction of triangles in the charge is reversed; do not conflate the reductions. No universal eleven-color theorem yet.
