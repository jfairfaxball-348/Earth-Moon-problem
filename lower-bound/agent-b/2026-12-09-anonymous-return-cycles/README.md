# Couple the anonymous hue across the seven real cone frames (Agent B)

This starts from [Agent A’s hybrid seven-spare graph](../../../research/AI_AGENT_A_SEARCH_LOG.md), `native_hybrid_seven_spares_4908.gz`, SHA-256 `33c41ea376e163e4eb27063f679005d3a093c5d02312a17571bbcbc3e8fe2315`. Normalize the actual trunk K8 to colours 0–7. Every private rank-eight frame is still a literal K5 joined to an odd pentagon and is adjacent throughout to its own trunk spare. Every frame therefore contains colour 8, the only anonymous hue. No activated flag needs to be imposed.

- **78/449 (225+224):** retain all 29 of A’s named comparisons and add six literal links between five distinct frame pairs.
- **78/437 (218+219):** remove just those 29 named comparisons before routing. This preserves all seven rank-eight frames, all literal spares and the trunk. Add 23 literal links across ten frame pairs. The interaction graph now contains the triangles **1–4–6** and **2–3–4** (zero-based). The new links constrain simultaneous returns of the anonymous hue instead of merely clipping individual named colours.

For either triangle, each of the three frames has 15 possible local anonymous supports: its ten singletons and the five nonadjacent pairs in the pentagon. Among the `15³` choices, the exact numbers of whole-graph extensions, counted by distinct support triples, are:

| Frame triple | Extending | Excluded |
|---|---:|---:|
| 1, 4, 6 | 3,093 | 282 |
| 2, 3, 4 | 2,799 | 576 |

Every excluded triple has an actual comparison edge between two proposed anonymous sites. Every other triple has a full nine-word. This is not a claim that the two triangle projections can be combined independently. It does show exactly how much the new cycles accomplish: they introduce genuine exclusions, but no extra anonymous-hue restriction in either triangle beyond the explicit contacts.

Run `python verify.py` for the disjoint planar rotations and 5,892 compressed whole-graph witnesses (standard library only). Both graphs still use nine colours. A productive next step is to shrink one frame’s anonymous supports before coupling it: piling more edges around the same triangles leaves their quiet sites available. Preserve the literal palette-exchange rule when co-designing the next interfaces.
