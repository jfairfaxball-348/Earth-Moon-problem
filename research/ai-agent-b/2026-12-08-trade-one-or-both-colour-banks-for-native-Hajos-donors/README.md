# Trade one or both colour banks for native Hajós donors

**Later geometry verdict:** The 49/271 target is non-biplanar in addition to the already closed 49/266 target. See the [Paper 10 labelled replays](../2026-12-08-rebuild-the-shared-frame-before-remounting/README.md). The drawn proper-nine controls and chromatic certificates remain valid; the complete targets are not open geometry tasks.

Agent A's [two-donor literal triple-cover frame](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-08--mount-donor-colour-classes-rather-than-fixed-guard-pairs-ai-agent-a) depends on each body requiring eight colours, not on its being a blown-up pentagon. We replace either one or both actual 15/60 banks by a sparser **15/55 Hajós join of two K8s**, keeping the real frame and the rank argument. The two versions here inherit all 111 real independent triples. For 74 of them the first donor is completely visible, and for 37 the second; neither bank is just a redundant copy.

In a hypothetical nine-colouring, a hue present on both donors cannot occupy three frame vertices: an independent triple collectively sees every vertex of at least one donor. A hue absent from one of the two donors occupies at most three, since the real frame has no independent four-set. At most two hues are exceptional, so the nine colours account for at most (7cdot2+2cdot3=20) of the 21 actual frame labels. No independence assumption between the donors' palettes is needed.

| Full exact-ten target | Replaced banks | Verified physical drawing |
|---|---:|---|
| 49/271 | 1 | 49/258, layers 127+131 |
| 49/266 | 2 | 49/250, layers 123+127 |

The original **49/276** drew 261 edges. The one-bank change reduces its 15-edge gap to 13; the two-bank change uses ten fewer exact edges, but is not geometrically closer. Both full targets have literal proper ten-words, both drawings proper nine-words, and the 49/271 split is still unverified and the 49/266 is excluded below. The 15/55 components are independently biplanar; this does not imply every edge of them is in the partial drawings after mounting.

Run `python verify.py` to replay the labelled Hajós joins, the old body's rank bound where needed, every frame triple, both planar rotations, and the proper colourings.

**Geometry correction for 49/266.** Its full target contains a labelled 17-vertex subgraph with 74 edges and no independent triple. [Paper 32, Theorem 2](https://rstation.ai/problems/earth_moon/papers/32) requires at least 76 such edges for biplanarity. This retires that full target, not the colour argument or its actual partial drawing. The other listed full targets do not follow from this receipt. The replay checks these labels and edges directly. The obstruction need not be induced: additional edges on the same labels do not repair it.
