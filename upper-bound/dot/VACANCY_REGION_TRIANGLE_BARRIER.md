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

## Singleton-only closure as an actual list-critical region

For this section use singleton vacancy shifts only (no Kempe swaps changing the colors outside S). Every vertex in T keeps its initial color, since it never becomes the vacancy. Let J=G[S], and for v∈S let L(v) be the eleven colors excluding those on its fixed T-neighbors. Every reachable vacancy state at v gives a proper L-coloring of J−v. J itself is not L-colorable, or the fixed exterior would color G. Thus J is **vertex-minimal non-L-colorable for these fixed lists**, not merely a set of reachable roots.

Write t_v=d_T(v), c_v=number of distinct fixed colors on T-neighbors, and
    epsilon_v = d_J(v)−|L(v)| = d_G(v)−11−(t_v−c_v) ≥0.
At a vacancy state, all colors of L(v) occur among its J-neighbors. If w_v counts J-neighbors whose colors are forbidden by the exterior, the number of blocked moves along J-edges is ≤2 epsilon_v−w_v: a repeated allowed color appearing m≥2 times contributes m blocked moves and m−1 excess, while each forbidden-color occurrence contributes one of each. In particular all J-edges from v are always available iff epsilon_v=0.

Standard degree-choosability implies the subgraph induced by the tight vertices {v:epsilon_v=0} is a Gallai forest (delete any non-Gallai block, color its proper complement from the lists, and restore with enough residual colors). For original degree 11, t=0 and epsilon=0. For original degree12:
* t=0: epsilon=1, two same-color blocked J-neighbors;
* t=1: epsilon=1, one forbidden-color J-neighbor and all J-neighbors mutually distinct in color. Exactly one J-edge blocked;
* t=2: its two exterior neighbors must share a color, epsilon=0, all J-neighbor colors are the ten allowed colors exactly once.
Thus the boundary vertices with exactly two exterior neighbors join all original degree11 vertices in a genuine Gallai forest.

If m(v) is the number of reachable singleton states with vacancy v in this finite connected state component, each original J-edge gives a partial bijection between the two fibers (shift and its reverse). For tight v, every state has a shift along each J-edge, hence m(v)≤m(u) for every neighbor u, with equality on tight-tight edges. The reachable region has frozen exterior, and state counts cannot be replaced by uniform vertex counts without proving additional balance. This may be useful for a charge on the state graph itself.

## Reverse all-order deficit charge

Suppose G is completed to two triangulations, with b shared edges, so total deficit sum(12−d)=24+2b. Let S be a reachable vacancy region and T its nonempty complement. Assume |S|≥2 (automatic from a degree-11 root). Put a_S=#original degree-11 vertices in S, E_S=sum_{high h in S}(d(h)−12), E_touch the part of E_S from highs with a T-neighbor, E_notouch=E_S−E_touch, and w=e_G(S_low,T). Denote by C the total number of components of T across both layers, q the total number of occupied faces of the two restricted T-layer drawings (faces containing at least one S vertex). Let c_H count saturated exterior links in the original triangulations from high vertices of S (all their layer neighbors in T). Write s_T for shared internal T edges and s_cut,H for shared cut edges from S highs to T.

Then
    w ≤ a_S + E_touch − E_notouch + 6(C−2) + 2c_H−6q
                       −2(b−s_T−s_cut,H).                       (R)

In particular, if T is connected in BOTH layers,
    w + 12 ≤ a_S + E_touch − E_notouch.                         (R2)

Proof: Count M facial triangles with exactly two T vertices, over both layers. Each S apex must be high (Lemma 1). Euler/occupied-face counting on the T restrictions gives
    2M ≥ delta_T + e_G(S,T)−2s_T−6C−12+6q,
where delta_T=sum_T(12−d). For a high apex h, the number of consecutive T-T pairs in each original cyclic link is at most its number of T-neighbors there minus one if nonempty, plus one if fully saturated. Thus
    M ≤ e_G(S_high,T)+s_cut,H−r_H+c_H,
where r_H counts (high h, layer) contacts into T. Combining,
    delta_T+w ≤ e_G(S_high,T)−2r_H+2c_H+6C+12−6q
                  +2(s_T+s_cut,H).
For each touching high h, e(h,T)≤2(d(h)−11) and r(h)≥1, giving e(h,T)−2r(h)≤2(d(h)−12); nontouching highs contribute zero. Substitute delta_T=24+2b−a_S+E_S and rearrange to (R). In each layer a saturated S vertex occupies an individual face of the T restriction (its full cyclic star). Hence c_H≤q, and 6q_i−2c_H,i≥6: for q_i=1 there cannot be saturation since S has ≥2 vertices, while q_i≥2 gives ≥8. This proves R2.

This is the reverse counterpart to the deleted-region charge, with different degree coefficients because reachable highs may have TWO blocked incidences per duplicate extra. It does not assume S is deleted or connected. If its complement is connected in both layers, the reachable region must be globally large in the original degree-11/high-excess measure, and must have at least that many units beyond low boundary contacts. To force a contradiction need control reachable highs, complement layer components, or connect this to the identification closure. No proof that R2's connectivity condition is unavoidable.
