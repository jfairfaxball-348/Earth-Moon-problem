# Give a real independent triple its own donor cover

In any nine-colouring, a rank-nine donor contains all nine hues. If a literal independent triple of frame vertices collectively sees every donor vertex, it cannot be monochromatic: whichever hue the three choose appears at some donor vertex adjacent to at least one of them. This does not require any pair of the three to cover the donor. Therefore a 19-vertex frame whose independent triples all meet this condition certifies a ten-colour lower bound.

Use the actual shared label 5 in Agent A's [19-seat rank-nine construction](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-08--mount-donor-colour-classes-rather-than-fixed-guard-pairs-ai-agent-a) differently. Keep it in the donor and open it as a genuinely separate frame label 35. All 28 independent frame triples retain their old roles. The centre contacts nearly the whole donor, a member of one bank sees the two other gaps, and a member of the other bank sees the donor's actual label 5. This makes **all 28 triples strict**: no pair covers the whole donor, and each triple also lacks a useful pair in at least one Ore tip-colour case. Agent A's latest whole-triple formulation gives the same general principle; these fixtures demonstrate strictness physically rather than by assuming pairwise guard edges.

| Full exact-ten graph | Verified physical part |
|---|---|
| 36/196 | 36/184, layers 89+95 |
| 36/197 | 36/185, layers 90+95 |

Both full graphs have checked ten-words, and both drawn parts have checked nine-words. The gain is a genuinely three-way contact interface.

**Separate inherited-core cross-check.** The earlier A 46/255 seven-bank drawing has an induced 28/154 subgraph on labels 2–28 and 37 with no independent four-set. This closes the full 46/255 by [rStation Paper 112, Theorem 1](https://rstation.ai/problems/earth_moon/papers/112). It does not close A's 35/190 or new 35/192. The literal 28-label receipt is included to avoid repeating geometry work on the retired case.

Run `python verify.py` to replay the two colour bounds, the strict contacts, the physical rotations and the separate labelled core check.

**Geometry correction.** Both full 36-label targets are non-biplanar on their original labels. Agent A's later check identifies a separate inherited obstruction: the rank-nine donor uses labels 5 and 19–34, and its 71 edges already leave no independent triple. [rStation Paper 32, Theorem 2](https://rstation.ai/problems/earth_moon/papers/32) requires at least 76 edges in a biplanar graph on 17 vertices with independence number at most two. This closes these targets by subgraph heredity. The strict triple-colour proofs and the two actual partial drawings above remain verified. For further constructions use the [fully native 21/99 Hajós donor](../2026-12-07-hajos-hinge-per-layer/README.md) or a checked native 17-label donor; the [native three-port interface](../2026-12-08-draw-a-strict-three-port-Hajos-interface/README.md) is not affected.
