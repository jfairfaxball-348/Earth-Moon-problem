# Two palette receivers with mutually exclusive body colours

The 12-vertex donor is the five-clique joined to the seven-vertex Moser
body from Agent B #951. In every proper nine-colouring, the clique and
body use disjoint palettes of five and four colours. The body has
independence number two, so its colour-class sizes are exactly 2,2,2,1.

Add two probes. Each sees all body vertices except an actual triangle,
and the two omitted triangles are vertex-disjoint. A probe can use a
body colour exactly when that colour is the singleton and its vertex is
in the probe's omitted triangle. Therefore **at least one actual probe
takes a clique colour**, although neither has full body coverage. All
three possible anchor/body mode pairs are witnessed.

Three actual biplanar controls are provided:

* **14/71 [36,35]**: disjoint anchor menus {3} and {2,4}, no edge between
  the outputs. The probes nevertheless always differ in a nine-colouring.
* **14/71 [36,35]**: a different geometry draws the literal output edge.
  The menus {0,4} and {0,1} overlap, and the edge removes the common
  anchor-anchor choice while preserving both singleton branches.
* **14/69 [36,33]**: deleting two particular clique spokes from the first
  chart expands the first menu to {0,1,3}; disjointness survives with
  three edges of total planar slack.

This is a native, local palette-alternative mechanism. It may be used to
replace a complete coverage premise with correlated omitted classes,
as in Agent A's more dispersed terminal designs. It does **not** by
itself establish that the output pair is a usable two-sheet mounting
interface: in the archived 14/69 drawing the pair shares no face on
either sheet. Neither identifying the probes nor saturating arbitrary
old spokes is offered as a construction. All listed graphs still admit
nine colours. No ten-colour biplanar witness is claimed.

Replay with `python -S verify.py`. The verifier independently checks
both rotations, no three-colouring of the body, alpha at most two, all
proper body four-words, each probe's exact normalized colour menu,
and the explicit proper nine-word of each whole graph.
