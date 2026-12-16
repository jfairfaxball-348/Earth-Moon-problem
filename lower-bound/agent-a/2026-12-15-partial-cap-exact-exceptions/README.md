# Native partial caps with one exceptional two-port word

On the mixed Hajós panel of [B #1465](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1465), let guards 0–5 induce K6 less edge 0–1, let rim 6–10 form a path, and completely join the parts. Mount a cap on all six guards and four of the five rim sites. Two redrawings give **12/58 [30+28]** omitting endpoint 6 and **12/58 [28+30]** omitting next-to-end 7. Both are exactly eight-chromatic: in seven hues the guards take five and the path alternates two, with all seven visible to the cap; an explicit eight-word replays.

## Exact nine-colour interface

In the both-ports-unequal case, the guards use six hues and the path exactly three. A colour is available to the cap only if the omitted rim site is the only occurrence of its hue. Of all five normalized three-hue profiles with unequal path ends, **exactly one** survives for each omitted position. The two native drawings realize complementary exceptions: **01212** for omission 6 and **01202** for omission 7. Replay also verifies every remaining profile with the guard pair same or different. This is a drawable approximation to the universal cap in [B #1468](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1468), not a claim that the full-cap barrier is bypassed in a compound chart.

## A two-reader alternative, not certified drawable

Give both readers all six guards; give the first both path endpoints, and the second those endpoints plus the middle site. Join the readers. If both ports differ, the first reader has a singleton list and the second a subset of that singleton, so the comparison forbids extension. Otherwise the shorter row has at least two choices and the longer at least one. The exact restriction is at most one unequal port. This local abstract graph has 13 sites and 66 edges, exactly at the Euler cap, and no split is claimed. Using adjacent common rim taps instead of the nonadjacent endpoints would give a K9 with the two readers and five guards.

Each native single cap leaves two edges of local Euler slack. It retains a K9-minus-edge support at the missing guard pair: any compound design still needs the forced-pair and exterior-return checks. No satellite bank or sealed switch ring is used. Run python replay.py for the explicit rotations, eight-word and all finite list checks. No ten-colour witness.
