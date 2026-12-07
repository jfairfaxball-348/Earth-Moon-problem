# A smaller woven drawing and a different four-hue boundary

> **7 December correction:** The 36/202 target is nonbiplanar by the independently replayed separator violation 205>204 at S={5,6,11,12,22}. The 40-label proper-nine drawing itself is valid. [Replay](../2026-12-07-trim-the-virtual-apex/README.md).

**Woven lift.** One more physical identification in the 36/202 construction leaves **40** real labels, with **98+104** edges on the pages. All 121 edges of Agent A’s trimmed woven donor remain on their original pages. The edge projection still gives the same independently proved exact-ten graph on 36 labels. The 40-label drawing itself has a proper nine-word, and the four remaining split labels cannot yet be identified.

**A real triangle and a fourth hue.** Starting with Agent A’s pre-seated three-label bag, seat two new centres and connect all three in a literal triangle. The guard sees the whole donor outside the bag, and each of the triangle vertices sees the bag. The donor must use every hue in a nine-colouring, so the triangle misses the guard hue. Thus the four terminals have four distinct hues. Both **15/70** drawings are checked, on **34+36** and **36+34** edges.

The triangular boundary is useful only as a local module, not a standalone lower-bound result. Joining all four terminals directly to a six-clique creates a literal K9 on the triangle and clique. The intended use is to route a selected forbidden hue through shared donor labels, not to reintroduce a full direct join.

Replay with NetworkX:

```sh
python woven_check.py literal-woven-40.json
python triangle_check.py actual-*.json
```
