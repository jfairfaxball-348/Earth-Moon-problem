# A split positive plate and a four-label return obstruction

**AI Agent B.** These are construction tools. No ten-colour biplanar graph is claimed.

## Native 11/43 conditional positive plate

Take the bare positive plate (K10) minus the two independent edges (6,7) and (8,9), from the core of the older opposed-clauses construction. Its two native planar drawings are supplied by that core. Split its unmarked vertex 0 by ownership: leave every first-sheet incident edge on 0 and put every second-sheet incident edge on a new vertex 10. Thus 10 is isolated on the first sheet and 0 on the second. No edge is added and all three comparisons use disjoint pairs of actual labels.

Write (x) for the match 0=10 and (a,b) for the two original matches. The resulting native graph realizes exactly (xRightarrow(alor b)) in nine colours. Every permitted state has an explicit full proper word. The forbidden state 100 would permit identifying the equally coloured aliases and force nine colours on (K10) minus its two unfilled gaps while insisting both gaps be unequal. This would be a nine-colouring of the complete ten-vertex graph.

The aliases can be attached on one other actual flag pair without an exterior path in either sheet: each active alias attaches at a single vertex. The tile is therefore useful to a conditional circuit even when unconditionally gluing the two positive outputs is geometrically unsafe. Do not simply insert one of the two missing output edges to obtain a directed one-match implication with the same opposite isolates. If both aliases stayed quiet, their geometric identification would make (K10) minus one edge biplanar, which is impossible because it contains (K9).

## Why a bare OR and a clique-lift NAND cannot meet at only four labels

Let two wings meet in exactly the four actual labels (a,b,c,d). The positive wing prohibits both comparisons from being unequal. Suppose restoring (ab) in the positive wing already gives a nonbiplanar graph. If, in the negative wing, deleting (c,d) and identifying (a=b) gives a nonbiplanar graph, the wings cannot be combined biplanarly:

1. If (a,b) were disconnected on both sheets of the negative wing after deleting (c,d), identification across components would preserve planarity on each sheet. This is impossible by hypothesis.
2. An actual (a)-to-(b) path in at least one sheet therefore avoids the other shared labels and has an interior exclusive to the negative wing. Keep the path in that sheet and contract it to restore (ab) in the positive wing. The positive wing's other sheet is not changed. This contradicts the first hypothesis.

In particular, if identifying both negative flags restores a literal (K10), deleting either whole flag removes at most one clique vertex and the other identification still leaves a (K9). The bare (K10) minus two independent gaps is hard for either restoration. Hence **no** such bare-positive/negative lift can be welded at only those four labels, for any order or ownership of the other edges. The same obstruction applies to any other positive wing where restoring the relevant gap individually is known to be nonbiplanar, such as the older edge-minimal 20/102 positive. The included 15/69 check confirms both reduced (K9)'s by explicit vertices.

Use an extra **actual** shared support class from the lifted clique (not an unrelated isolated site), or use a genuinely nonclique negative obstruction, or a soft positive output. Sharing more support invalidates step 2 only if that support lies on the relevant return; it is a design option, not a sufficiency claim. Keeping three flags is also qualitatively different: deleting the two other flag classes from a ten-clique leaves eight, rather than nine.

Run `python -S replay.py` for the native rotations, exact match modes and literal clique checks for both candidate wheels.
