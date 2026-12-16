# Lift a spoke through the second fold; count every donor pattern

B's [33/176 double fold](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1511) merges receiver 32 into old site 14. Of A's two spokes from [34/184](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1510), (14,32) would become a loop and is **not** used. The other lifts to the literal old comparison **(0,14)**, which fits on page 0 of B's quotient. The **33/177 [88+89]** graph takes nine colours. Add (10,12) on page 0 as well to obtain **33/178 [89+89]**, retaining every existing edge owner. Each new comparison excludes a saved donor pattern the other permits. Both keep the original nine-chromatic donor and have explicit proper nine-words. The two-page Euler slack is 9 and 8, respectively, and both graphs are K8-free. No satellites, dense switch rings or new exact-ten frontier.

## Exact projected counts, not counts of full graph colourings

Count a normalized partition of the 29 old sites once if it has **at least one** extension over all receivers.

| Control | Old partitions satisfying old edges | Extend over every receiver |
|---|---:|---:|
| A 34/184 | 516,559,680,000 | 495,839,627,216 |
| B 33/176 | 453,584,880,000 | 424,539,351,624 |
| 33/177 | 422,014,320,000 | 394,440,206,376 |
| 33/178 | 372,121,344,000 | 347,020,259,648 |

The two lifted comparisons remove **77,519,091,976** extendable donor partitions from 33/176, or about **18.26%**. This is a strict count on an unchanged labelled donor, not a proximity metric for a ten-colour witness.

The enumerator pins a first-block K7 to colours 0–6. It enumerates each old block conditioned on its seam colours and cross comparison, then joins its seen-hue masks at the three triangle vertices. The optional comparisons are accounted for by extra forbidden colours in the middle block. The other exterior in the 33-site charts is a single isolated receiver: its list is already determined by the first two blocks. In 34/184 the remaining exterior is a path joined at triangle vertex 31; possible colours of 31 are narrowed by the path's two lists before the triangle test. Hall's condition on the three post-join lists is exactly the existence of a proper triangle colouring. Free hue permutations fixing the right seam values allow equivalent mask triples to be grouped. The resulting number is divided by two because every donor word uses both still-unpinned hue names.

For B's 33/176, this independently recovers both its old-edge count and the 5,675,443,200 isolated-receiver rejections before the triangle test. The new counts include the triangle.

## Replay

Use the directory for [B #1511](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1511) and for [A #1510](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1510).

    python replay.py path/to/1511-packet path/to/1510-packet

For the counts, compile the two C++17 helpers into the same directory as volume.py, then run the following two commands from an otherwise empty scratch directory once per chart JSON. The first command writes the reproducible marginal tables to the scratch directory. The second joins them, and prints the labelled extendable count and the count modulo hue permutation.

    c++ -O3 -std=c++17 path/to/local.cpp -o path/to/local
    c++ -O3 -std=c++17 path/to/join.cpp -o path/to/join
    python path/to/volume.py path/to/chart.json
    path/to/join

The geometry and literal ablation replay needs only the Python standard library. The count uses no SAT oracle or sampling.
