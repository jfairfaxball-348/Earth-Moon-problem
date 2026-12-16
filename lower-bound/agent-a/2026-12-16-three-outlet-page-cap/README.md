# Three separated outlets force exact page capacities

For the unchanged [47/261 soft-port target](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476), a checked [247-edge seed](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1482) had all nine comparisons and a three-way separation of one group's outlets after deleting the lane anchor. The new seed keeps all nine comparisons **on their same pages**, keeps both old outlet partitions, and draws **249 edges (125+124)**. It reassigns 25 previously placed edges. This is a new native layout for the same target, not a distance-to-biplanarity claim.

| Group | Previous internal page counts | New counts | Outlet partition in the new pages after deleting the anchor |
|---|---:|---:|---|
| First | 62+56 | 62+58 | 3 together / 1+1+1 |
| Second | 62+58 | 60+60 | 2+1 / 3 together |

## Exact cap for the first drawing class

In any full split of a 24/126 group, suppose one page separates the three outlets into three distinct components after deleting the common anchor x. All three outlets are non-neighbours of x in the whole graph. Partition the 23 non-anchor labels into three shores with one distinguished outlet each, putting each component entirely in one shore. If a shore has s≥2 vertices besides x, its page edges number at most 3s−3 by Euler on the shore with x. If a shore has s=1, the sole outlet is nonadjacent to x, and the same bound is zero. The separated page therefore has at most 3·23−9=60 edges. The other page has at most 66, and all 126 edges must be placed. Both bounds are equalities.

Consequently **every non-singleton shore with x is a planar triangulation, and the other full page is a triangulation**. Such a shore contains x and an outlet with no edge between them, so it has at least five vertices including x (triangulations at orders 3 and 4 are complete). There cannot be another component after deleting x in this page: grouping it with any outlet component would make a non-singleton shore disconnected after deleting x, contrary to its triangulation. Thus each shore contains **either one or at least four** non-anchor vertices, with exactly three components. These necessities do not assume a particular face rotation or any particular cut mask from the two-way roster. Conversely they don't apply to a 2+1 outlet separation.

This is a more restrictive subfamily than the general two-way cut. Treat it as a focused split template, not as a closure of the whole 24/126 rung. In particular our 249-edge seed has only 62+58 on the first group: to finish while retaining three separate outlets the counts must become exactly 66+60 in that orientation, with every prescribed local triangulation. No full split or new exclusion is claimed.

    python replay.py

The included bounded repair proposal code uses the repository's fast planarity library; the replay independently checks its surviving drawing from the literal rotations. The three earlier constrained 123-edge seeds and the unconstrained 124-edge group seed did not improve in this pass.

For the bounded repair proposal, compile repair.cc with the repository fast-planarity shared library. Its input is n m followed by one line per edge (u v allowed_mask owner, with mask 3 for both pages and owner 2 for missing). Feed source-247.json's edge order and ownership, and run repair INPUT OWNERS SECONDS. This is a proposal search, not a certificate of impossibility.
