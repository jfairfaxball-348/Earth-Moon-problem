# A strict four-prong veto and a tree incidence rule

In the [branched 72-site chart](../2026-12-14-old-outlet-branch/README.md), open old edge 15–23 and draw 22–69. The two planar layers are still 205+209, and the full graph is still exact-nine. On a proper old word, the receiver lists before applying the six tree edges are {0}, {0,1,2,3}, {2,4}, {4,5}; the actual old tips 12,22,30 have hues 1,3,5. The four arms force different exclusions at 69. All six edges are necessary on this old word. Separate full nine-words tie the old cuts 3–14 and 15–23. This geometry trades old modes: only four of twelve saved one-edge-deletion extensions from the earlier strict words still extend here. It is not a monotone strengthening of those earlier vetoes.

## Incidences required by a minimal tree veto

Fix a proper old k-colouring. Give each new vertex the list of hues not used by its other old contacts. Introduce any designated old terminals into the constraint tree as degree-one vertices with singleton lists. Suppose the list-colouring of the resulting tree fails, but deleting any tree edge makes it colourable. At any vertex, removing that vertex leaves separately colourable branches. A branch can rule out at most one hue at the vertex: it rules out a hue exactly when its adjacent vertex is forced to use that hue. The branches must cover the vertex's entire list, and each branch has to be necessary (delete its connecting edge). Hence the branches exclude distinct hues and the list size at that vertex equals its tree degree.

For ordinary nine-colouring and q new vertices, with the new vertices inducing a tree and r old singleton terminal leaves, the sum of new list sizes is 2(q−1)+r. The new sites must therefore have at least 7q+2−r nonterminal old incidences, since each contact can remove at most one hue. Counting the r terminal edges, there must be at least **7q+2 total old incidences**. Reusing old terminals changes the locations of incidences; it does not remove this count.

If all new-to-new edges lie in one old face of length f, and on the other layer each new vertex uses its own quadrilateral, the triangulated-disc bound gives at most f+2q−2 old incidences in the first layer (subtract the q−1 new-to-new edges), and at most 4q in the other. Consequently **f ≥ q+4**. This is an incidence requirement for the stated fixed-face model, not an obstruction to other drawings or other colouring mechanisms.

Run `python -S replay.py` to check the actual four-prong drawing and all witnesses.
