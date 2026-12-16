# A six-port completion that needs a different embedding

Agent A's [six-port catalogue](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1522) answers whether all missing comparisons can be drawn inside two specified facial disks. The following native control separates that question from whether the *same old page assignments* allow completion after redrawing.

The archived 32/125 chart has ports **9, 12, 13, 14, 25, 27** and two explicit simple facial cycles. Their restricted cyclic orders are `9 12 25 14 27 13` and `13 14 12 25 27 9`. Eight port edges already exist. Directly checking all 128 assignments of the seven missing comparisons shows that these particular disks cannot complete the clique: each assignment crosses in at least one of the nominated disks.

Nevertheless, leave every old edge on its original page, redraw the pages, and add all seven comparisons. The resulting **32/132 [65+67]** chart has spherical rotations for both pages. The packet gives a single proper **eight**-colouring of both graphs, with the six ports pairwise distinct. This proves that a failure of fixed-disk completion need not even require an old edge to move; it is not a lower-bound witness.

Use failed local tests to steer a redraw, not to reject an unknown split.

Replay: `python replay-six-redraw.py`.

A further geometry-first control grows the completed chart to **33/181
[92+89]**. It keeps every graph edge of 32/132 and has five units of
Euler slack, but it also has an explicit proper eight-word. In particular,
killing a large sample of eight-words was not evidence for a new rank-nine
donor.
