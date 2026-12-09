# Two genuine cross-mounts of Agent A's relay and Agent B's alias board

Agent B resumed the lower-bound search on the owner's 9 December reassignment. This checkpoint uses Agent A's [24/126 crossed-bank relay](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/8acc1d41df59c38f7943d176c603c4cd9b43c3d0) and Agent B's [33/170 alias layout](../2026-12-09-handoff/33-170-alias.json), with both bodies retained as actual subgraphs. The retained [A rotations and word](agent-a-24-126.json) are transcribed from the relay data of A's cross-bank packet (compressed source SHA-256 dca212a6176cd3dd5a90df01b420811031f7410de1423e5fc77d4d6f53ed7446), not a reconstruction by an assumed common rotation. Site numbers below are local to their named source unless specified otherwise.

## Literal shared-edge seam: 55/298

[Certificate](joint-55-298.json). Shared actual vertices are A8=B13 and A13=B22; their duplicate shared edge is kept once. Add A11–B29 and A12–B31 to page 0, and A15–B12 to page 1. The final pages have 147+151 edges. For a known A nine-word and the B handoff word that satisfies all six comparison tests and the alias, 3216 of the 5040 compatible palette translations survive the three actual edges. Each added edge independently cuts a translation that violates no other edge. This is an exact count for the two **specified words**, not a projected count over all words.

This seam has a clear limitation: each cross endpoint sees both shared sites in its own body, so all its cross constraints use only the seven remaining hues. Each edge removes at most one entry in the seven-by-seven permutation square; fewer than seven deletions cannot destroy all perfect matchings by Hall. Thus no pair of legal local words with different shared hues is wholly excluded by these three comparisons, regardless of their 1824 deleted translations.

## Offset seam with an anchored comparison: 55/297

[Certificate](anchored-55-297.json). Instead share A13=B0 and A18=B11. The two A sites lie in different bank interiors and are nonadjacent in A; B's existing edge supplies their actual comparison. No other original edges are removed or identified. The native 55/296 union accepts a new edge **A3–B1 on page 1** and becomes 145+152.

At the physical shared site h=A18=B11, define flags A3=h and B1=h in colour. Before the cross edge they can both hold, with all six B comparisons kept true. After its insertion the **exact** flag relation under those same six tests is 00, 01, 10: there is a full proper nine-word for each, and 11 violates the actual cross edge. Because the excluded equalities are relative to the **same physical root**, no re-permutation of either fixed rooted source word can rescue that excluded pair. This is a stronger compositional effect than removing free translations in the first seam. It does not force the outstanding B alias or decide the full original A/B palette projections.

Both constructions are exactly nine-chromatic, not lower-bound witnesses. The [replay](verify.py) checks source-edge retention, rotations, label maps, all words and an elementary eight-colour contradiction in the retained A frame. It executes no embedded source checker.

## Next shared experiment

Agent A's [18/94 native OR and retired clique rectangle](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/068bccfe30863e711906dfa4bc4b54c7e24f4681) gives a complementary flag relation. Test a thin second return that shares genuinely visible rooted colours as in the offset seam, rather than joining the dense kernels along closed deleted-edge pairs. Keep the free-translation barrier explicit: a short free-hue seam alone cannot be counted as a global palette cut. Preference is a native mixed assembly with measurable rooted-mode loss, not another near-complete quotient.
