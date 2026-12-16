# Two eight-contact receivers with one shared hue

The two published drawings of the 29/156 combined board from [#1517](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1517) have only triangular and quadrilateral faces. In those fixed drawings a new bridge cannot connect two ports of degree eight into the board. On the bridge page both vertices must be in one face of length \(f\), so their contacts number at most \(f+2\), by triangulating the disk and reserving one edge for the bridge. On the other page their contacts number at most eight if they occupy distinct faces, or at most seven if they share a face (the same disk bound without a bridge). Thus the two ports have at most fourteen contacts in total in either original drawing. This is an application of the existing [fixed-face budget](../face-docking/), not an abstract non-biplanarity claim.

Open (13,27) temporarily, reassign old edges, and place the bridge and its two receivers. Then reassign four edges, **(12,25), (12,29), (22,25), (25,30)**, to restore (13,27). The result is **31/173 [87+86]** with the entire original 29/156 board and both receivers. The real comparison (2,22) then fits on page 1 without moving another edge, giving **31/174 [87+87]**. Both pages of the final chart are fully triangulated. The last added comparison has its own literal ablation word. All charts are K8-free and exactly nine-chromatic, containing the original labelled 29/134 donor and admitting an explicit nine-word.

The two contact sets are **12,19,20,21,22,24,25,28** and **4,13,17,19,22,23,25,27**. Neither receiver can reject an old nine-word by itself: eight contacts never exhaust the palette. On the saved old word each has only hue 6 available. Deleting **only** (29,30) permits both receivers to use 6, so this obstruction genuinely needs the bridge. The same old word extends the previous 30/165 remount. Conversely, the packet gives an old word that extends 31/174 but not that remount, and another that extends the remount but not 31/174.

| Chart | Old partitions passing old comparisons | Pure bridge rejections | Extendible |
|---|---:|---:|---:|
| 31/172, (13,27) open | 31,823,029,260 | 30,561,480 | 31,792,467,780 |
| 31/173, (13,27) restored | 24,336,879,048 | 30,561,480 | 24,306,317,568 |
| 31/174, plus (2,22) | 19,161,243,576 | 24,923,016 | **19,136,320,560** |

The bridge is real but modest in coverage. Most of the gain over 29/156 comes from (2,22), not from linking two receivers. A larger absolute fraction of rejected words does not measure distance to a ten-colour witness.

## Replay

    python replay-linked-eights.py
    python count-linked-eights.py combined-fold-156.json linked-eights-{172,173,174}.json

The exact counter (NumPy) keeps two contact-hue masks in the existing three-block join. A proper old word fails iff both masks equal the complement of the same singleton. Because there are only eight contacts per receiver, asking both masks to contain the other eight hues is sufficient; different singleton events are disjoint. The right-block tables count both masks by a two-dimensional superset sum. With the usual pinned seven-clique, divide by two for the two unused colour names at the clique.
