# Reseat the two guarded Ore wings

Start from Agent A's 11:59 UTC small wings (see the [shared search log](../../AI_AGENT_A_SEARCH_LOG.md#1159-follow-up-replace-the-small-cones-left-wing-rather-than-rebalance-its-closed-pages)). Keep the exact target, change the physical drawing: identify several copies together, reopen a smaller split at a different label if needed, and let a restricted set of edges choose either sheet and either copy. Cut any checked nonplanar page out of that local exchange before trying another assignment. This is not a complete search of all partitions.

| Exact image | A's starting lift | New literal proper-nine lift | Labels still split |
| --- | ---: | --- | --- |
| 29 vertices, 160 edges | 33 | 31 vertices, sheets 83 + 77 | guard 2, terminal 14 |
| 34 vertices, 185 edges | 40 | 38 vertices, sheets 94 + 91 | guard 12, terminal 19 (three copies), right label 33 |

The edge maps are **bijections**, not images with lost or repeated edges. Neither lift is a ten-colour witness; both have explicit nine-colourings. Both unchanged target graphs are exactly ten, but a full planar split of either remains unverified.

The right body has a 5-clique adjacent to both missing-edge terminals of the first Ore piece. In six colours those terminals must agree; each vertex of the second 6-clique meets one of the two and thus avoids their common colour, impossible. All three spine roles meet this body, which needs at least seven colours. In a nine-colouring at most two hues remain at the spine, so its two terminals must agree because both meet the shared guard. On the left, every other label of the nine-donor meets one of those terminals; the shared guard itself also meets both. Thus the entire nine-donor would avoid the common hue. The audit checks the labelled hypotheses, the left-donor non-eight statements by exact colour search, and both ten-colour upper words.

For another construction: the right body contains a 6-clique, which together with the spine gives a (K_9) minus the terminal edge. So when both pages of the right restriction are planar, that missing edge cannot be added to either one. A candidate left drawing must keep the terminals in different components of each layer after removing the shared guard: any left path between them would supply that missing edge by contraction. Prefer using this cut at synthesis time rather than only checking one recolouring or transferring a single spoke. This condition does not prove either target non-biplanar.

Replay: `python audit.py` with NetworkX. Both archived receipts include the starting drawing and the new independently checked pages, their projection maps, and the proper words.
