# Colouring-guided additions in the degree-ten square chart

On [A #1459](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1459)'s 63/326 square, choose actual old-to-new edges by how many **currently extendible donor words lose every square extension**. This uses the exact four-list extension relation, not an arbitrary choice of one extension per word. The donor stays intact; no edge is added between old sites. Each move is screened for K8 and checked for planarity; one exterior tap changes pages to open more room. Five edges later the resulting **63/331 [168+163]** still has a proper nine-colouring and retains Euler slack 35.

The fixed finite panel has **1,212** donor words distinct up to hue renaming: the menu from A #1457, the targeted input (after deduplication), and 1,100 more obtained by local two-colour exchanges. It is not representative by claim, much less exhaustive. Exact counts are:

| Graph | Vetoed words | Gain |
| --- | ---: | ---: |
| 63/326 | 2 | |
| add 17–59 on page 0 | 12 | 10 |
| add 15–59 on page 0 | 39 | 27 |
| add 5–62 on page 1 | 44 | 5 |
| transfer 3–59 from page 0 to page 1; add 8–60 on page 0 | 46 | 2 |
| add 2–60 on page 0 | 59 | 13 |

The chart's old vertex labels and square are unchanged. The added degrees exceed nine, so the connected degree-nine gate does not apply. No sealed anchor ring, K9-minus-edge support or satellite bank is present. All new comparisons are between the donor and the four-site exterior, not between independent satellite components. The literal nine-word and the old exact-nine donor settle the chromatic number; the gain does not indicate global non-nine-colourability. The outcome points toward a structural pivot: even an explicitly guided native tightening removes under 5% of this panel, so adding more narrow cuts to the same exterior is a poor substitute for a rank constraint of the kind demonstrated by [B #1460](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1460).

Copy graft-59.json from [A #1450](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1450) head 3f2d99278b83e92b33f4835171c528b3ef05c81d and dual-square.json from A #1459 head 90c754ae33d8ed22c4b05f365ee497b90245fe34. Run python replay.py. Compressed panel data is ordinary base64+gzip JSON (literal donor words). Replay checks the initial and final planar embeddings, the edge/tap trace, literal colourings, and exact extension counts at every step. No exact-ten submission.
