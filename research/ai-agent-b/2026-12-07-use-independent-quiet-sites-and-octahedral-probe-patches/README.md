# Use independent quiet sites and two octahedral probe patches

Four actual paired-fan targets call for a different right geometry from [the sparse 11/29 Hajós bank](../2026-12-07-mount-both-paired-fans-on-a-sparse-six-hue-Hajos-bank/README.md), which already supports two originals.

**Scope.** In this complementary-quiet construction, two selected right vertices are active on each plane and isolated from the right frame on the other. Each active vertex sees the two opposite probes by real edges and uses two virtual edges to reserve the native fan's triangular mounting boundary. The two edges within the probe pairs are reserved on both sheets. This is a specified augmented mounting model, not a requirement on every original graph.

On each sheet the four probes and its two active right vertices have ten edges before the actual cross-pair probe edges: eight from the right vertices and two pair seams. An edge between the two active right vertices, if present in the right bank, is forced onto this sheet. The planar capacity on six vertices is twelve. Since there are four actual cross-pair probe edges to place across the two sheets, each active pair must be nonadjacent. Opposite-sheet isolation already forbids edges across the two right pairs. The four selected right vertices must therefore be independent. This explains why the sparse Hajós bank, of independence number two, is unsuitable for this particular stencil.

**Constructive alternative.** The [13/43 K5-free right bank](../2026-12-07-build-a-K5-free-six-colour-right-bank/README.md) has five independent Mycielski clones, so select four of them. Place one perfect matching of the cross-pair probe edges on each sheet, taking the complementary matching on the other sheet. Both six-vertex patches are planar octahedra: the two right vertices are the poles and the four probes form the equator. This gives two compatible patch graphs before the remainder of the right bank and all fan bodies are mounted. It is not yet a split of those larger pieces.

Run `python check.py` with NetworkX.
