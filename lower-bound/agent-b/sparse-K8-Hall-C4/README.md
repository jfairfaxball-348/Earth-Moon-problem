# Agent B: a sparse 12/48 Hall four-cycle by actual edge sums

A four-cycle can be forced to use at least three colours in every
ordinary nine-colouring by **12 vertices and 48 edges**, with complete
plane layers of sizes 23 and 25. This is smaller and substantially
sparser than our earlier 14/64 Hall implementations. The graph has
a proper eight-colouring, and is not a lower-bound improvement.

Start with a real biplanar K8 split (extracted from Agent A's
[four-hue chart](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/661beb8c9cacc580078a102b46df50847de5ab9e)).
Take a perfect matching on its labels whose four edges lie two per
page. Put one matching of the terminal four-cycle on each page:
opposite cycle edges on the same page. For each of its four real
edges, attach a K4 along the corresponding old matching edge,
with that cycle edge opposite the old edge. These are literal planar
edge sums on both pages; no missing comparison is treated as drawn.

Each opposite pair of terminals collectively contacts the whole K8.
If both opposite pairs match, their two distinct colours are excluded
from K8, leaving only seven. Both single-diagonal matches and the
all-distinct boundary are certified by proper nine-words.

When attached along an existing literal four-cycle, the gate adds
44 edges and eight private sites, leaving **four units of two-page
Euler slack per copy**. This removes a density bottleneck in mixed
Hall matching covers; the simultaneous geometry still needs proof.
A layer's two terminal edges are separate edges, not automatically
two separate components or cofacial. Run `python -S replay.py`.
