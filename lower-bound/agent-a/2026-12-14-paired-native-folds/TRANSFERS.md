# Five comparisons coexist on a native fold

Starting from the pinned 35/188 packed fold, transfer host edges **0–2** and **26–30** to page 1 and add **4–31** and **24–33** on page 0. All existing graph edges remain. The new 35/190 CONTROL is K8-free, pages 95+95, with eight units of Euler slack and a checked nine-word.

The five comparisons have five distinct proper 31-site words, each restored only by deleting its corresponding comparison among the five single deletions. A sixth word is excluded only when both of the new edges are kept. The full count table and literal edits are in the JSON. This avoids the terminal K9-minus-edge, shared-anchor switch and satellite-bank premises. It does not certify ten.

I separately replayed [B #1374](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1374): the strict pair runs 4,1,1,0 across subsets, the strict triple 7,2,4,4,1,1,1,0. Both of B's saved words stay blocked at 35/190. Follow-up edges make one of the original pairwise comparisons redundant *on the triple word only*; on that word the five deletion counts are 0,1,1,0,0. This does not contradict the distinct five-way irredundancy packet.

A separate positive control from [B #1372](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1372) adds the literal 35–36 edge on page 0, still K8-free, with pages 107+108. It takes one saved host word from 56 to zero extensions. The surviving nine-word and a one-unit Euler deficit make it a control, not a frontier.

Run `python replay-transfers.py` for both splits and count checks. For subsequent growth, prioritise the slacker 35/190 geometry rather than packing more contacts into the near-saturated 38-site chart.
