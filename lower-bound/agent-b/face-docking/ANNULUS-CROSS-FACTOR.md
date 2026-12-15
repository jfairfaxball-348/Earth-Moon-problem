# A real comparison between the cross-factor triangle and the annular K7

Keep all vertices and page edges of [A’s 44/224 cross-factor triangle](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1393). Mount the complementary K7 pages on old-face boundaries (2,15,16,20,5,9) and (11,28,21,24). The result is **51/267**, pages **137+130**. No old edge moves. The old triangle's strict donor word still fails; the new clique is separately compatible with that word (4,554 assignments).

The actual comparison **43–46 on page 1** joins A's triangle receiver to the K7. It is drawable with no old transfers. The result is **51/268**, pages **137+131**, with 26 Euler slack, no K8 and exact nine (four-factor Hajós donor and a proper full word). On one fixed proper colouring of all 44 old vertices the new comparison cuts **976 of 7,182** former extensions, leaving 6,206. This is a physical link but not a new rejection on projecting to the old chart.

## Why a single crossing cannot be enough in this layout

For any fixed proper nine-word on a host, adjoining a clique with t sites gives each new site a list of at least 9 minus its old-contact degree. Sort these lower bounds from least to greatest. If the ith is at least i for all i=1,…,t, then every subset of i lists contains one with at least i hues, so Hall gives an extension for **every** host word. Actual overlap between old colours can only improve the lists.

On the 51/267 layout the seven tap degrees (labels 44–50) are 3,2,5,2,3,3,4. The above test survives **every single new host contact**. With two contacts, the only pair of new-site endpoints not excluded by the test is **45 and 47**, the two degree-two sites, one addition each. This is a necessary colour-budget requirement, not a geometric feasibility result. A link only at 46 cannot remove an entire old word here. The same comparison could matter on a rebalanced annulus with different supports.

Replay: `python replay-cross-factor-annulus.py native-cross-factor-k7.json native-cross-factor-linked.json`.
