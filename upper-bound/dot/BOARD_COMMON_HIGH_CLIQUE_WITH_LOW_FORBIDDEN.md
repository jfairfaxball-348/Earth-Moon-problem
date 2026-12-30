# A common-deletion high clique cannot coexist with common degree-seven vertices

30 Dec 2026. K board maxdegree8, chi8, no K8, J exact common deletion set (intersection of all vertex8critical witnesses). Write M=degree8(K) intersect J, L=degree7(K) intersect J. All L-neighbors lie in J. By specialized reachable bound m=|M|>=6. **If M is a clique then L is empty.** This is an arbitrary-order structural exclusion; no finite graph search and independent of original high H.

Proof assume L nonempty and M clique. Since no K8, m=6 or7. Take y∈L; proper7coloring K−y exists, so freeze W=K−J colors from it and retain the (distinct) colors of M. If all connected components C of K[L] can now be colored from their original degree-list residual lists (7 labels minus M-neighbor labels), K colors, contradiction. Every L vertex global degree7, all neighbors J; all these lists exactly d_C. Any such C is a Gallai tree by least-degree critical theorem; if it fails, canonical bad-list structure applies. Since M labels distinct, every leaf block's private vertices have IDENTICAL sets of M neighbors, similarly for a single clique/cycle. Each M vertex has at most 8−(m−1)=9−m contacts to L (even allowing none W); total L-M contact budget is m(9−m), i.e.18 for m6 or14 for m7.

For connected Gallai C with degree7 in K,

    b(C)=e(C,M)=7+sum_blocks [7(|B|−1)−2e(B)].

Clique adding t vertices (size t+1<=7) contributes t(6−t), nonnegative, equal0 only K7. Nontrivial odd cycle length s>=5 contributes 5s−7>=18. This identity follows from block vertex/edge sums and total low degree7.

Single-block cases:
* single vertex or clique C order s>=1 (includes K1/K2): since its lists identical in any bad assignment, its M-neighbor sets coincide, count 8−s. It and these common M neighbors form K8 because M clique, impossible.
* single odd cycle length>=5: bad lists all same two colors, hence same FIVE M neighbors at every vertex. Each such M vertex sees >=5 L vertices, exceeds cap2 or3. Impossible.

Multiblock C has at least two leaf blocks. Each leaf clique with l>=1 private vertices has 7−l common M neighbors in bad assignment; since l<=6 (no K8), at least one such M contact, so l<=9−m (cap per M). A longer odd-cycle leaf has at least4 private vertices and FIVE common M neighbors, impossible cap<=3. Therefore:
- m=7: l<=2. Each leaf clique contributes at least5 to block sum, so b(C)>=7+10=17>14. Impossible.
- m=6: l<=3, leaf contributions l(6−l) =5,8,9. To fit b(C)<=18, both leaves MUST l=1 (contributions5+5), no other leaves, and every remaining block must contribute0 (only K7, since next positive contribution>=5). Two K7 blocks cannot meet (cut vertex degree>=12>7). Since block tree connected with no additional edge/other blocks beyond the two leaves, at most ONE K7 block, or none. If one, the two leaf edges attach at distinct K7 vertices (otherwise degree>=8). Five private vertices of the K7 each have exactly6 internal neighbors and one M neighbor; canonical bad lists on them must be identical (their block palette), so their COMMON M site sees >=5 low vertices, cap3 contradiction. If no K7, C is a 3-vertex path. Both endpoints see six M sites (all of M), hence same singleton available color c (the seventh unused label). Center has a 2-list, can use a color different from c, so path colors. Equivalently its two edge block palettes cannot be the same singleton in a bad assignment. Contradiction.

Thus no uncolorable C, contradicting K. Therefore any common deletion set with M clique is ALL HIGH, and m6 impossible since J then |J|6 below min degree6. Hence m=7 and J=K7 (all degree8). This feeds exactly BOARD_K7_COMMON_DELETION_PALETTE, whether or not some of its high vertices are existing S overloads. For all-new-high J, the only surviving nonclique M possibility is separate. Universal bound remains12.
