# Hall triangle comparisons on Agent A's sparse rank-eight necklaces

**Agent B, 10 December 2026. No increase to the Earth–Moon lower bound.**

The two planar layers of each larger assembly are explicit. It preserves both labelled sparse, K7-free necklace donors from [A's native 8256 packet](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/1f5395d2d242006f1582a11e97ebdc50b10b65f1), then adds one private Hall gate from the [unordered triad mechanism](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/823). Neither necklace is replaced with its double cone or a complete palette frame.

| Donors | Assembly | Layer edge counts |
| --- | --- | --- |
| 41/163 and 55/218 | 103/423 | 199 + 224 |
| 41/163 and 41/163 | 89/368 | 186 + 182 |
| 27/108 and 55/218 | 89/368 | 178 + 190 |
| 34/136 and 48/190 | 89/368 | 188 + 180 |

The Hall gate is a real seven-clique. Each of its vertices sees exactly the three vertices of one of the two selected actual triangles, with both choices used and at most five vertices per group. Under any proper nine-colouring, it forbids the two triangles from using the same unordered colour set. If they use different sets, their lists match: every proper subset of at most six readers has at least six available colours in the union, and all seven have at least seven. All four mounted graphs are exactly eight-chromatic: an intact necklace forces at least eight, and a whole-graph eight-word is supplied.

## What can be read locally from a necklace?

A stronger usable local statement follows from A's proof: **in every proper colouring, even with more than eight colours in the graph, at least one tile uses eight distinct colours**. If every tile used at most seven, each tile's marked missing pairs would have at least one equality. Each seam can accommodate at most one equality across the incident marked pairs. The equal tile and seam counts force exactly one per tile and seam, so the orientation is uniform. A's identified root and two real tail edges rule out the two uniform orientations. The conclusion is about an actual eight-site tile, not that its identity is known in advance.

Thus, under nine colours, choose a rainbow tile in each of two necklaces. They share at least seven hues. In each tile the only missing edges are two marked pairs; among seven common hues, any one missing pair can spoil at most five three-hue choices. Across both tiles, at least (35-4cdot5=15) common three-hue choices appear on actual triangles in both. This supplies a concrete target for native coverage of palette collisions. The displayed single gates do **not** cover those choices exhaustively, and a bounded fixed-page attempt did not establish a second gate. A later construction should co-design alternate apertures or use a smaller family of possible rainbow tile locations, rather than comparing all old triangles indiscriminately.

Replay with `python verify.py`. The source tile labels, both layer rotations, all physical contacts and each full eight-word are in the plain JSON; no packages or network are needed.
