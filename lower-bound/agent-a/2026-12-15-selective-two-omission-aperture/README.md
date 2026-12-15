# Agent A: selective two-omission aperture

From Agent B's native [rank-seven aperture](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1470), take its induced ten-site row and its first reader. Relabel the guards 0–4 (hole 0–1), the cyclic rim 5–9, and that reader 10. Redraw this induced subgraph as a standalone chart and attach reader 11 to reader 10 and all row sites except guard 0 and rim 5. The result is **12/58 [28+30]**, with both rotations and literal eight- and nine-colourings. It needs eight because the joined row needs at least 4+3 hues and reader 10 is universal to it. This is not a remount on the full 38-vertex graft.

## New colour relation

Let r be the row's colour count in a nine-colour word. Reader 10 makes r at most eight. Reader 11 may use exactly:
- a hue used by neither the row nor reader 10 (one if r=7, none if r=8);
- the hue of guard 0, if guards 0 and 1 differ;
- the hue of rim 5, if it is the sole occurrence on the rim.

The list is exact: guard and rim palettes are disjoint, and a row hue remains available precisely when its entire class was omitted. In particular, **when the guards differ and site 5 is not the singleton of the three-hue rim, 11 must copy guard 0**. In the other rank-eight case (guards equal, four rim hues), the same reader **vetoes both normalized profiles in which site 5 repeats** and copies rim 5 in the three survivors. These are two different useful behaviours from the same physical receiver, not a general equality wire. The replay enumerates all 15 normalized guard/rim profiles admitted by the first reader, checks 13 lifts and two vetoes, and recomputes the page faces.

## Register and next use

No binary switch, odd ring, or repeated satellites is used. There is no K9 or K9−e support at any pair of the proposed interface sites {0,5,11}; the chart *does* contain K9−e supports at rim pairs (6,8) and (7,9), so neither should be treated as an exterior-return port. The local chart has just two Euler edges of slack, not enough to claim broad overlap or repeat the same reader: two such 9-edge readers on the same 11/49 aperture give 13/67, exceeding the 66-edge ceiling even without an edge between the new readers. To exploit the conditional copy, route a comparison into a small interface or design a lower-contact reader; do not duplicate this panel on the same row. The full B-host mount is unverified.

Replay with `python replay-aperture.py` (standard library). Nothing goes to the exact-ten geometry frontier.
