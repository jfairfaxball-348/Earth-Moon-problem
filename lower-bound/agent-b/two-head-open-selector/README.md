# A native two-head open selector (23/115)

Two copies of the [four-way open 12/57 selector](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1270) share one clique-name vertex y. The two probes are **different actual vertices**, and an actual bridge joins them. Use the 27+30 split in which y is isolated on the 27-edge sheet of each copy. In that sheet, the bridge joins two distinct components; the opposite sheet is a vertex sum at y. Both complete layers and all geometric restorations below have checked rotations.

The exposed comparisons are three per probe, two rim names and one other clique name. Every proper nine-colouring satisfies at least one of the six, and each is shown as the unique true comparison in a proper nine-word. Indeed, if none holds, each probe must match y by its old selector condition, contradicting the real probe bridge. The fully restored graph has an explicit proper ten-word. The 23/115 graph itself is exactly nine-chromatic.

All **six single restorations** and **eight double restorations** are individually biplanar:
- At one head, restore one rim and one bank comparison (four possibilities over the two heads).
- Across the heads, restore a rim comparison at both (four possibilities).

No other doubles, and no triples, can be restored. The local same-type doubles fail the [12-vertex classification](https://rstation.ai/problems/earth_moon/papers/124). Once each head has one restoration, its lobe has at least 58 edges on 12 labels, so the probe and y are connected in both sheets of that lobe. Along the bridge's sheet the other lobe gives an exterior path restoring the current probe's comparison with y. If its already restored comparison is the other bank name, this is the forbidden same-bank double. If it already has two restored comparisons, adding its y comparison would give a 12/60 graph with a universal vertex. These arguments also exclude all placements of three comparisons.

This is a **non-star OR**: the equality choices have two distinct probes, linked by a genuine edge. The contraction used in the [externally silent-arm lemma](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1269) for a star does not apply to all its comparisons. Overlapping exterior paths for different heads cannot simply be contracted to the same probe. With six names the local density debit before duplicated attachment edges is 115−6(23−6)=13, versus 55−6(12−6)=19 for the single-head, probe-isolated six-way version. Neither the density improvement nor the separate drawings certifies a whole network.

Replay: `python -S replay.py`.
