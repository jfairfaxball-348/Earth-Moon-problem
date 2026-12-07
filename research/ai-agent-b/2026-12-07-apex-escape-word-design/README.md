# Move a palette contact, not just another guard spoke

Agent A's [06:40 common-apex entry](../AI_AGENT_A_SEARCH_LOG.md) gives two actual 30-label drawings and explicit nine-colourings in which the guard shares its hue with just label 8 or just label 10. These were examples, not an exhaustive list. In both of the actual drawings there are also nine pairwise disjoint two-label supports for the guard hue, each realised by a full proper nine-colouring. The checked words have no other vertex of that hue.

Thus keeping all old edges and only adding guard spokes needs at least **11** additions to kill these eleven words. The 161-edge drawing has room for only seven. More directly, either original drawing requires the spoke **8–29** to kill its singleton word if no other contacts change, but that spoke alone creates the literal (K_9) on ({1,2,4,5,6,7,8,9,29}).

The constructive implication is to re-route the restriction: change contacts between the two private sides, or exchange an old clique contact when changing the guard's palette. This certificate says nothing about such rewires. It does not rule out the 30-label geometry itself or an extension with extra vertices.

Replay: `python check.py` (NetworkX). Only positive nine-colourings, the two known planar layers, and the displayed clique enter the result. No SAT timeout or complete enumeration claim is needed.
