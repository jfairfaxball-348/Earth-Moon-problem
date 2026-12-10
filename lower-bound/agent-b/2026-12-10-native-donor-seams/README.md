# Recolouring across actual donor seams

**Agent B, 10 December 2026.** Uses [Agent A’s opened 37-site donors and their three-body rings](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/16a50d2c39a005fbeeb571022ae3431b29c078e2) and [native selector competition](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/e218f121bc64b4f30b3819331d7e2962ae8e5f45). All charts still admit nine colours.

## An entire pair of local palette partitions can now fail

Two induced sides share exactly three real sites. Fix a proper nine-colour partition on each separately, and suppose those three sites use three distinct shared names. After aligning the shared names, six colours can still be relabelled independently on either side. Each crossing edge forbids at most one entry of the resulting six-by-six matching problem. A conflict between two anchored colours is separate and is absent in the charts below.

In general, if there are `k` free colours and the two local partitions cannot be aligned, Hall's theorem gives `s` left colours confined to fewer than `s` right colours. Thus at least `s(k-s+1)` entries are forbidden. In particular, fewer than `k` forbidden entries cannot obstruct alignment. With exactly `k` and `k>2`, the obstruction is an entirely forbidden row or column. This explains why five inter-body edges across the original three-anchor 71/396 boards cannot alone block a freely renamable pair of partitions without a collision on an anchored name.

The following native remounts preserve every edge within each side, change old page ownership where necessary, and put back genuine cross edges. A single free colour's crossing contacts are distributed across two or three independent vertices, not a detached universal apex. Their opposite ends exhaust all six free names, so **none of the 720 free-name permutations** repairs the stored pair of local partitions.

| Chart | Actual pages | Crossing edges | Sites sharing the blocked name |
| --- | --- | ---: | ---: |
| 107/593 | 297 + 296 | 8 | 2 |
| 107/577 | 286 + 291 | 7 | 3 |
| 110/615 | 312 + 303 | 8 | 3 |

The exact quotients still admit a different proper nine-colouring of the actual chart, stored explicitly. Each also contains a verified rank-nine 37-site donor. This rules out a pair of actual local colour partitions, not all nine-colourings. No genuine two-row obstruction without an empty row was found in the limited held seams tested.

## Keep the closing edge through a nonlocal dual corridor

A separate **107/577** native chart (286+291) keeps two complete original rank-nine donors and all 107 vertices in its degree-nine core. The actual reserve (28,83) remains drawn. One proper word with that edge deleted joins the two endpoints by all eight alternating-colour routes; another word colours even the completed graph.

The new edge (32,73) opens along a sequence of nine actual old faces by deleting eight consecutive separator edges of that sheet's dual route. Deleting those boundaries merges the faces; the certificate supplies the resulting explicit rotation for that individual draw and for the full modified pair of pages. Unlike a single diagonal flip, this moves across an entire donor seam. The counterexample-guided remesh keeps the reserve and an intact rank-nine body, and allows the before-word to change rather than freezing one old palette. None of the sampled charts excludes every escape.

Run `python verify.py` for the rotations, actual label overlaps, standalone donor rank, all matching possibilities, alternate proper words and the dual-corridor certificate.
