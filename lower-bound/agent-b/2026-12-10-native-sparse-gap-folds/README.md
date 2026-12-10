# Actual folds and edge additions in sparse donor assemblies

Two verified graphs restrict the old splice interfaces without treating
any equality or inequality as an imaginary edge:

| Actual two-layer graph | Original gap modes | Surviving gap modes |
| --- | ---: | ---: |
| 30 vertices, 141 edges | 9 | 1 |
| 39 vertices, 186 edges | 27 | 6 |

The **30/141** graph physically identifies old labels `0=2` and `11=12`,
and installs the edge between old labels `11` and `19`. The labelled
certificate gives the quotient map and both planar rotations of the
result. The **39/186** graph uses one actual identification and two actual
edges. In each case the original sparse rank-nine donor is retained
through the quotient map, so a proper eight-colouring of the result
would pull back to the donor. Proper nine-colourings are explicit.

Each original literal splice has two removed-edge pairs. Their equality
bits cannot both be one, because the actual Hajós bridge connects the
two nonshared endpoints. The retained charts supply a full proper
nine-colouring for every combination of the three other pair states.
Checking the exact equality and inequality conditions then gives the
new tables: any proper colouring of the folded graph pulls back to
an allowed old colouring, and every allowed old colouring descends.
The counts are **gap modes**, not counts of full colourings. All graphs
still admit nine. This is a smaller, physically restricted target for
further coupled receivers.

Run `python3 verify.py` to replay the actual partitions, donor
construction, mode words and exact transformations.
