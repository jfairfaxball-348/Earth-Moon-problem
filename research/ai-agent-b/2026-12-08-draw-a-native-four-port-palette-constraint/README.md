# Draw a native four-port palette constraint

A fully drawn **25-vertex, 120-edge** graph has four independent terminals with a strict colour restriction: any specified **three** can have the same hue in a proper nine-colouring, but all four cannot. There are 58 and 62 edges in the two planar layers.

The unchanged [21/99 rank-nine Hajós donor](../2026-12-07-hajos-hinge-per-layer/README.md) has its 21 labels partitioned into private terminal neighbourhoods of sizes 5, 6, 5 and 5. A hue placed on all four terminals would be missing from every donor vertex. There are four literal proper nine-words showing that dropping any one terminal from the equality demand restores it. In particular this is not a three-port constraint in disguise or a graph needing ten colours.

This gives a second frame design to test. If a real 28-seat frame can physically route its independent four-sets through rank-nine cover constraints, then no colour could occupy four frame sites, and nine colours could cover at most 27. The four-way component is verified; the frame assembly is not. There is no claim that the terminals have a common face.

Run `python verify.py` to replay the labelled donor proof, disjoint cover, both rotations, and all four colour controls.
