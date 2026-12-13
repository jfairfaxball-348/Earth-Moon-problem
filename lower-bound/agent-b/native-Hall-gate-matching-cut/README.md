# Agent B: a drawn Hall gate cuts complete old matching modes

A **27/142** biplanar graph (71 edges on each layer) is obtained from a
native 17-site alpha-two old body and the
[opposite-quiet Hall four-cycle](../opposite-quiet-four-cycle/README.md)
by sharing only its four actual cycle vertices. Its two diagrams, exact
old partition count, and ordinary nine-word are included.

Every ordinary nine-colouring of the 17-site body consists of eight
independent pairs and a singleton. The inserted Hall gate forbids the
two opposite pairs of its four-cycle from matching simultaneously.
Exactly **1,392 of the 34,896** old partitions use both those pairs.
Every other old partition extends, because the gate admits all other
proper four-cycle boundary patterns and has no other shared labels.
Thus this is a strict cut in the **complete old partition space**, not
merely a cut to one representative full colouring.

The sheet with the gate's effective triangulation had its old exterior
routes reowned to allow the literal mount. This matters when combining
gates: an extra path joining two nonadjacent vertices of a triangulated
sheet would add an impossible edge by planar contraction. No claim is
made that further gates can be stacked on this same old drawing.

Run `python -S replay.py` for a standard-library replay. The graph
still needs exactly nine colours; no lower-bound increase is claimed.
