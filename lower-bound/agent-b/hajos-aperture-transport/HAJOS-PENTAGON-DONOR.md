# A native K8-free nine-critical Hajós pentagon donor

The full sixth-guard remount in [A #1463](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1463), exact head `0fb35126019204214c88312c22d9627d679051cf`, provided the eleven-site K6 joined to C5 drawing. The parent subpages are extracted in this packet so replay does not depend on the state of A's branch.

Remove guard edge (39,40) and move (37,40) from page 0 to page 1. Take two such charts sharing only the guard triangle (40,41,42). Add the literal bridge between the two copies of 39 on page 1. Independently regenerated and verified rotations give **19 vertices, 96 edges, [47+49]**, hence **6 units of Euler slack**. The bridge is a real edge, not a virtual requirement.

The common guards 41 and 42 are adjacent and each sees all remaining sites. Removing them leaves a Hajós join of two copies of K4 joined to C5, using the guard edge 39–40 in both factors. Each ungapped factor needs 7 colours. In a putative 6-colouring of the joined body, the endpoints of each deleted guard edge must therefore share a hue. Both ends of the retained bridge would get the common hinge hue, impossible. Adding back the two universal guards raises the lower bound to nine. The full explicit nine-colouring proves equality. Each gapped factor had its K4 reduced to clique number 3, so each gapped five-rim body has clique number 5; any clique using both private parts can use only the two bridge ends and common universal guards (the hinge misses both ends). Thus the full graph has clique number 7, also checked by enumeration.

The literal 8-colouring after **each of 96 single-edge deletions** proves nine-criticality: the minimum degree is positive, so every proper subgraph is contained in a single-edge deletion. A 23-word menu gives both coincidence and separation on **all 75 nonedges**. In particular no single chord can raise its chromatic number and no nonedge is a forced equality proxy. The saved geometry plus one computed rotation pair for each legal single-page transfer gave 13 charts, only one two-face row of size at least nine, with a literal word using fewer than nine hues on it. This aperture observation is sampled. The two-page split, criticality and all-nonedge statements are exact. It is a useful donor, not a ten-colour candidate.

```
python replay-hajos-pentagon-donor.py a-remount-core-pages.json hajos-pentagon-donor.json
```
