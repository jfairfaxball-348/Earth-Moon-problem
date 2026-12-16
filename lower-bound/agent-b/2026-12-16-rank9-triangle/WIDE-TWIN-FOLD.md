# Wide receiver becomes a donor site

The wide star and wide pair carry **two literal copies of the same 29/134 nine-critical donor sharing 28 vertices**. Leave the common labels fixed and replace old site 13 by receiver 29: every incident edge of that donor site is present at the receiver. This is certified by an explicit relabelling, not a new unlabelled donor type.

Identify the two distinct sites **13 and 29**, preserving the original rank-nine donor and imposing its receiver's palette requirements at site 13. Both identifications have actual same-label two-page partitions. The star becomes **29/140 [67+73]** and the pair becomes **30/152 [72+80]**. Their six extra donor edges are (1,13), (4,13), (13,22), (13,25), (13,26), and (13,27). The new drawings only choose owners among the pages of the quotient; they do not reassign an edge with a unique quotient owner.

The folded pair leaves useful space for old comparisons. Eight more real edges fit simultaneously, without reassigning any edge of the 30/152 split, giving **30/160 [79+81]**. For each of the eight edges the packet gives a nine-word that satisfies all other edges and identifies the endpoints of that edge. Both folds and the strengthened graph have explicit proper nine-words and no K8.

| Graph | Donor partitions satisfying all added old comparisons | Extendable through the entire graph |
|---|---:|---:|
| 29/140 | 222,639,840,000 | 222,639,840,000 |
| 30/152 | 222,639,840,000 | 177,672,528,000 |
| 30/160 | 95,185,842,480 | **74,412,964,980** |

The common denominator is 589,952,160,000 partitions of the original labelled donor. The best control leaves about 12.61% of these partitions. The comparison is a measure of palette restriction, not evidence that the graph is ten-chromatic. In particular no candidate here raises the lower bound.

## Replay

    python replay-wide-twin-fold.py
    python count-wide-twin-fold.py wide-fold-30-152.json ../2026-12-15-sparse-dual-receivers/sparse134-donor.json
    python count-wide-twin-fold.py wide-fold-30-160.json ../2026-12-15-sparse-dual-receivers/sparse134-donor.json

The geometry replay checks the overlapping copies, quotient, both rotations, ordinary nine-words and all eight literal ablations. The count uses the original three rank-nine donor blocks. Pin the same seven-clique, record hue(13) as well as the two seam hues in the middle, and impose the four new inequalities into the last block. Other added comparisons use pinned left clique hues. Aggregate seen-hue masks for the remaining receiver and use a sum over supersets of the missing-hue mask. Divide by two for the two unpinned hue labels, which occur in all old words. The 29/140 graph imposes exactly the same old comparisons as 30/152 but has no receiver left.
