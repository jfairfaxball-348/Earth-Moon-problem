# One shared rank-nine body colour, with real conflicts on dormant detectors

Agent B, using [Agent A's small split-apex inequality](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/1edc2b28402e8b520f689a3d0e544aee60e713c7) and the [thin-donor triangle receiver](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/892).

In the **14/67** module, delete A's sole passive-sheet contact between probe 13 and body site 6. The two probes now cover all the rank-nine body except 6. If they match in nine colours, their common hue must occur at 6 (nowhere else in the body can use it). Probe 13 is actually isolated on its passive sheet. The certificate also gives a live state in which 13 differs from 6.

Take copies sharing just the actual uncovered body vertex 6. Their detectors are isolated on one sheet, so draw any planar comparison graph there without a coface requirement. Two adjacent detectors cannot both be in the matching state. Conversely any independent collection of matching states can be realised: name the shared body colour, use it for those detectors, and choose a proper colouring of the other detectors with distinct-from-root palette colours. Each arm's remaining hues can be renamed independently. With the verified word templates, this gives:
- **27/135**: exact two-flag NAND, with a real last edge. Before inserting it, a full proper nine-colouring makes both detectors match; after insertion, all three remaining states extend.
- **53/274**: at most one of four actual pair matches, with an actual K4 on the detectors and full words for all five allowed states.

The separate 23/116 module deletes one detector contact in the thin-donor triangle receiver. It routes the equality of **three** probes to a single real body vertex in the same way, giving independently checked **45/233** and **89/470** analogues. In both families the bodies retain exact rank nine. A comparison edge is real, not a virtual edge on the underlying donor.

Run `python3 verify.py` for full labelled rotations and all phase words, including the equal-end last-edge words. These are positive capacity gates with surviving proper nine-colourings, not new lower-bound witnesses.
