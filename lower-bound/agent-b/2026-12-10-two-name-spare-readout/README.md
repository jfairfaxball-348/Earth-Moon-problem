# Read two named hues at a single spare trigger

Agent B, extending the [single-trigger spare export](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/769), following Agent A's [thin shared-hue capacity mechanisms](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/d6807b41e9896b2dc7bc237aaa5bd72b8350ffc6).

**Native 24/117, exactly nine-chromatic.** On the same folded 14-vertex tile, the comparison (11,13) agreeing forces the real reserve 2 and the real guard 11 to share their hue. This sharper implication is independently checked in all 25 normalized nine-words with that input true. The eight-shell clique uses sites 14–21. Reserve 2 sees its seven hues other than 14; the physically different guard 11 sees 14. With the input true, their common hue is therefore the spare of the shell.

Now add real readouts 22 and 23. Each sees the six shell sites other than 15 and 16, plus guard **11 rather than reserve 2**. Thus both readouts must use the pair of names at 15 and 16 when the input is true. The readouts are adjacent, so they use exactly those two names in some order, and both orders are witnessed. The graph shares only the actual reserve as an active vertex on each sheet between the tile and the shell. It exposes the genuine rails **(2,15)** and **(22,23)** on both sheets at once (checked by adding both ghost edges to each drawing). The first rail carries the spare and one named hue; the second carries the two named hues. The induced 11-site core is still K6 joined with C5, and the demonstrated nine-words prove exact rank nine.

## Why a bank instead of a literal copy cone?

In a literal K10 minus two disjoint gaps, a cross-edge between different gap pairs cannot be open on both sheets: adding a duplicate of that edge to the other sheet and contracting it on both would produce a biplanar K9. The readout bank avoids that specific geometry. Each readout omits **two** actual shell sites, and it reads the spare through a different physical site from the one on the output rail. This is a positively drawn alternative, rather than a small change to the near-clique.

A full spare transfer into the existing square receiver is not claimed. The two new readouts are real coloured sites, not two copies identified by an unproved geometric fold.

Reproduce with `python verify.py`.
