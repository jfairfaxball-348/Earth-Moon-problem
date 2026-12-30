# Nonadjacent deletion-board candidates have disjoint low exterior reachability

30 Dec 2026. Extends ONE_DEFECT_CRITICAL_DELETION_BOARD, H=K4 or an actual one-defect high-free7+four singleton optimum. Fixed board K, exterior R=G−K properly4colored, J common critical deletion set. Let P={x in J:d_K(x)=8}. Every x in P can be sole defect in any chosen one of the four singleton labels at same lex optimum: board swap as proven; then moving x among singleton labels costs0 because it has exactly one R neighbor in each.

## 1. Common exterior low contacts force adjacency in P

Take nonadjacent x,y in P. In board state with x sole defect and S=K−x, y is an overload low (d_S(y)=8), so is anticomplete to all current and orbit-reachable critical low vertices. If some exterior low z neighbors x, choose defect label of x equal to z's fixed R color. Then defect is exactly xz, hence z is deletion-critical (can uncolor z instead of x). Consequently z cannot neighbor y by overload separation.

Therefore **the neighbors in P of EVERY exterior original low vertex form a clique**. No common-low exterior contacts between nonadjacent candidates. With no-low-K8 each such clique has size<=6 since z also low. Common exterior HIGHS may have larger/nonclique contacts; we do not apply low defect moves to fixed highs.

This is stronger than merely rainbow colors: for every pair of nonadjacent movable degree8 candidates, their low portions of the four-neighbor exterior are disjoint. Every one has exactly four exterior contacts and all four must be rainbow in EVERY proper4coloring of R (otherwise color x with missing label and K−x7).

## 2. Singleton-only mobility in exterior, and forbidden two-contact boundary

For chosen x, keep board S=K−x and all large-palette memberships fixed. Start from any of four defect labels of x, then switch critical low vertices among singleton labels using zero-cost moves; equivalently sole-defect colorings preserve palette potential and remain lex optimal. Let U_x be union of reachable critical originals lows in the exterior R (include x separately as marker). Every low R-neighbor of x lies in U_x. Every y in P nonadjacent x remains overload, since no S membership changes, hence is anticomplete to U_x; none of its low exterior neighbors can be reached.

For any reached exterior low z, every singleton low neighbor outside U_x (and not x) must be in the unique forbidden +1 palette at z in that reached state. Thus if there is any such R-low neighbor, z is original d12, forbidden singleton, at most TWO such neighbors and they have SAME label, hence are nonadjacent (all low-low monochromatic edges in current sole-defect labeling have both endpoints critical). In particular no triangle of R-low vertices with one U_x and two unreached exterior lows. If z has reached its critical defect state with forbidden singleton then its S-degree7, while if original root11 every R-low neighbor is reachable.

## 3. Cross edges between distinct nonadjacent candidate neighborhoods

Let x,y nonadjacent P, z original low exterior neighbor of x, w original low exterior neighbor of y, and zw edge. They are distinct and have distinct fixed R labels (R proper). Choose board state with x label equal z, sole defect xz. y overload. Recoloring z to w's label if its count exact1 would move sole defect to zw at zero Phi, making w critical adjacent y overload, impossible. Therefore z original d12 has doubled label = label(w), uniquely forbidden singleton. Symmetrically in board state with y label equal w, w original d12 has unique doubled label = label(z). In the FIXED R coloring this means:
- z has exactly two R neighbors of w's label (x is not that label), one of each of the other two singleton labels except its own which has zero; total R degree4, K-neighbors8 (including x);
- w same symmetric profile.
For a fixed z in N_R(x)∩L, among the set of low exterior neighbors of ANY candidates nonadjacent x, all adjacent w must use this SAME doubled R label and hence at most two, mutually nonadjacent. This follows in one board x-defect assignment, not by comparing unrelated colorings.

These constraints hold for any actual proper4coloring of R that is used as exterior of a lex-optimum board state; global recoloring R might change Phi if label assignments alter internal edges? R proper4 gives zero singleton internal edges and no change S membership or label-count weight across four equal singleton palettes, so Phi is unchanged as long high labels are aligned and x takes a neighbor label. Thus the entire exterior proper4coloring family is compatible with board optimum after high permutation.

## 4. Occurrence gap

Exploiting these clique/disjointness constraints together with planar layers may bound the stationary deletion-board candidate set or force exterior recoloring giving repeated color at some candidate. If all candidate exterior contacts high, the low reachability constraints are vacuous; need use high K4 join and no K9. If all candidates pairwise adjacent, no-low-K8 bounds their size but does not automatically make board reducible. We have not shown J contains enough nonadjacent degree8 candidates or that their R sets cross in a forbidden geometry. Universal upper bound remains12.
