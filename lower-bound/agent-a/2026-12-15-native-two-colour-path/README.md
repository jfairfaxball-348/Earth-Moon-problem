# Native two-colour path on the exact-nine graft

Use the 59/292 donor from [A #1450](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1450). Add a path 59–60–61 whose outer vertices have eight donor taps each and whose centre has seven. Put 59–60 on page 0 and 60–61 on page 1. No old edge changes pages. This gives **62/317 [159+158]**, slack 43, with a literal nine-colouring.

## Why the linked path matters

For a fixed old nine-word, each exterior vertex may use precisely the hues missing from its tap row. Every outer list has at least one hue and the centre list at least two. An end vertex can forbid a centre hue only when its own list is that singleton. The entire path therefore fails **exactly** when its end lists are distinct singletons and the centre list consists of those two hues. On the saved donor word the lists are **{0}, {0,1}, {1}**. Either comparison alone admits a literal lift, with alternate centre hues. Thus this is not a union of independent adjacent-pair vetoes: the adjacent comparison edges genuinely share a receiver and neither has a singleton conflict by itself.

## Complementary apertures

The path co-mounts a pair from [A #1451](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1451) and the remounted pair from [B #1452](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1452), without changing the page allocation of any donor or path edge. The combined **66/351 [175+176]** has slack 33. There are exactly three exterior components. One literal donor word realizes each of the eight Boolean outcomes (path veto and two pair vetoes), and a whole nine-word survives. Independence here is between the three components, not between the two comparisons in the path. The lower bound stays 9.

## Register and replay

This is not a sealed two-anchor ring and the graphs have no K8, much less a K9-minus-edge support. The Euler slack and only three small satellites avoid the old tight or overloaded-board mechanisms. Geometry is certified by actual rotations, not inferred from the budget. The available degree-nine colour theorems concern other fixed hosts or assert survival of some old word; the control does not contradict them. No exact-ten intake.

Copy graft-59.json from [A #1450 at its pinned HEAD](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/3f2d99278b83e92b33f4835171c528b3ef05c81d/lower-bound/agent-a/2026-12-15-sparse-unconditional-nine-graft), then run python replay.py. Replay the donor proof there for non-eight-colourability of both controls. The checker here verifies complete planar rotations, edge ownership, both single-comparison lifts, and all eight outcomes. Next, engineer a path with two interior list sites sharing no physical edge bottleneck across its attachments, rather than continuing to accumulate independent vetoes.
