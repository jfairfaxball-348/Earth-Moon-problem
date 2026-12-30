# Quadratic termination with arbitrary high degrees confined to a clique

30 Dec 2026, 03:13 UTC. Strengthens [NO_QUADRATIC_LOW_TERMINAL.md](NO_QUADRATIC_LOW_TERMINAL.md) for highly relevant post-removal exteriors in the four-high K4 programme. Unconditional graph-theoretic theorem; application to existence of a suitable 10-colorable residual uses stated high partition, not BK.

**Theorem.** Let r≥5, H be an r-colorable K_(r−1)-free graph, and assume the vertices of current degree ≥r+2 induce a clique (arbitrary degrees allowed). Then there is NO nonzero degree≤2 polynomial invariant on r+1 colors. For r=10 this permits an arbitrary high-degree clique of vertices in a 10-colorable K9-free exterior; all remaining vertices need only have current degree≤11.

Proof uses spare-color matrix/ordered witnesses from SPARE_COLOR_INVARIANT_HIERARCHY. Write α_v diagonal, β_uv off-diagonal supported on edges; row sums of β to each other color class equal α_v. Call current degree≤r+1 vertices ordinary.

If α_u≠0 at ordinary u, it has ≥r−3 singleton-color neighbors (2(r−1)−(r+1)); all singleton neighbors are supported and form clique by common-palette rule, and every other class has a support neighbor complete to the singleton set. Adding u and one such other support neighbor (or just all singleton if none) yields K_(r−1), contradiction. Thus ordinary diagonals zero.

If β_uv≠0 for ordinary u,v, zero diagonals require each has ≥2 neighbors of the other's color to cancel weights. Other r−2 colors common by triangle saturation. Each endpoint has at most ONE extra neighbor beyond those (degree≤r+1), so ≥r−4 other colors clean (singleton common on both sides). If ≥r−3 clean then clean clique + u,v is K_(r−1); if exactly r−4, two distinct spoiled classes each with a singleton side. Include one such common representative adjacent to all clean vertices (ordered witness), again K_(r−1). Thus all ordinary–ordinary offdiag zero.

The remaining higher-degree vertices are a clique, hence each occupies a different color in every r-coloring. For any ordinary u, its zero-diagonal row now supported only on that clique, so sum for each color equals at most one weight and is zero; all ordinary rows vanish. Any row in the high clique is then also supported on that clique, which uses fewer than r colors (K_(r−1)-free). At least one empty color in its support forces common row sum α=0, then each unique supported coordinate zero. Thus P top zero; linear invariant absent by spare label. Done.

## Four-high K4 bridge to the original residual programme

Let G be hypothetical min Earth–Moon counterexample with original four highs inducing K4. Remove two successive maximal independent sets A,B containing two different high vertices (each chosen in the still-remaining graph). All ordinary remaining vertices have current degree≤10. The two remaining original highs form a clique. Result H is 10-colorable: remove two more successive maximal independent sets containing those two highs; residual all ordinary Δ≤8 and no K9, Brooks colors with 8, add the two reserved colors. Also χ(H)≥10 because otherwise A,B two reserved colors give G≤11. H K9-free. Thus a SINGLE nonzero quadratic invariant on this TWO-set residual is enough to contradict G, despite arbitrary degrees of its two remaining highs. It need not be all-low or vertex-critical, and no BK needed in this particular bridge.

Central occurrence task: use initial independent set A (possibly high vertex in it) and residue elimination on independent B to produce a nonzero degree≤2 descendant. This asks for a global capacity matching / small excess budget on two successive maximal independent sets, not a bounded graph order. The next note gives the general independent-set invariant including high vertices.
