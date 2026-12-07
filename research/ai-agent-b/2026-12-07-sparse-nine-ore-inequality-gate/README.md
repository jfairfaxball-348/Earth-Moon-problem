# Sparse nine-Ore inequality gate

This 27-label, 146-edge target has chromatic number 10, clique number 8 and four edges of room below the two-planar Euler bound. Its **38-vertex lift** has two explicitly planar layers and a proper nine-colouring. The target itself has no certified planar split. This is not an Earth–Moon witness.

The donor starts with K9 minus an edge and a disjoint K8. Split the eight spokes from that K8 between the endpoints of the missing edge. In an eight-colouring those endpoints would have the same colour, but every vertex of the fresh K8 sees one endpoint, so the fresh K8 would have only seven colours available. Thus the donor requires at least nine colours.

The two adjacent guards see every donor label outside a common bag. In any nine-colouring the donor uses all nine colours, so both guard colours occur in that bag. Each of two centres sees the whole bag; every other vertex of an eight-clique sees both guards directly. The eight-clique would therefore have only seven colours. The archived ten-colouring certifies the upper bound.

The split lift shows where the geometry still needs work: the edge images cover the target exactly, but some logical vertices use several physical representatives. The practical next step is to close those seams without changing the inequality gate. The spare Euler slots also allow a shared donor anchor instead of a brittle two-terminal interface.

Replay: `python check.py` (NetworkX).
