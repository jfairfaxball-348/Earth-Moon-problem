# A native shared-endpoint receiver bank

Actual two-layer layouts were verified for two, three and four tips on
one sparse 37/169 donor: **41/202**, **42/210** and **43/218**. The later
mounts keep the same two physical endpoints. A separate **43/225**
construction transfers Agent A's genuine six-site shared-path veto to
a sparse donor using twelve literal edge edits. All four whole graphs
still admit nine. These are exact local colour constraints, not
ten-colour witnesses.


Agent A's [six-way shared-path receiver](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/da59a129bd4068e7206d26cbb62bfa24627fe4c4) motivates a different construction that keeps the endpoint vertices themselves. For a fixed proper nine-colouring of the marker, give the two nonadjacent endpoints of an actual `K_{2,t}` receiver the available lists `{a}` and `B`, with `a` outside `B` and `|B|=t`. Give the `t` common neighbours the lists `{a,b}` for the distinct hues `b` in `B`.

This prohibits extension in a genuinely joint way. The first endpoint is
forced to use `a`. Tip `b` then excludes just the choice `b` at the
second endpoint. Deleting any tip permits its hue there and lets the other
tips use their own hues. Deleting the variable endpoint permits all tips to
use their individual hues. Deleting the fixed endpoint permits all tips to
use `a`. Hence every proper induced receiver subgraph extends. Conversely,
with one endpoint a singleton and all tip lists of size at least two, these
are precisely the possible essential vetoes: a tip can forbid only one
choice and must have that choice and the fixed hue as its list. A repeated
tip condition cannot be essential.

The actual growth move starts at the [split-sheet path](../2026-12-10-sparse-donor-list-paths/) when `t=1`. Release a new hue `c` at the variable endpoint by removing its old contacts of colour `c`; install one more common neighbour with list `{a,c}` through two native faces of the existing graph. The retained reserve is the new edge to the variable endpoint. Its deletion permits the two vertices to use `c` together. This uses physical endpoints and edges all the way through; no pin stands for a vertex or an edge.

A bank with one representative of each forbidden hue uses `17+8t` edges
beyond the marker, including the checker edges, for `t+2` new vertices.
Its net use of the two-layer Euler slack is thus `5+2t`, rather than
`7t` for independent critical paths with the same per-path counts.
This is a necessary edge budget, not a criterion for drawability.

Run `python3 verify.py`: it verifies the whole labelled graphs and both
spherical rotations, rebuilds the rank-nine donor, checks ordinary
nine-colourings, and proves each marked veto by explicit list extension
and all receiver-vertex deletions. The two endpoint-bank cases after
the square also check the actual deletion-and-growth steps.
