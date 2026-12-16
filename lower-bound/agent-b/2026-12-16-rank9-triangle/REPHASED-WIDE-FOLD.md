# Rephase the two pages before extending the wide fold

The 30/160 chart from [#1515](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1515) has no individually addable K8-free comparison if every edge keeps its original page. It is not blocked as a graph. Transfer a few old edges between the pages, preserving all graph edges, then insert (17,29) and three comparisons among the donor labels. No new site is needed. The receiver now forbids a word if the **thirteen** actual neighbours exhaust the nine colours; it need not see each colour exactly once.

This is complementary to [Agent A's second fold](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1516), which identifies 17 and 29 instead of joining them. The two constructions make opposite choices about those sites. They each admit old donor partitions the other rejects, so neither subsumes the other. Concretely, in label order 0 through 28:

- `[0,1,0,8,2,3,4,5,6,1,2,5,2,3,4,6,7,1,8,3,6,2,1,5,7,0,8,5,1]` extends the 30/164 by giving 29 hue 7, but fails (17,22) in A's remount 2.
- `[0,1,0,7,2,3,4,5,6,1,2,6,2,3,1,5,4,8,7,5,4,2,4,3,6,7,1,0,3]` extends A's remount 2 by giving 29 hue 7, but fails (1,14) in the 30/164.

All packets are controls. They contain the same labelled 29/134 rank-nine donor and have proper nine-words, hence are exactly nine-chromatic. Their two pages have explicit spherical rotations, and none has a K8. For every newly added comparison we give a literal proper nine-word after deleting only that comparison, with its endpoints equal.

## Exact effect

| Graph | Old donor partitions passing comparisons | Rejected at receiver | Extendible partitions |
|---|---:|---:|---:|
| 30/160 | 95,185,842,480 | 20,772,877,500 | 74,412,964,980 |
| 30/161 | 95,185,842,480 | 41,719,761,000 | 53,466,081,480 |
| 30/164 | 57,241,962,432 | 25,040,997,720 | **32,200,964,712** |

The single-edge stage moves (2,15) and adds (17,29). The strongest stage adds (1,14), (1,15), (10,14) and (17,29), with six reassignments of old page owners. Its split is 82+82, with four units of total Euler slack. The two stages are separately drawn extensions of the 30/160 base, not a claim that the exact drawings are nested. The final control removes 42,211,000,268 of the 30/160 survivors and retains about 5.46% of the original 589,952,160,000 donor partitions.

## Combine the genuinely compatible comparisons

Discard the thirteen-contact receiver from 30/164, leaving a 29/151 old chart. Unite its old comparisons with the five genuinely new old edges from Agent A's 29/153 second fold. This is a **29/156** chart with two independently constructed splits, **78+78** and **76+80**. It keeps every donor edge, all three new B old comparisons and all five new A old comparisons. It admits exactly **24,336,879,048** donor partitions. Both page pairs represent the same labelled graph.

The literal union with all thirteen B receiver contacts would have 169 edges at order 30, exceeding the biplanar Euler bound by one. Instead remount the receiver on nine different contacts: 12, 13, 16, 17, 20, 23, 24, 25, 26. This gives **30/165 [82+83]**, excludes exactly **508,326,336** more old partitions and still has a proper nine-word. Its **23,828,552,712** survivors are about **4.04%** of the original donor partitions. The value of the construction is joint A/B compatibility, not a claim that this percentage predicts a ten-colour witness.

## Replay

    python replay-rephased-fold.py
    python count-rephased-fold.py wide-fold-30-160.json rephased-fold-{161,164}.json combined-{fold-156,remount-165}.json

The count accepts arbitrary extra comparisons across the three fixed donor blocks, not only those with a pinned endpoint. It enumerates colourings of the left and middle blocks, keeping the labels of hues that appear on outgoing edges and a nine-bit mask of hues seen by the receiver. Conditional on those data the right block has a separate allowed list at each vertex. Canonicalizing these lists by a single hue permutation reduces the number of distinct right enumerations; apply the same permutation to the receiver's missing-hue mask. A superset sum of right masks then counts exactly the words giving the receiver an empty list. The seven-clique is pinned and the remaining two names can be swapped freely since every donor word uses all nine hues, so the final counts divide by two. These are donor projections, not full-graph colouring counts or estimates of distance to ten.
