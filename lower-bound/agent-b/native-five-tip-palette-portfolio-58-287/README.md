# A native five-tip palette obstruction, with no smaller reader cut

This construction has **58 vertices and 287 edges on two complete planar
layers** (161+126). Its old 49/220 plate was obtained by opening faces in
the earlier 49/252 drawn two-route control. The old plate still needs
nine colours; a literal 15-vertex, 69-edge subgraph suffices for the
independent rank check. The whole graph has a saved proper nine-colouring,
so this is a new construction mechanism, **not** a ten-colour witness.

The nine new readers induce a four-clique joined to five independent
tips. In a displayed proper old nine-colouring, each clique vertex sees
the same four old hues. Their common list is the five remaining hues C.
Each tip sees those four plus a different hue c of C, so its list is
C minus c. The clique uses four of the five hues. Whatever it omits,
the corresponding tip has no remaining hue. Subsequently:

* Removing any tip allows the clique to omit that tip's assigned hue.
* Removing any core reader leaves two available hues for every tip
  before that tip's own one-hue exclusion.

Thus **all nine readers are necessary** for this fixed-word obstruction.
In particular no individual K5 fails. This is different from merely
overlaying independent K5 cuts, as in the earlier 29/162 charts.

The geometry was constructed by exposing all nine reader labels on both
outerplanar pieces, deliberately widening two old faces without losing
rank nine, and joining the boundary walks so the required hues occur
at the actual reader contacts. Of the 41 crossing edges, each is in one
certified layer on its literal labels. Run `python -S replay.py` for both
rotations, the chromatic rank, the fixed-word failure, and the strict
minimality check. For a future ten-colour construction the remaining
challenge is to force this multicolour pattern, or cover the old words
with several related patterns, without destroying the two-layer drawing.
