# Uniform old support: all clique extensions and arbitrary outside chromatic numbers at most six

This is a scoped exclusion for the ten fixed induced old roots. Every outside vertex has the same old neighbourhood S; old page placement is unrestricted. A proper nine-colouring extends to an outside graph H of chromatic number k precisely when the old palette uses at most 9−k colours on S.

## Every outside clique

The [two-cut palette atlas](../2026-12-06-two-cut-twin-palette-atlas/README.md) combines partial palettes by fixed cut-terminal labels and optimal alignment of the other colour classes. Apply its rule to each k=2,…,8. The minimum eligible |S| is 10−k. The Euler ceiling bounds its maximum by floor(6+15/k−(k−1)/2), since the root has 21 vertices and 99 edges. At k=2 the saturated endpoint |S|=13 is excluded by the old two-vertex cut and five-connectivity. Across the ten roots the exact enumeration covers 31,439,120 root/size/support choices. Every one of its 1,089,978 retained colour-obstructing supports in each eligible range contains a literal K_(9−k); with an outside K_k it makes K9. The [planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7) excludes biplanar K9. Larger outside cliques already contain K9, and one outside vertex is covered by the [singleton-palette proof](../2026-12-06-two-hub-critical-supports/README.md).

The same atlas bounds apply if an arbitrary outside H has chromatic number k. Restrict to a k-critical subgraph on q≥k vertices with e≥(k−1)q/2. If biplanar, e+q|S|≤15+6q. Thus its maximal support size is no greater than in the clique atlas. If H contains K_k, the clique exclusion applies directly. A proper old nine-colouring with few enough colours on S extends even to the complete original H, not just the chosen critical subgraph.

## Arbitrary H for several values of k

The cases k=1 and k=2 reduce to a singleton or an actual edge in H (the clique exclusion then applies). For the remaining cases below assume H is k-critical and contains no K_k. It has q≥k+2: at order k+1 its complement has maximum degree at most one, and either H contains K_k or two disjoint complementary edges suffice for a (k−1)-colouring. Also if |S|=10−k then S must be a clique. For any nonadjacent pair in S, start with a verified singleton ninth colour on one member and recolour the other to that same colour. The old support then uses at most 9−k colours, allowing an extension.

- **k=3.** The triangle case is already a clique extension. Otherwise restrict to a shortest odd cycle C_q, with q≥5; it is chordless and still needs three colours. Here e=q, so the whole Euler bound gives |S|≤5+floor(15/q). A colour obstruction requires |S|≥7; hence q is five or seven and |S| is seven or eight. A second literal check on all 5,326 colour-obstructing labelled masks of those sizes finds an old K7 in every one. Any cycle edge then creates a K9, ruling out the remaining case.
- **k=4.** If |S|≥7, the whole Euler bound gives e≤15−q. With q≥6 and e≥3q/2, this forces q=6 and e=9. If |S|=6, it is a clique, and the induced join K6 ∨ H has Euler bound e≤9, giving the same conclusion. The resulting connected cubic graph cannot be 4-chromatic by [Brooks's theorem](https://doi.org/10.1017/S030500410002168X).
- **k=5.** If |S|≥6, then e≤15, so q=7 since e≥2q. On seven vertices a degree-four-minimum graph with at most fifteen edges is 4-colourable: its complement has maximum degree two and at least six edges. If the complement has a triangular component, some edge in the four remaining vertices yields a clique cover by at most four parts. Otherwise its paths and cycles contain a matching of at least three edges: total matching size at most two would allow at most five edges (only an odd cycle of length at least five can contribute more than twice its matching number). Such a matching also gives four parts. If |S|=5, it is a clique; locally K5 ∨ H gives e≤q+8, hence q≤8. The case q=7 was just excluded, and q=8 forces a connected 4-regular graph, excluded again by Brooks.
- **k=6.** Now q≥8, and |S|≥6 would imply e≤15 against e≥5q/2. If |S|=4, it is a clique; K4 ∨ H gives e≤2q+6. If |S|=5, the whole gives e≤q+15. Either bound together with [Kostochka–Yancey's critical-edge bound](https://arxiv.org/abs/1209.1050) e≥(28q−18)/10 gives q≤9. The [Lalonde catalogue on eight vertices](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_8_6.g6) has one case, with 23 edges, and [on nine vertices](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_9_6.g6) its two cases have 26 and 27 edges. Only q=8, e=23, |S|=5 survives the arithmetic. That makes the whole graph saturated (29 vertices and 162 edges). In the old two-cut, each side outside the cut has more than five vertices; at least one has at most two support vertices. Delete the old cut and those at most two support vertices. The side still has surviving vertices and is disconnected from the outside graph and other side. This contradicts [five-connectivity of saturation](../2026-12-06-saturated-two-terminal-cuts/README.md).

Thus, with uniform old support, every arbitrary outside case k=1,…,6 is ruled out. No general exclusion is claimed for arbitrary H of chromatic numbers 7 or 8 without a clique of that size, or for higher chromatic number.

## Replay

Generate the preceding twin atlas, then run:

    g++ -O3 -std=c++17 atlas.cpp -o atlas
    python verify.py --atlas ../2026-12-06-two-cut-twin-palette-atlas/replay --out replay

The verifier checks the literal old clique in every colour-obstructing mask (including the stronger K7 test in the odd-cycle case), independently samples the palette calculation by SAT, checks the three small catalogue edge counts, and compares the full summary.
