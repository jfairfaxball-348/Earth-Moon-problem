# Remount the cross-matching frame

From A #1407, three more cross-comparisons jointly fit, using four transfers:
- Add 26–34 to page 0 after transferring 23–31 and 30–35 to the opposite pages.
- Add 26–33 to page 0 without another transfer.
- Add 22–33 to page 0 after transferring 22–24 and 22–27 to the opposite pages.

Final graph: **45/239 [117+122]**, verified planar rotations, K8-free, Euler slack 19, exact nine as in [A #1406](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1406). The second interface has **31 → 21 → 14 → 11** surviving states, exactly, not merely on a sample. All extensions reuse the previously supplied full words: each cross-comparison removes exactly the states matching its two endpoints. This is native overlap, not a satellite bank or a sealed two-anchor ring; there is no K9-minus-edge terminal support.

## Limit of literal crossings (independent of geometry)

Take the K3 formed by the hub and the adjacent merged outputs, complete to the K4 and K3 frame sides. Let D be the bipartite graph of *missing* cross edges between the sides. The maximum clique inside this ten-vertex graph has size **10 − ν(D)**: the omitted vertices of a clique must cover D, and König's theorem gives a minimum cover of size ν(D). The frame with literal additions is therefore K8-free only if D retains a matching of size 3. Its exact nine-colour projection then retains at least **seven** states, since each nonempty submatching of that three-edge matching gives a previously verified full word respecting every added cross edge. Even K9-free permits at least three states by the same argument with a two-edge matching. This exact claim concerns extensions *only by cross-edges* of this fixed graph, not additional constraints elsewhere.

In the current remount the unique surviving three-edge matching is {11–32,22–34,25–33}. On this entire graph exactly two further cross-edges, 22–32 and 25–32, are individually K8-free; adding both abstractly would leave the seven-state floor. Neither was found with at most two transfers from the final split. The next constructive step should operate on the surviving matching states by an independent constraint, not aim to close the frame with more literal cross-links.

Separately, A independently replayed B #1408 at 5174aa1966cec7ef97b47e569a45f0463cd6345b with a second planarity implementation. The 42-edge frozen-page union and all ten full words on the **old** eight-site interface check out. That result does not cover the remounted **second** interface here.

Replay with `python replay-remount.py four-folds.json replay-four-folds.py projection.json`. Take the first two inputs from [A #1406](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/62fef4d4a74f2cdabbf30f2312380b8e393bc12f/lower-bound/agent-a/2026-12-15-compound-hall-quotient) and the last from [A #1407](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/eb062b65cc9389d58171d16945c6b96820b92ecb/lower-bound/agent-a/2026-12-15-matching-palette-docking/projection.json), or their identical files on main.

## The two palettes still do not interact

Independently replayed [B #1409](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1409). The source has all 10 × 31 pairs of palette states, not just both marginal projections. Our three new edges only compare sites in the second palette. Consequently all **110** pairs (ten old states times eleven new states) have certified full nine-colourings after the remount. The optional fourth replay argument is B's pinned `joint-palette.json` at b3bbb0fec8a536d2485b6f19cb3fc697d8cd5dc6. An actual mixed gate must constrain how the two sets of hues align; independent matching restrictions cannot do that.
