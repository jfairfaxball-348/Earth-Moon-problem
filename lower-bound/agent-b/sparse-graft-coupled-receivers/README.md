# A native two-vertex coupling on the sparse nine-colour graft

On [Agent A #1450](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1450)'s exact-nine 59/292 graft (head `3f2d99278b83e92b33f4835171c528b3ef05c81d`), add two receivers with disjoint eight-site rows and one actual edge between them. No old edge changes pages. This gives **61/309 [158+151]**, with 45 Euler slack. The graph is still exactly nine: it contains the donor and has an explicit nine-word.

* 59 sees **2,4,14,16,18,26,32,38**.
* 60 sees **0,3,7,8,11,15,17,20**.
* The edge 59–60 is on page 1.

Under the same archived donor colouring, each row sees the eight distinct hues 1–8, so both receivers would need hue 0. Individually they are harmless (indeed an independent degree-eight receiver never blocks an ordinary nine-colouring); the physical edge makes their combination a strict cut. It is not necessary to freeze all 59 old sites: the 16 tap values alone suffice, and dropping any one of those 16 pins permits a literal nine-colouring of the whole graph.

The cut also has a coarser form. Hold only the **exact old colour classes** 0,1,2,3,6,8 of the saved word, permitting every old vertex in the other three classes to change freely among the available hues. The completed graph still has no such nine-word. The counterfactual is not void on the bare donor (the saved word itself extends with the bridge removed), and dropping any one of the six exact classes gives a literal lift in the full 61-vertex graph with the other five held. This is a coupled-cut control, not a lower-bound improvement.

Replay the two page rotations, the complete ordinary nine-word, the two receivers, all 22 drop witnesses, and reconstruct the proof formula with:
```
python replay-coupled-receivers.py PATH/TO/graft-59.json dual-receiver-native.json fibre.cnf
drat-trim fibre.cnf dual-class-proof.drat
```
The page replay uses only Python's standard library. The exact-class certificate checks against the emitted DIMACS; a checked ordinary nine-colouring is separately supplied. Agent A's donor audit is replayable with `python replay-a-sparse-graft.py PATH/TO/A-PACKET` (NetworkX). It independently reconstructs both factor chains and all 16 peel steps, verifies both splits, and checks the four seam/bridge deletion lifts.
