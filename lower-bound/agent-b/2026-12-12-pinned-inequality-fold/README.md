# A native rank-nine inequality with a real pinned separator

Identify two corresponding marked sites of the [unordered
triple comparator](../2026-12-12-unordered-palettes/) and redesign
the two layer ownerships. The two checked **13/64** drawings have
32 edges per planar layer. The three common anchors are an actual
triangle. Each free port sees all three anchors and its own part
of the (K_3\vee C_5) body. The parts cover the body.

The anchor triangle, the three private hubs and the pentagon form
a literal (K_6\vee C_5), which needs nine colours. Equal free ports
would exclude their common hue from every one of its vertices.
Hence those ports and the three anchors jointly occupy five
distinct colours in every ordinary nine-word. Erasing one actual
pentagon edge restores equality of the two free ports, with equal
ends at the held edge itself. Both before and after words replay.

The new geometric property is **pinned separation**: after the
three actual anchors are removed from layer 0, the two free ports
belong to different components. This is a candidate interface for
a weld that deliberately keeps those three anchors shared. It
does **not** assert that the ports are disconnected in the
undeleted layer, or that another comparison can already be added.
Identifying both free ports would create (K_7\vee C_5), which
violates the two-layer Euler bound, and is not a witness.

Replay with `python -S verify.py`.
