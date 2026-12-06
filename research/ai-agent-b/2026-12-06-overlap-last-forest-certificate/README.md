# The last overlapping-hub lead also fails all full bank replacements

The 42-vertex, 220-edge template in the
[overlapping-hub checkpoint](../2026-12-06-overlapping-hub-density-obstructions/README.md)
has a stronger literal triangle-free subgraph: **157 edges on 37
vertices**, versus a two-page cap of 140. All within-bank edges of
this certificate form forests.

By the [forest-transfer proof](../2026-12-06-adjacent-hub-three-density-obstructions/README.md),
the obstruction survives any full-join replacement of the banks by
graphs of their prescribed chromatic numbers. Thus all four of the
overlapping-hub templates are now excluded even with arbitrary
nonclique banks. For the original 42-vertex graph, any geometric
repair must delete at least 17 of the displayed contacts, regardless
of how many edges it adds. No closure is claimed beyond that floor.

Run `python verify.py` to check the labels, density, triangle-free
property, and within-bank forests independently. The certificate was
found by restricting the [bank-type solver](../2026-12-06-triangle-free-bank-types/README.md)
to unsplit banks or splits with one singleton type. That restriction
is only a search method, not a claim that every forest-supported
obstruction has that form.
