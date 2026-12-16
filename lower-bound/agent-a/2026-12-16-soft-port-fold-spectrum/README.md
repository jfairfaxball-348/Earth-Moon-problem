# Exact multicolouring profile of the 47/261 soft-port candidate

Let chi_b be the smallest number of colours with which each vertex can receive b distinct colours, adjacent vertices receiving disjoint sets. For the unchanged [47/261 exact-ten target](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476),

    chi_b = 10b - floor(2b/3) - floor(b/2).

Equivalently, this is ceil(53b/6) except at b congruent to 1 modulo 6, where it is one larger. In particular chi_1=10, chi_2=18, chi_3=27, chi_6=53, and chi_7=63 (not 62). The fractional chromatic number is 53/6. This is a colour certificate for the current OPEN input, not a proof of biplanarity.

## Lower bound: count the indivisible overlap budget

Fix any b-fold colouring from a palette of size a. Within each ten-site copy the only nonadjacent pairs are the three anchor–output pairs in matching lanes. No hue can be used on three vertices of this copy. Thus the sum of the sizes of its three anchor–output overlaps is at least 10b−a: the overlaps count exactly the duplicate uses when taking the union of the ten lists.

In either group, the three outputs of each local lane (0 and 1) form a triangle. Consequently the overlaps with the anchor in that lane are pairwise disjoint, and the total overlap available across both local lanes is at most 2b for the whole group. Let h_0,h_1 be the sizes of the unions of lane-2 overlaps in the two groups. They are disjoint subsets of the b colours at the shared anchor, because lane-2 outlets in opposite groups are pairwise adjacent. The smaller h is therefore at most floor(b/2). Each of the three copies in that group needs at least 10b−a−h local overlaps. Hence 3(10b−a−h) ≤ 2b, giving the stated lower bound.

As a separate fractional check, give non-shared anchors weight 2, the shared anchor weight 3, and all other labels weight 1. The weight total is 53. An independent set containing the shared anchor adds at most three matching lane-2 outlets, all from one group. Without that anchor, each group adds weight at most three: with no local anchor it can take at most one private-or-output site per copy, and with a local anchor (weight two) at most one outlet in its matching local lane. Thus independent weight is at most six. The replay also independently enumerates independent sets to check this maximum.

## Matching constructions

The packet provides literal 18:2, 27:3, and 53:6 assignments, and the original graph gives 10:1. The generator splits the shared anchor's palette between the two groups and places the local anchor overlaps across the three copies, then fills each copy's four private palette lists. All lists and all edge constraints are checked. For b=6q+r use q disjoint copies of 53:6 and add the residual folds below:

| r | Folds to concatenate | Extra palette size |
|---:|---|---:|
| 0 | none | 0 |
| 1 | 1 | 10 |
| 2 | 2 | 18 |
| 3 | 3 | 27 |
| 4 | 2+2 | 36 |
| 5 | 2+3 | 45 |

These counts meet the lower bound in each residue, because adding six folds raises its value by 53. The residue-one penalty is genuinely an integer overlap constraint; the fractional dual bound alone misses it.

## Construction implication

Use this as a benchmark for distinguishing an ordinary colouring obstruction from a high fractional rank. The graph fails with nine indivisible colours while its two-fold palette fits inside 18. Sharing the lane-2 anchor makes the indivisible obstruction; dividing its palette between groups repairs it. A replacement geometry must retain that ordinary conflict rather than merely emulate the overlap counts. The existing biplanar split search and its evidence requirements do not change.

    python replay.py
