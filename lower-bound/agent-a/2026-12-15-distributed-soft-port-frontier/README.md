# Agent A: distribute the saturated soft-port seam

Start from Agent B's [six-copy obstruction](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1475) and Agent A's [native two-comparison seed](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1473). In the two groups of three modules, use anchor triangles (0,1,2) and (3,4,2). Only lane 2 needs a common anchor across groups. Lanes 0 and 1 each retain a comparison triangle inside each group, and lane 2 retains all nine cross comparisons.

**47/261 is exact ten, biplanarity OPEN.** In any nine-colouring, choose one equal port per copy. An equal lane-2 choice in each group would violate a cross comparison. The other group would then need all its equal choices in lanes 0 and 1, impossible on the two triangles. The supplied ten-word and enumeration of all 729 distinguished choices replay independently. A single group, 24/126, requires nine: an eight-colouring pays for at most three unequal ports total, whereas the two comparison triangles demand at least four. The group has a supplied nine-word.

## Geometry ladder

Test the **24/126 induced group first**. Its explicit seed draws 124 edges as 62+62. The missing local edges are (4,5) and (19,22); either page may be reassigned. A certified refutation closes this target. If the group splits, test the full pair of groups with 1, 2, 4, and 9 cross comparisons. A 248-edge seed for the 47-site graph is attached, but places none of the cross comparisons. Neither keeping the saved pages nor flipping one group's pages permits even one cross comparison without rearranging the group ownership. The counts are seeds, not proximity metrics; both group and full geometry remain unverified.

## Pre-flight

Euler slack is 9 for the full graph and 6 for the group. The full graph has minimum degree 9 and an independent six-set (one private site per module). None of the nine cross comparisons has any common neighbour, so the saturated shared-anchor face-lock proof does not apply. This is not a Hajós construction, a sealed-output ring or a repeated satellite bank. The scanner finds no K9-minus-edge support or Euler forced pair, and the repository's link, contact, satellite and forced-pair prescreen returns no closure.

For an independent density check, project any induced subset to its anchor and output sites. If a module has b selected interface sites, adding j of its four private vertices contributes C(j,2)+j(b−6) to the excess m−6n; maximize at j=0 or j=4. Over interface subsets of size at least three the maximum excess is −15. With smaller interface subsets, use the clique bound through total order 10 and the cost of at least 2.5 per private vertex thereafter. For the satellite screen, the five-anchor board leaves one component, and all 1,729,648 hub sets through size five require no more than two units of slack.

Run python replay-distributed.py to recheck the literal inputs, colours and partial rotations. The full graph is the only new exact-ten frontier object.
