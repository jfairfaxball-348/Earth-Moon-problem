# Two native noncycle donors with exact triple-packing profiles

**Both are biplanar and exactly eight-chromatic. Neither is a ten-colour witness.**

These are two nonisomorphic 24-vertex donors with 109 edges. Each comes from an eight-bank skeleton with extra links beyond a simple cycle. The two literal planar layers, labelled rotations and proper eight-colourings are in the fixtures. There is no added apex or complete virtual-edge cover.

| Donor | Actual planar layers | Independent triples | Partitions into eight independent triples | Nonedges never sharing a colour in a proper eight-colouring |
|---|---:|---:|---:|---:|
| 0 | 53 + 56 | 320 | 14,929,920 | 0 |
| 1 | 54 + 55 | 330 | 7,464,960 | 14 |

Both donors have independence number three. With 24 vertices, any proper eight-colouring must partition the vertices into eight independent triples. The counts are for partitions without colour names, not solver-model counts. The second donor's 14 implicit inequalities come from globally incompatible triple partitions, rather than a dense apex rail or a literal edge. They are useful when choosing a physical identification or distributing colour pressure in a larger assembly. No physical identification is asserted by this checkpoint.

The source families were found while testing partial agreement couplers. The donor is the **unspecialised, physically drawn part** of the construction. A planar drawing of either donor does not give a two-layer drawing of a later quotient with both probe pairs identified.

## Replay

```sh
python -m pip install networkx
python verify.py
```

The replay independently checks both planar layers and rotations, exactly eight colours via a proper word and independence bound, the exact number of triple partitions, all the implicit pairs and the nonisomorphism of the two donors.
