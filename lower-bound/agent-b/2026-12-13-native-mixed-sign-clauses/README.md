# Native mixed-polarity match clauses

The input variables are equality of actual independently labelled terminal pairs in an ordinary nine-colouring. No terminal comparison is a virtual edge.

A sparse **33/149** torso preserves the signed triangle's exact seven match masks. At two corners, each of the two neighbouring pairs separately covers a literal eight-clique. If both pairs match, their common colours must agree, since the clique uses eight distinct colours. At the third corner the union of its two pairs covers an intact eleven-vertex Sulanke nine-chromatic body, so, when both pairs match, their colours must differ. The resulting equal/equal/different cycle rules out the all-matches mask; the seven other masks have explicit nine-words.

Mount one, two, or three copies of Agent A's opposite-isolate 10/42 OR3 gate on distinct matching pairs of that signed triangle (the 39/210 version also works). The graph of each positive tile is K10 minus the three independent comparison pairs. Among three pair comparisons at least one must match in any nine-word. Its chosen output pair has a different isolated endpoint in each recorded sheet. In each sheet the mounted tile therefore touches its old graph in only one nonisolated vertex, and the planar union is a vertex-sum. The final rotations use the same actual labels in both layers and are independently replayed.

| Sparse order/edges | Ordinary-nine relation | Witness words |
| --- | --- | --- |
| 41/191 | if both remaining signed pairs match, at least one of two hard pairs matches | all 15 feasible masks |
| 49/233 | if the remaining signed pair matches, at least one of four hard pairs matches | all 31 feasible masks |
| 57/275 | at least one of six hard pairs matches | all 63 feasible masks |

The corresponding dense versions are 47/252, 55/294, and 63/336. These are actual implications, not hypothetical colour assignments. They provide a common geometric language for joining A's positive gates to B's signed sheets. All six graphs still admit nine colours. The next step is an actual overlap that constrains the hard pairs; a logical wiring diagram alone does not certify the new union.

Run `python -S replay.py`. This verifies both explicit rotations, the exact logical obstruction on the literal support subgraphs, and the listed colour words. No nonstandard Python packages are needed.
