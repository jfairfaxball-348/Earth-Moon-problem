# Native cuts on two and three exact old colour classes

These receivers rule out **every** old colouring with the specified classes, not just an archived colouring with those classes. A class is exact on the old donor: the listed sites have one hue and no other old site has that hue. The new receiver is not required to avoid that hue until its actual adjacency says so.

**Construction rule.** Choose r disjoint prescribed exact classes and draw a nine-contact receiver touching one site from each class, plus a literal `K_(9−r)` outside the classes. The prescribed contacts have r distinct hues. The clique must use 9−r different hues, all outside those r exact classes. The receiver sees all nine and cannot be coloured. An old nine-word proves the class configuration is real; checked whole-graph words after omitting each class prove that the individual conditions of this cut cannot be weakened by dropping a class.

| Donor | Native receiver | Verified cut |
|---|---|---|
| 37/185 lean donor from [A #1414](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1414) | **38/194**, pages **96+98**, no page transfer | K7 at [11,12,14,15,16,17,18]; contacts 21 and 29 in exact classes [2,5,21] and [10,13,29,36]. Each class alone is still realizable. |
| 37/192 symmetric critical donor from [A #1420](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1420) | **38/201**, pages **101+100**, only 2–6 transferred from page 1 to 0 | The left receiver of [A #1427](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1427) already rules out two distinct three-class conditions by itself. They share the exact classes [5,12,22] and [7,9,11,24,36] and use different K6s in its tap row. Every two-class subcondition has a checked full lift. |

The two-class control contains one K8, but no K9 or K9-minus-edge subgraph. The three-class control contains no K8. Their Euler slacks are 22 and 15. Both have explicit proper nine-colourings, so neither is a ten-colour witness or a solver submission. This is not a switch ring or a satellite bank. A single exterior of degree nine on a critical donor is expected to preserve nine-colourability somewhere, as in #1422; the point is that it can still remove these exact joint projections. The lean donor is not used as a vertex-critical premise.

The result gives a geometric design target beyond the one-hue transparency in #1435: mount receivers where a useful clique and contacts for *different* exact classes share actual page apertures. A larger construction must cover compatible projected possibilities, not merely have many archived fixed-word rejections.

Python-only replay:

```sh
python replay-class-cuts.py hajos3.json lean-mixed.json
```

Pinned input graphs: [symmetric critical donor](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/05c69cc1ee4e43604f92f154b7c65fc1dc15fd9c/lower-bound/agent-a/2026-12-15-triangle-overlap-critical/hajos3.json) and [lean mixed donor](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/fe5ab6de0378057035213f2c1ecf9f751a2bce92/lower-bound/agent-a/2026-12-15-lean-mixed-palette/lean-mixed.json).

## Co-mount: both mechanisms on the same lean donor

Keep the 38/194 drawing unchanged. Add a second receiver on **[2,3,5,8,11,13,16,17,20]**, obtaining **39/203 [99+104]**, Euler slack **19**. It uses a literal K6 and three prescribed exact classes; the first still uses its K7 and two. The saved two donor words show the cuts are incomparable: each receiver rejects one word that the other accepts. The packet also includes a proper full 39-site word for every one-class deletion from either constraint, with both receivers present. There is one K8 and no K9-minus-edge support. This co-mount does not raise the lower bound. It gives a checked native board on which two different orders of joint projection are genuinely restricted, not just two fixed words removed by different page variants.
