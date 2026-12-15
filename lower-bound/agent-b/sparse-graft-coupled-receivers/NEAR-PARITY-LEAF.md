# Close a live escape in the odd cycle with one native branch

On [B #1456](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1456)'s 68/370 cycle, insert one vertex with donor taps **5,14,21,23,24,35,37,40** and one edge **62–68**. This gives **69/379 [188+191]** without transferring any edge. It remains K8-free, leaves 23 Euler slack, and has a literal nine-word.

A new donor word extends to the 68-site parent: six cycle vertices have list {0,1}, but their seventh, vertex 62, has {0,1,2} and can break parity with 2. The actual new leaf is forced to hue 2 by its eight donor taps. Its edge now takes that escape away. Under this same donor word, **all seven cycle edges and the new leaf edge are essential**: each individual deletion restores a checked extension. This is a different mechanism from the previous raw two-list cycle, not a second independent veto.

The exact unicyclic projection routine handles arbitrary lists, including singleton lists and lists smaller than the exterior degree. It leaf-prunes, then tests successive reachable hues for each first hue on the remaining cycle, and lifts a survivor back through the leaves. As a calibration, **110 of the 111** donor words in [A #1457](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1457)'s menu extend to both 68 and 69 charts, and one to neither. Hence the new obstruction is real but very sparse on that menu. The menu is not an exhaustive set of donor colourings. Also, all seven positions of a single third-hue escape are feasible in the 68-site chart. A bounded cofacial chord check did not force all colourings of any one such mode to fail. The verified leaf is a word-dependent palette branch, not a universal detector for that mode.

## A degree-nine gate check and a multi-component screen

Independent replay of A #1457 confirmed all 111 proper menu words, 1,419 co-colourable donor nonedges, distinct signatures for the claimed clique counts, and both triangle drawings. Its degree-ten tap changes {5,8}, {1,5}, {1,5} to {5}, {1,5}, {1,5} without a donor transfer. The connected degree-nine exterior theorem is sound: a strict list-degree surplus at any one vertex permits a spanning-tree greedy extension, and in a bad degree-list assignment an end block forces equal lists at its noncut vertices. If the old rows of these vertices are different cliques, the menu separates them; if they coincide, the end block produces a K9. This is for one connected exterior, not a closure for several components.

A useful sufficient screen for several components follows from the same proof. For each component of total exterior-vertex degree at most nine, mark the menu words that either co-colour a nonedge in an old tap row (giving slack) or separate the tap hue sets of two same-degree noncut sites in an end block (contradicting the bad degree-list characterization). Components already having permanent slack, or whose exterior is not a Gallai tree, mark every word. If the intersection of the marked sets is nonempty, the separate lifts combine to a total nine-colouring. An empty intersection is inconclusive. This gives a common-word test, not a claim that componentwise extendibility suffices.

Replay:
```
python replay-near-parity.py native-odd-cycle.json near-parity-leaf.json
python unicyclic-lists.py near-parity-leaf.json native-odd-cycle.json PATH/TO/menu.json
python replay-a-degree-nine-gate.py A-PACKET PATH/TO/graft-59.json
```
For the last (NetworkX) replay the packet has `menu.json`, the 62/316 graph as `tri-base.json`, and the 62/317 graph as `tri-plus.json`. No ten-colour witness is claimed.
