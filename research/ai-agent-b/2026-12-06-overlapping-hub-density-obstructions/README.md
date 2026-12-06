# Four overlapping-hub leads have literal density obstructions

Unlike the adjacent-hub search, these templates permit the hub
palettes to overlap. The two hubs are either nonadjacent or joined
through a threaded path. Marginal spoke overlaps constrain how
many colours each rim bank uses from each hub palette.

For a fixed hub overlap t, the available region sizes are
t, h−t, g−t, and 9−h−g+t. Each rim bank splits its demand
among those four disjoint regions. The two spoke intervals bound
its sums over the appropriate pairs of regions. Each region is
then an exact weighted cycle problem, with adjacent disjointness
and, on an odd rim, its own total capacity bound. The shaft, when
present, restricts t by the same path recurrence. Because every
palette pair of fixed sizes and intersection is equivalent up to
renaming colours, these conditions are jointly sufficient as well
as necessary. The verifier reconstructs the graph and enumerates
all these possibilities independently.

Four minimized leads really require ten colours, and their
single-hub subgraphs are nine-colourable. Each nevertheless
contains a literal triangle-free overfull subgraph:

| Lead | Vertices of obstruction | Edges | Two-page cap |
|---|---:|---:|---:|
| 28 vertices / 150 edges | 20 | 73 | 72 |
| 31 / 157 | 28 | 105 | 104 |
| 37 / 205 | 37 | 141 | 140 |
| 42 / 220 | 35 | 134 | 132 |

For the first three, the within-bank edges of the obstruction
form forests. The [forest-transfer argument](../2026-12-06-adjacent-hub-three-density-obstructions/README.md)
therefore excludes every full-join substitution of the prescribed
chromatic bank weights for these three templates. The archived
42-vertex obstruction is not a forest within every bank, so no
extension to arbitrary replacements is claimed for it.

Run `python verify.py` with the standard library. No candidate is
a two-page witness.
