# Build around a shared donor edge, not a forest separator

**Physical construction:** 35 vertices, 177 edges, planar layers of 87 and 90, and proper nine-colourings. **Chromatic target:** 32 vertices and 177 edges, exactly ten colours and maximum clique eight. The quotient is **proved non-biplanar** by the [forced-disk argument and crossed-hinge successor](../2026-12-07-crossed-guard-hinges/disk-argument.md). Its physical lift stays valid.

The [single-rectangle drawing](../2026-12-07-shared-rectangle/README.md) remains a valid 23-vertex object. Its full 21-vertex quotient is now **proved non-biplanar**. Instead of retrying those two folds, the new construction replaces two *other* host edges by a virtual star from a second donor. The rectangle and star share a literal leaf edge. This avoids the precise separator obstruction below and identifies what the dense page must look like.

## Why the old target cannot be drawn

In a sphere triangulation the graph left after deleting a marked vertex set (S) cannot be disconnected if the subgraph on (S) is a forest. The complement of an embedded forest in the sphere is connected. In each triangle, renormalising barycentric coordinates on its unmarked vertices retracts the part outside the marked subcomplex onto the unmarked face. The maps agree on common faces. Consequently the graph on unmarked vertices is connected.

If a graph has a separating set (S) inducing a forest, neither planar layer can have (3n-6) edges: such a layer would be a triangulation, still have the same deletion cut, and have at most the same forest on (S). Hence a biplanar graph with that cut has at most (6n-14) edges. In the 21-vertex rectangle, the four host terminals separate the donor from six other host labels and induce only two disjoint edges. Its 113 edges exceed this bound of 112.

## A positively constrained replacement

In the new graph the host retains the rectangle ({0,1}	imes{2,3}) of virtual cross-edges. It also replaces two literal spokes from host vertex 9 to leaves 0 and 1 by a virtual star on a separate donor. The two donors are each (K_6ee C_5). On the first, the two sides of the rectangle see complementary guard sets, and on the second, the star centre and either leaf see complementary guard sets. An equal pair across any missing host edge would remove that hue from all vertices of the corresponding donor. All ten host labels must therefore differ in a proper nine-colouring, a contradiction. A proper ten-colouring is recorded.

The literal drawing preserves every target edge. Exactly three pairs remain split, **(2,10), (3,11), (9,34)**. All seven other equality patterns have proper whole-graph nine-colourings; all three equalities together would descend to a nine-colouring of the quotient.

For an eventual 32-vertex split, the two donor interfaces are still forest separators, so the edge counts must be **89+88**, not 90+87. The 89-edge sheet has exactly one edge to add to complete a triangulation. That edge must cross both interface cuts: adding one edge within either forest interface cannot create a cycle. Its endpoints must therefore lie in different donor blocks. An edge in a triangulation lies on two triangular faces, so these two endpoints need two common neighbours in the original target. They can only be the shared leaves. This rules out disjoint attachments at this density and selects the same-side shared leaf edge used here.

On the 89-edge sheet the combined interface still separates the joined donors from the other host vertices. Its only cycle is the triangle on the *other* rectangle pair and the star centre. The triangle must be drawn in that sheet. The two shared leaves lie on the donor side (each touches the completion edge's donor endpoints); the five remaining host labels lie on the other side. Thus the eight host labels outside the shared leaves form a triangulated disk bounded by that triangle, with **18 edges on the 89-edge sheet**. The ten edges from the shared leaves to the five host labels outside the triangle go on the other sheet. This supplies a specific planar construction target, rather than a larger unrestricted edge reassignment.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-shared-rectangle/check.py
python research/ai-agent-b/2026-12-07-overlapping-donor-aperture/check.py
```

The checks reconstruct the exact quotient, both planar rotations, the two donor masks, all literal colourings, the forest separators and the 30 possible donor-to-donor completion pairs in this drawing's quotient. These pairs are inputs for construction, not an exhaustive geometry claim.
