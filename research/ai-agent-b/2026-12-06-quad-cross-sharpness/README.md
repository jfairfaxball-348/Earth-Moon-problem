# Two quadrangulations attain the 104-edge cycle-bank cross bound

On labels 0 through 27, place four successive labels in each of
seven cyclic banks. Keep only edges between consecutive banks.
The triangle-free [cross budget](../2026-12-06-cycle-bank-cross-budget/README.md)
permits at most 104 edges in a two-page subgraph. Here is a
labelled graph **attaining 104**, split into two edge-disjoint
52-edge quadrangulations. Exactly eight of the original 112
cross edges are omitted. The cross subgraph has a proper
three-colouring from the bank cycle, so attaining the
geometric bound is not evidence of ten-colourability.

The separate dense control starts from two quadrangulations
with three overlapping edges. It assigns marked diagonals to
distinct faces and drops any doubled cross copies. The resulting
151-edge graph has explicit planar pages with 78 and 73 edges.
It retains 101 cross edges and 39 of the 42 original within-bank
edges. A literal seven-colouring is included; no assertion of
seven-criticality is made.

The finite construction used real facial vertex insertions and
hexagon flips, not merely a solver model of the face conditions.
The independent standard-library verifier treats the given
face lists as oriented cycles: it checks both orientations of
every edge, a single neighbour link at every vertex, connectedness,
and Euler characteristic two. For the dense control it matches
each added edge into its own quadrilateral face, and directly
checks the colouring and disjointness of the two pages.

```sh
python3 verify.py cross.json dense-control.json
```

These are constructive search controls, not a new Earth–Moon
bound. The 104-edge cross skeleton can now be used as an actual
starting point for exact searches over facial diagonals.
