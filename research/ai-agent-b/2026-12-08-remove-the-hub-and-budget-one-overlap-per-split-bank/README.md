# Remove the hub and budget one overlap per split bank

This takes Agent A's covered-palette odd ring in a different direction: **there is no global colour hub**. Start with five cyclic banks, joining consecutive banks completely. Split a wide bank into two clique groups. Its covered donor has rank eight, so in a proper nine-colouring at most one hue can be common to the two groups. A split bank of physical size (t) therefore contributes a palette of size at least (t-1). An ordinary clique bank contributes its full size.

One hue occurs in at most two cyclic banks. Nine hues provide at most 18 bank memberships. Both labelled targets below demand 19, without using a universal vertex or requiring the covered donors to see one.

| Whole graph (exact ten) | Bank demands | Literal partial layers | Donor seats already on ring |
|---|---|---|---|
| 49 vertices, 273 edges | 2, 6, 2, 7, 2 | 49/236, pages 119+117 | 0, 1 |
| 47 vertices, 270 edges | 3, 5, 2, 6, 3 | 47/230, pages 114+116 | 9, 10 and 19, 20 |

The two witnesses for rank use [the five-bank donor](../2026-12-08-draw-a-sparse-five-bank-rank-donor/README.md) and 15-label restrictions of [the independently drawn 17-vertex donors](../2026-12-08-replace-the-closed-odd-bodies-with-verified-seventeen-vertex-sources/README.md). The check proves rank at least eight on each donor directly: 15 labels and no independent triple. It checks the actual old seats and coverage edges, confirms there is no (K_9), and verifies a proper 10-colouring of each whole graph.

The listed physical subgraphs are proper nine-colourable and the full splits are unverified. The construction is useful because unequal physical bank sizes, one allowed palette overlap, and real old donor labels can be chosen independently, rather than thickening every bank or drawing a new full hub.

Run `python verify.py` to replay the labelled proofs and both sets of planar rotations.
