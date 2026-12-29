# Order 20 with 76 edges: K7-free reduction

29 December 2026, 01:25 UTC. **Partial theorem, hand proof using existing independently replayed J13 classification.** Addresses the sole carrier-11 profile from CARRIER11_AFTER_ORDER19.md, but only its K7-free case. The K7-containing case at order 20 is still open here. No Biplanarity or BK9 assumption in this graph-theoretic result.

## Statement

If F is vertex-8-critical, max degree≤8, order 20, and e(F)≤76, then F contains a K7. Indeed by the already established non-Ore bound its edge-minimal spanning critical subgraph has e≥ceil((27*20−13)/7)=76, so F itself is edge-critical with exactly 76 edges. It has twelve degree-eight and eight degree-seven vertices, and no K8. Suppose no K7.

Choose a degree-eight vertex with two nonadjacent non-neighbours (there are 11 non-neighbours, not a clique). Thus an independent triple T exists with degree sum≥22. Let J be a 7-critical subgraph of F−T, |J|≤17. For J of orders 17,16,15,14, the non-Ore KY edge minima are 56,52,49,46 (none of these orders is 1 mod 6). The exterior has respectively 3,4,5,6 vertices, contains independent T, has degree sum≥22+7*(number of vertices beyond T), and at most 0,3,7,12 internal edges. Adding these minima to e(J) gives respectively 78,78,78,77, impossible. If |J|=13, the exterior seven vertices have degree sum≥50, and at most 18 internal edges (K4 joined to independent T). Hence e(J)≤44 and ≥41.

If |J|≤12 then the same Gallai join argument as ORDER_15_17_EXCLUSION forces J=K4∨C5. F induces this subgraph and its K4 is saturated. If its 11-vertex exterior is 6-colourable, the previous one-unused-colour extension works (every cycle vertex has ≤2 neighbours outside). Otherwise the exterior contains a 7-critical subgraph J' on at most 11 vertices, again necessarily K4∨C5 by the same join argument and no K7. Both K4 apexes are saturated. Only two vertices x,y of F are outside the two joins. Colour the two cycles with disjoint triples of colours, then each apex clique with its own complementary four colours. If x and y are nonadjacent give both the unused seventh cycle colour p (neither has an apex neighbour). If adjacent, give x colour p. Vertex y has at most seven neighbours in the two cycles (since adjacent to x). In one cycle it misses at least one vertex z. Use a 3-colouring of that C5 with z the singleton colour class, possible because C5−z is bipartite. Give y the colour of z; y is adjacent to no vertex with that colour. Colours of the other cycle and both apexes do not cause conflict (disjoint cycle palettes, no edges to apexes). Thus F is 7-colourable. This handles the small-join alternative even when exterior not 6-colourable.

## The order-13 J cases

Write U for the four vertices outside J and T, so the exterior is a subgraph of K4∨I3 with T independent. Let r=18−e(F−J), and z=e(F[J])−e(J) count extra edges. Put j=e(J)∈{41,42,43,44}. The exterior cost is e(F−J)+cut=76−j−z, so the number of degree-eight exterior vertices is

    d_ext8=(18−r)+(76−j−z)−49 =45−j−z−r.

Since T includes at least one degree-eight vertex, d_ext8≥1. Thus r+z≤44−j. This relation includes the possibility that J is not induced. Write m_u for the number of missing K4∨I3 edges incident with u∈U. All exterior vertices' lists are obtained by avoiding colours used on their J neighbours.

### j=41 (7-Ore)

The balanced split endpoints of J are saturated and can share colour p. At most three extra edges in F[J] (r+z≤3), none incident with the endpoints, go between the K5 and K6 sides. Assign the six non-p colours to K6, then colour K5 with five distinct non-p colours avoiding at most three total forbidden incidences. Hall applies (a deficient subset of k≤5 would require ≥k(7−k)≥6 forbidden cells). Both endpoints p. Give all T colour p. For each u∈U, among non-p colours at least d_ext(u)−2=4−m_u remain, since it has at most 8−d_ext(u) neighbours in J.

The four vertices U can be coloured from these lists, because ≤3 edges are missing from the intended K4∨I3:
- No missing U-U edge: total list deficits from four are at most three. Hall failure in a clique of order four would require ≥k(5−k)≥4 deficits.
- One missing U-U edge: total list deficits≤4. Any Hall failure when trying four distinct colours must involve all four lists (subsets of size two or three need six deficits; no vertex has four deficits). It then requires all lists equal to the same three-set (all four have one deficit). The two nonadjacent endpoints of the missing edge can share a colour, and the two remaining vertices take the other two.
- Two missing U-U edges: if disjoint, U is C4 with lists≥2 and is 2-choosable. If sharing an endpoint, U is a triangle+pendant. Pendant has at least one colour and if just one, colour it first (its unique neighbour has ≥4 before this, since the possible third missing edge is incident to the pendant). The triangle lists are otherwise ≥2 with at most one size two (at least two have ≥3), so Hall colours it. If pendant has ≥2, colour triangle first and extend.
- Three missing U-U edges: no missing T-U, all lists have length≥d_U(u)+1; greedy works.

Thus F is 7-colourable.

### j=42 (one non-Ore J shape)

The independently replayed J13 classification [ORDER19_NO_K7_REDUCTION.md](ORDER19_NO_K7_REDUCTION.md) shows J is the two outer K4 graph (A,B outer cliques, middle K4 P∪R, join A-P and B-R, saturated apex w joins A∪B). Here r+z≤2, and exterior high-degree count =3−r−z. Colour w with p, middle K4 distinct colours including p, and each outer K4 with four remaining non-p colours avoiding its associated middle pair. Extra F[J] edges (at most two, none at w) may go A-to-B, A-to-R or B-to-P, giving at most two additional forbidden incidences. Colour A then B, respecting them by Hall (each clique has at least a common base set of four admissible colours before the extra incidences, and ≤2 extra forbidden cells cannot cause Hall failure). Middle vertex m sharing p has degree seven in J and at most one exterior neighbour. All T can take p, except possibly one vertex t* adjacent to m.

For each u∈U, the list of non-p colours avoiding J has length ≥5−h_u−m_u, where h_u=1 if u has degree eight in F, else 0. If t* exists, p is already forbidden there, so its non-p list has length ≥4−h_t*−m_t*≥1. It suffices to colour U and t* from these non-p lists, even treating t* adjacent to every U vertex. We verify the short list-size cases:
- r=0: each U list≥4 and at least one U vertex is degree seven, with list≥5 (at most three exterior degree-eight vertices). t* list≥3. Hall gives distinct colours.
- r=1: at most two exterior degree-eight vertices. If missing edge T-U, one U affected, other lists≥4 and at least one≥5; affected U list≥3, t*≥2. Hall holds. If missing U-U, two endpoints affected (lists≥3), other lists≥4. If an unaffected U has degree seven its list≥5 and Hall holds. Otherwise both unaffected vertices have degree eight, affected endpoints degree seven have lists≥4, so merge them (intersection≥2) and colour the resulting four groups (merged list≥2, other two≥4, t*≥3) by Hall.
- r=2: at most one exterior degree-eight vertex. If no missing U-U edges, each U list≥2, at most one list≤3, and at least one unaffected degree-seven U list≥5. t* list≥1; Hall for five distinct colours follows by checking subset sizes. If one missing U-U and one missing T-U, at most one U list≤2 and at most two U lists≤3. If an unaffected low U exists its list≥5 and Hall works. Otherwise all three affected U vertices are degree seven and the sole unaffected U is degree eight, all four have lists≥4; merge the nonadjacent low endpoints (intersection≥2), Hall with two other lists≥4 and t*≥1. If two U-U edges are missing and share an endpoint, there is one unaffected U; if low, its list≥5 with at most one other U list≤2 and at most two ≤3, so Hall. If the unaffected vertex is the sole high, affected low lists≥3,4,4; merge a missing pair with lists≥3 and ≥4 (intersection≥1), and the other two lists≥4 and t*≥4 suffice. If two misses are disjoint, choose a missing pair of degree-seven endpoints (exists since at most one high); both lists≥4 so intersection≥2, other two U lists≥3 with at least one≥4, and t*≥3. Hall for the merged four groups applies.

If t* does not exist, omit its class from the same Hall arguments. Nonadjacent merged U vertices may share colour; imposing further distinctness only strengthens the colouring. This handles j=42, including noninduced J.

### j=43 or 44 (any proper 7-colouring of F[J])

Choose an arbitrary 7-colouring of F[J], possible by F-criticality. For j=44, r=z=0 and there is one exterior degree-eight vertex; for j=43 r+z≤1 and there are at most two exterior degree-eight vertices, at most one if r=1. Use full seven-colour lists for exterior; aim to give T colours from a selected three-colour set P, and U four distinct colours from its complement. A U vertex has at most 1+h_u+m_u forbidden colours. If no U-U edge is missing:
- each U forbids at most three colours, with at most one forbidding three and at most two forbidding two or more.
- restricted to the four-colour complement of P, all lists are nonempty; any two have union≥2, any three union≥3; all four can fail only if some colour is forbidden by every U and is not in P. There is at most one such common-forbidden colour because total U forbiddances≤6.
If the one missing edge is U-U, at most three U vertices can forbid two or more colours; at most one forbids three. The only additional Hall obstruction (three lists with union≤2) would require the three U vertices with two forbidden colours to share exactly one common forbidden two-set Z (if a vertex forbids three, at most two U forbid ≥2, so this obstruction cannot occur). Put one colour of Z into P if present. If there is also a colour forbidden by all four U, it lies in Z and choosing it resolves both. Thus in all cases at most one required colour z in P suffices to ensure Hall for U. We can impose such a choice, or choose any z if none required.

Each T vertex has at least three available full colours except possibly the one incident with a missing T-U edge if it is degree eight, which has at least two. Total of the three list sizes≥8>7, so two lists intersect. Choose their common colour and a colour available to the third vertex, in addition to z; pad to three distinct colours if needed. Then each independent T vertex has a colour in P, and four distinct complementary colours are available for U by Hall. Thus F is 7-colourable.

## Conclusion

All K7-free alternatives at n20,e76 are excluded, using vertex-criticality, Gallai, KY, and the finite two-graph J13 classification independently reproduced earlier. This strengthens the sole remaining carrier-11 profile: it would have to contain a low K7 inside its residual F. It does not itself exclude the K7 case. The all-order interval remains unchanged. This long list-extension argument is unreviewed; check it separately before relying on it.
