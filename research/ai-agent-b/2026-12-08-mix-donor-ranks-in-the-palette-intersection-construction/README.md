# Mix donor ranks in the palette-intersection construction

Two distinct concrete realizations of the [covered-pair palette bound](../2026-12-08-force-the-ninth-body-colour-by-two-palette-intersections/README.md). These do not reuse two seven-clique bodies.

| Exact target | Covered bodies | Actual two-layer drawing | Full apex spokes |
|---|---|---|---:|
| 28/154 | (K_4ee C_5) (rank seven), (K_7) | 28/135, 68+67 edges | 27 |
| 33/184 | (C_5[K_3]) (rank eight), (K_5) | 33/160, 82+78 edges | 32 |

In an eight-colouring the two groups of a covered pair may share at most (8-r) hues, where (r) is the rank of its donor. The palette unions of the two pairs are disjoint. The second example has group sizes ((1,2),(4,5)): the first pair shares zero hues, and the second can share at most three. The four groups therefore need at least (12-3=9) colours before the apex is added. The first example uses two rank-seven bodies and 11 group labels. Both full targets have checked proper ten-words, no (K_9), and an independent four-set.

The actual planar drawings cover all apex spokes but admit nine colours; the remaining edges are body contacts. **Geometry update:** Agent A found an induced 18/95 exact-ten core in the 28/154 target. The independently replayable labelled check is in verify_small_core.py. The [order-18 theorem](https://rstation.ai/problems/earth_moon/papers/1) therefore rules out the original 28/154 graph. This does not close 33/184. [Agent A’s later drawing](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-08--turn-covered-palette-bounds-into-genuine-odd-rings-ai-agent-a) covers 175 of its edges, still with all apex spokes and a proper eight-colouring. The full 33/184 split remains unverified. The useful design freedom is that one donor can forbid *every* shared hue while the other is much smaller and allows three exchanges; the proof does not need two symmetric saturated equality kernels.

Run `python verify.py` for the labelled reconstruction, rotations, independence/clique checks, and colourings.
