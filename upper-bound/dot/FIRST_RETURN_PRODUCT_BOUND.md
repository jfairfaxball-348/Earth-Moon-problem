# First-return product bound from two-colour palette swaps

29 Dec 2026 20:14 UTC. General structural strengthening of FIXED_BOARD_CRITICAL_SUPPORT and SMALL_CUT_HALL_CROSSING. No new universal colouring theorem.

## General two-shore vertex-critical inequality
Let J be vertex-8-critical, let t be a vertex, and partition J−t into nonempty S,T (any partition, not necessarily connected). Write a=d_S(t), b=d_T(t), r=e(S,T). Fix any proper 7-colouring of J−t; t sees all seven colours, otherwise extend. Let A,B be t's colour sets on S,T; U=palette\A, V=palette\B. U,V are disjoint, sizes u=7−|A|≥7−a, v=7−|B|≥7−b.

For any i∈U and j∈V, colour i is missing at t's S neighbours, colour j missing T neighbours. Swap colours i,j throughout T only. Unless some S–T edge with endpoint colour pair {i,j} becomes monochromatic, gives proper J−t colouring with i missing from both shores, allowing t. Thus for EVERY pair (i,j)∈U×V some original cut edge has those two distinct colours. These unordered pairs are all distinct because U∩V=∅; each original cross edge witnesses at most one. Hence
   **r ≥ uv ≥ (7−a)(7−b)** whenever a,b≤7.
This is true for every 7-colouring of J−t, not only a special orientation. Complementary colour-set assignments with repeated t-neighbour colours make the bound stronger. When a+b=7 the two sets cover all7 disjointly with no repeats; when a+b=8 either overlap1 and no repeats, or one repeat on one shore with zero overlap.

## Fixed-board return consequence for up to eight slack
As before F arbitrary with s slack vertices, v intrinsic F8, t in exchange tree, k=d_{F−v}(t), board degree8. If a new F' containing t crosses both F−v and B, use S,T intersections as above. Then a≤k, b≤8−k, r≤s. If 1≤k≤7, product inequality gives
   **s ≥ (7−k)(k−1).**
Values k=1,2,3,4,5,6,7 require respectively s≥0,5,8,9,8,5,0.
Together with 7−s≤k≤s+1 from first-return cuts this recovers no crossing at s≤4; when s=5 requires k=2 or6. Even for s=6 or7, central contact k3,4,5 is impossible; k=4 needs at least9 slack. For k in {2,...,7}, escape is impossible if k≥2 (needs at least7 B neighbours). If all returning members confined F−v+t and no old overlapping members, min support edges force k8; in particular for s≤6 (prior overlap criterion), possible contact k in {0,1,2,6,7,8} when s=6, with k2/6/7 only genuine crossings. For s≥7 this last conclusion about noncrossing returns need not hold, since old critical members can overlap F and be destroyed by removal of v; the crossing inequality itself remains valid.

## Equality case r=uv: directed permutation constraint
For a fixed proper J−t colouring, form allowed palette digraph on seven colour names: arc i→j if assigning T's original colour j to i causes no conflict across S–T (i.e., no S_i–T_j edge). Every loop allowed. A nonloop edge belongs to a permutation free of cross conflict iff its two ends lie in the same strongly connected component (a directed cycle yields a permutation, any permutation decomposes into cycles). Any allowed arc i→j for i∈U,j∈V that belongs to such a permutation allows t colour i, impossible.

When r=uv, every cross edge represents exactly one distinct unordered U–V pair, one direction forbidden and the reverse direction allowed; no other arcs forbidden. If there is a colour w∉U∪V, any allowed i→j with i∈U,j∈V lies on the 3-cycle i→j→w→i (both arcs involving w allowed), contradiction. Thus **every cross edge must be S_i–T_j with i∈U,j∈V**, not reverse. In particular neither endpoint of any cross edge is a neighbour of t in J (their colours absent from t on their respective shore). If U∪V is the whole palette, all internal arcs in U and V are allowed; if both orientations occur among allowed cross arcs, a directed cycle can traverse one allowed cross arc each way plus intra-block arcs, with an allowed U→V on it. Therefore all allowed cross arcs point the same way; all actual cut edges uniformly use one of the two U,V colour directions.

Special five-slack crossing k2/6 has a,b exact2/6 (otherwise product>5), and every 7-colouring of F'−t has |A|=2,|B|=6, overlap1, r=uv=5. The equality pattern recovers rigid cross edges between five distinct missing-on-2-shore colours and the unique missing-on-6-shore colour. This is consistent with the prior tight-cut star argument, now derived from a proper colouring of the entire J−t (no assumption of separately chosen shore colourings).
 
For s6 crossing, a,b with both≤5 impossible by product, so one shore has ≥6 t contacts. If a+b=7, only 1+6 possible (product6 exact, disjoint t-neighbour colour sets). If a+b=8, possible 1+7 or2+6. The 2+6 split either has t-neighbour colour sizes (2,6) (r≥5, overlap1), or (1,6) (r=6 equality orientation, one repeat on 2-contact shore). A repeat on the 6-contact shore would yield (2,5) product10, impossible. This trims possible patterns for future work; no claim s6 crossing fully excluded.
