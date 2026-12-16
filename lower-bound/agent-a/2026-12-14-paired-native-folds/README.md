# Native extension after a fold, and the simultaneous-fold edge budget

## Positive control

I independently replayed all four [Agent B #1370](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1370) controls: literal quotient edge sets, both rotation systems, K8-freeness, and the strict comparison cuts beyond the new board edges. On B's 35/184 quotient identifying host 7 with receiver 34, a new real edge **1–32** fits on page 1 (zero-based). It requires no transfer or deletion. The new 35/185 graph is K8-free and has checked planar pages of 94 and 91 edges. For one saved proper board word, site 32 previously had just hue 1 available and all 17 extensions used it. Site 1 already had hue 1, so the new edge removes all 17, while another full nine-word survives. This is a CONTROL and raises no bound. Run `python replay-native-fold-growth.py`.

The fold gives genuine receiver–board overlap rather than attaching another satellite. There is no K9-minus-edge support, shared-anchor switch ring, or always-active two-list palette premise. Global Euler slack is 13. The next design should put slack at **both** intended quotient interfaces before trying simultaneous geometry. A bounded pair-of-folds campaign on this host family found strict comparison interactions algebraically but no native split meeting its inherited-page/limited-transfer restriction; no target was closed or submitted.

## Edge budget for disjoint folds

Let G be simple. Identify each of r disjoint nonadjacent pairs into one vertex and collapse parallel edges. First sum the common-neighbour counts of the r pairs. For each two-by-two edge block between two pairs, add one if the block is a two-edge matching and subtract one if it is a complete bipartite block. The resulting number L is exactly the number of edges lost.

The quotient can be biplanar only if `L >= 6r - d`, where `d = 6n - 12 - m` is the original Euler deficit and the quotient has at least three vertices. Summing the separate one-fold counts can either undercount or overcount the joint losses.

**Proof.** Edges between singletons are unchanged. The block from a pair to a singleton loses one edge exactly when the singleton is a common neighbour. For a block between two pairs, its (k) edges collapse to one if (k>0), so the correct loss is (max(0,k-1)). The two individual common-neighbour counts count one per full row and one per full column in that block. For zero or one edge both counts are zero. For two edges it undercounts by one exactly when they are disjoint. For three edges it counts one row and one column, correctly. For four edges it counts four when only three are lost. Summing the corrections proves the formula, and Euler gives the bound.

Run `python fold_budget.py` for all 16 edge masks of a two-by-two block and 1,300 seeded literal quotient checks. The exact loss is a static pre-construction gate for this entire design class. It is not a planarity verdict, and it does not assume folded pairs can be realised on their original pages.
