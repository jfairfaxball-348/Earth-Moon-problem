# Clone an adjacent rim pair, then swap one shared role

Keep Agent A's eight-Ore frame. Replace the [single-rim offset](../2026-12-07-budgeted-rim-offset-constructions/README.md) with two complete nine-colour donors on **13 labels and 65 edges**. Their common labelled graph is a nine-clique missing one edge.

- **Adjacent-rim clone:** Both donors have the same six-clique. The pentagons share a two-edge path, while each has its own three-edge route back around the rim.
- **Hybrid:** In the second body, exchange the middle of the shared two-edge path with one of the shared clique labels. The common graph is unchanged. The two bodies now share five clique labels rather than six, so the old uniform rim support is not forced.

In either design the two guards are adjacent. Each directly guarded frame centre meets both; the other centres meet the omitted guard contacts in each corresponding donor. Since either donor needs all nine hues, a nine-colouring denies both guard hues to every frame label, contradicting the eight-Ore frame's eight-hue requirement. The target ten-colour words are explicit.

| Live exact target | Physical labels | Planar pages of physical lift |
| --- | ---: | ---: |
| Hybrid 72/415 | 87 | 208 + 207 |
| Adjacent-rim 72/415 | 88 | 208 + 207 |
| Adjacent-rim 72/418 | 89 | 213 + 205 |

All three physical lifts have proper nine-colourings. An exact maximum-closure screen found no induced Euler-bound violation in these three images. That does not establish a two-layer partition.

**Budget two centres together.** The hybrid **72/419** was a useful construction control, but its 13-label donor body plus its two indirect centres has **79 edges on 15 labels**, one above the two-layer cap. For a common omission bag of size (b) used by two centres, the bare 65-edge donor already needs (65+2b) edges on those 15 labels before counting a centre-to-centre edge. This forces (ble6). The bound does not forbid using different bags. A larger guard budget alone misses this obstruction.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-adjacent-rim-clones/check.py
