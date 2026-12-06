# The donor bank's two triangles can compete for the same spare hues

This [95-label drawing](control.json) uses the two triangles **within the existing six-clique of a Sulanke donor**, not two newly attached banks. It has disjoint planar pages, a full 9-core and a proper nine-colouring.

For each displayed proper colouring of the original graph, the new exterior is still proper after deleting the six-clique. The adjacent five-cycle supplies three colours. The new spokes remove at least one more common colour from all six roles. Either triangle separately can use three of the remaining colours, with explicit assignments for both. The full clique cannot be coloured simultaneously with at most five colours.

This is a conditional shared-palette obstruction using existing donor roles. It is not a ten-colour lower bound. **Replay:** `python verify.py` with NetworkX.
