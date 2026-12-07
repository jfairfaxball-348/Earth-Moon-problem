# Repair every long bridge around the already drawn compact switch

Apply Agent A's edge-neutral repair, replacing the old donor spoke
(0,12) by (2,12), to each of the three long switches on our 70-label
frame. This particular frame already draws both original compact probe
labels and drops one Q-side guard contact in each long tile. All these
features survive the repair, and **every target edge now has at least
two common neighbours**. The four gaps are (0,1), (2,7), (4,8), (7,8).

The full repaired target has exactly ten colours on **70 labels and
405 edges**. Its full edge-bijective, properly nine-coloured lift has
**76 labels** and literal planar layers **205+200**. No full split on
the original labels is certified. In particular the geometry does not
yet remove the six long-switch probe copies.

Why the move preserves the donor: an eight-colouring of the Q wing
would make 0 and 2 equal. The repaired (2,12) spoke and true (2,14)
bridge then supply both missing incidences at vertex 0 of the other
wing's K9. This does not change the guard argument. The new upper word
is checked on the edge-neutral target itself, not inherited from the
old target. Run `python check.py` with NetworkX.
