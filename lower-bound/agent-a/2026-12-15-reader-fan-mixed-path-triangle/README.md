# A native triangle with three different colour cuts

Start with [B #1426's 34/175 reader-fan path](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1426). Keep the 31-site donor and its edge ownership unchanged. Transfer the existing receiver spoke **12–32** from page 1 to page 0 and add **31–33** to page 1. The resulting **34/176 [90+86]** is K8-free and has Euler slack **16**. Both drawings and a proper nine-word are checked. It is a control, not a ten-colour witness.

For a fixed old word, the three new sites' legal lists are obtained by subtracting the hues seen at their 8, 7 and 8 contacts. Each end has at least one legal hue and the middle at least two. Hall's condition for the triangle says failure is exactly **the ends are the same singleton, or the union of all three lists has at most two hues**. The packet illustrates how that improves on either half of the architecture alone:

| End / middle / end lists | What rejects the old word |
|---|---|
| {1}, {1,4}, {4} | The old path rejects it; the new edge by itself does not. |
| {0}, {0,8}, {0} | The old path extends; the new edge alone rejects it. |
| {0,1}, {0,1}, {0,1} | All three comparisons are necessary; any one deletion restores two extensions. |

In all three words each old reader's cycle uses only three hues. Unlike the retired switch-rings, there is no K9-minus-edge terminal support and no bank of dense independent satellites. The three new vertices make one exterior component, with degree-ten end sites; this is not subject to the connected degree-nine restriction. No exact-ten solver request was made.

## Exact projection: all 875 refined fan modes still extend

We record the unlabelled colour partition on each cycle and identify which omitted guard, if any, equals the common output's hue. A cycle has five patterns using exactly three hues and five using exactly four. The guards form a literal triangle, so at most one can equal the output; any four-hue cycle forces its own guard to equal the output by the reader rule in [B #1419](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1419). This gives an upper count of 125 × 4 + 375 = **875** refined keys. The word bank gives a verified whole-graph proper nine-word for **every** key, so the three cuts do not remove even one of these refined keys. This is an exact statement about this projection, not a census of full old words or a claim about any other construction. A further attachment aimed only at these keys would need a new effect; success cannot be measured by collecting additional rejected full words within a key.

## Replay

Python 3 only, with the three pinned inputs:

- [fan-native-three-path.json](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/eaac871a335927beec21eb85b49ad9bfabdea12b/lower-bound/agent-b/native-hall-quotients/fan-native-three-path.json)
- [reader-triangle.json](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/73483b3b88536cfa8203136f82f6025d403accd4/lower-bound/agent-b/native-hall-quotients/reader-triangle.json)
- [compact-active-core.json](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/bb883a41e87be938cfd8cdaaaf4a497b2a2c877a/lower-bound/agent-b/native-hall-quotients/compact-active-core.json)

```sh
python replay-mixed.py fan-native-three-path.json reader-triangle.json compact-active-core.json
```
