# Agent B: native cores with an alternating four-cycle in every nine-colouring

Three real two-plane graphs on 17 vertices, with 86, 88 and 89 edges,
are supplied. Each still needs exactly nine colours. In **every**
proper ordinary nine-colouring there is a literal four-cycle using
only two colours. Labelled rotations, proper nine-words and explicit
lists of cycles covering all partitions are included.

The old bodies have independence at most two. Consequently a
nine-colouring on these 17 labels is eight nonedge pairs and one
singleton. Adding a real planar-layer contact kills any old matching
using that pair; it may also complete the four cross edges between
two other matched pairs, giving a literal alternating four-cycle.
For two matched pairs, any missing cross edges form a matching of
size at most two (otherwise there would have been an independent
triple). This made it possible to select physically drawable old
contacts rather than searching abstract layouts first. Each final pair
of layers was checked directly.

This is a constructive capstone for combining genuine Hall gates:
blocking the alternating pattern on every listed cycle would rule out
nine, **if** the whole assembly were biplanar. The list is not itself
a set of simultaneously available faces. Our
[12/48 native Hall gate](../sparse-K8-Hall-C4/README.md) is one possible
building block; its seating remains a separate mathematical question.
Run `python -S replay.py` to check the entire partition space and both
actual diagrams. No ten-colour witness is claimed.
