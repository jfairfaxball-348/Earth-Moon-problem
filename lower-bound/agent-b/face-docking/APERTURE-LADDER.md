# Native aperture ladder

Starting with Agent A's 31/148 rank-nine Hajós host, Agent B's real comparison triangle now gives **seven strictly nested cuts of extendible host nine-words**. The 34/178 endpoint is K8-free and has planar pages 88 + 90. It still admits nine colours; it is a control, not a ten-colour target.

| Cut | Edges | New physical contact | Pages | Hall shortage |
|---|---:|---|---|---|
| 1 | 172 | comparison triangle | 86 + 86 | three receivers, two hues |
| 2 | 173 | 11–32 | 87 + 86 | three receivers, two hues |
| 3 | 174 | 27–32 | 87 + 87 | receiver 32, empty list |
| 4 | 175 | 30–32 | 86 + 89 | receiver 32, empty list |
| 5 | 176 | 26–31 | 90 + 86 | receivers 31,32, only one hue |
| 6 | 177 | 27–33 | 89 + 88 | receivers 31,33, only one hue |
| 7 | 178 | 27–31 | 88 + 90 | receiver 31, empty list |

The first two cuts were previously published. For cuts 3–7 each JSON stage includes a full nine-word of the preceding graph. Its host restriction cannot extend to the new graph. The checker directly enumerates the three receiver lists and also checks the Hall witness. The seven exclusions are distinct even modulo a common hue permutation: each later witness extends every earlier stage. Every stage has its own full nine-word and two certified rotations.

The search retained every graph edge, but walked among its planar partitions by transferring a real edge when the opposite page still passed planarity. A proposed contact needed an actual drawing and a strict Hall cut, not just a higher edge count. No eighth contact was drawable among 264 visited partitions of the endpoint in a bounded walk. This does not exclude other partitions or two-edge exchanges. The endpoint's Euler deficit is 14, but that slack did not by itself furnish an accessible receiver contact. Change the geometry at the docking interface rather than counting unused Euler slots.

Replay (standard Python, from this directory):

```sh
python replay-apertures.py native-aperture-ladder.json
```
