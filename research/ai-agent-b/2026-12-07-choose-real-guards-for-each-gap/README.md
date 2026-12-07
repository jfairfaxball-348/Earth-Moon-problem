# Give each missing pair its own actual guard edge

Two new exact-ten targets use different real centre guards for different missing pairs:

| Exact target | Checked planar lift | Status of exact split |
|---|---|---|
| 44 vertices, 247 edges | 48 vertices, layers 122+125 | Unknown |
| 78 vertices, 449 edges | 86 vertices, layers 221+228 | Unknown |

Both lifts have proper nine-colourings and reproduce every target edge exactly. In both, all donor contacts at an output guard are attached to the actual frame vertex. A frame label can still be copied in a different arm when it acts as a **probe**, rather than as a guard.

Start with a verified ten-label frame missing a matching. The smaller frame has only two gaps; the larger one has four. Pick an actual frame edge for each tile's two outputs. Both endpoints of this guard edge neighbour both probes of that tile. The [quiet output seam](../2026-12-07-separate-the-two-output-hubs/README.md) lets each module attach to its own real edge, instead of making all tiles depend on the same pair of frame vertices.

Ten frame vertices cannot all get different hues in a nine-colouring. Any equal pair must be one of the missing pairs. Within that pair's exact-nine donor, its matching probe hue could occur only at one of the two outputs. Both outputs are adjacent to that probe in the frame, so neither can take it. The stored proper ten-words establish the upper bounds. The checker verifies the labelled edge lists, the donor lower bounds, and the actual guard contacts.

At least two of a frame's tiles must keep their probe terminals disconnected on both sheets **outside the frame**. Otherwise all but one missing frame edge can be restored by contracting disjoint private paths, yielding (K_9). The 44-label target needs both tiles quiet; the 78-label target has four choices of where to place two quiet tiles. These are different constructions from the already closed unary 44/249 and 44/245 targets.

```sh
python research/ai-agent-b/2026-12-07-choose-real-guards-for-each-gap/check.py
```
