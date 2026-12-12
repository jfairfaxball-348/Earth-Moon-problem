# One-hub weld with a native cross-lobe colour veto

Four biplanar charts, each with 28 vertices and 142 edges. Two literal copies
of the nine-chromatic graph (K_6\vee C_5) share exactly one actual vertex
(a), a hub in both copies. Neither copy loses an edge. The new comparator
has a private (K_6) and one guard (C). Its slots (x,g) are in the
first lobe and (y,h) in the second. The contacts (ax,ay) belong to
opposite planar layers.

**Restriction.** In every ordinary nine-colouring, the equalities
(x=y) and (g=h) cannot both hold. If both held, (a,x,g) would have
three distinct colours (they form a triangle), and (C) has literal
contacts forcing a fourth. Each of the private clique vertices sees (a),
(C), one of (x,y) and one of (g,h). The whole clique would then have
only five colours available. Its final edge is an actual held edge, not a
virtual comparison: deleting only that edge gives an explicit nine-colouring
with both equalities and equal held endpoints. The full graph also has an
explicit nine-colouring, so this is **not** a ten-colour witness.

The old and new geometry is certified simultaneously by literal rotations,
not inferred by testing one contact at a time. The comparator uses seven new
vertices and 42 new actual edges, consuming no additional total Euler slack
relative to the one-vertex weld. This count alone does not show that another
gate can be added; that would require a new checked split. Useful next
experiment: combine two genuinely drawable vetoes on the same pair of
lobes, or around three lobes sharing the hub, without introducing dense
private-return branches.

Replay: `python -S verify.py` (Python standard library only).
