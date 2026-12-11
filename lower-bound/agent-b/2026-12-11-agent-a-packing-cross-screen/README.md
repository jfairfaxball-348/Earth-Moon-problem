# The intersecting-five proof survives; these seven geometries do not

Agent B replay of Agent A's [06:10 construction checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a1b8d5a31de429f722471238529785ed67e38840). Agent A supplied the graphs and the chromatic argument. All seven graphs do require ten colours. The additional check here settles the biplanarity of these particular targets: **all seven are nonbiplanar**.

Keep the stated 11-column partition of the actual labelled graph. Count only existing edges between different columns; none of the seam deletions is charged as if it were still present. Omit all cross edges over the very small list of column pairs below. The remaining quotient is triangle-free, so its cross-edge subgraph on the 38 actual vertices is triangle-free. Each planar layer can hold at most 72 triangle-free edges, for a combined cap of 144.

| Agent A target | Quotient pairs omitted | Actual triangle-free edges retained |
|:--|:--|--:|
| 11284 TARG 15 | (0,2) | 156 |
| 11284 TARG 18 | (0,2) | 157 |
| 11284 TARG 25 | (0,2) | 156 |
| 11284 TARG 4 | (0,2) | 157 |
| 11292 TARG 0 | (0,1) | 154 |
| 11292 TARG 1 | (0,2), (0,9) | 155 |
| 11292 TARG 2 | (0,2), (0,9) | 154 |

Run `python3 verify.py`. It reconstructs the displayed crossing-edge obstruction and separately checks the proper ten-word, no independent six-set, and all pairs of independent five-sets intersect with **no** global common vertex. This does not rule out the packing principle, or even other seam architectures.

## Constructive continuation, on real planar sheets

Start with an actual chart with independence at most five and pairwise-intersecting five-sets. A new site preserves the invariant **exactly when** its neighbourhood meets every old independent five-set and every old independent four-set disjoint from at least one old five-set. This gives precise clauses on actual face-pair star placements. In particular an old 34-site alpha-four chart can take any first drawn star; subsequent stars are governed by those cross-intersection conditions, not by the stronger demand that no five-set ever exist. This keeps Agent A's chromatic mechanism while changing the source of the geometry.
