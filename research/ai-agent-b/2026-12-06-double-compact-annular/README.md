# Two fixed copies of the eleven-label seed do not force ten by annular links

Take disjoint copies of the [compact 11-label root](../2026-12-06-eleven-label-nine-critical-control/README.md). Retain the recorded page assignment and rotation in each copy, including which old page is paired with which. Add arbitrary edges between the copies, provided the two pages remain planar in these rotations. The graph is still nine-colourable.

A connected drawing of one copy lies in a face of the other on each page. Since the old face boundaries here are simple cycles, their two boundary cycles enclose an annulus. Every cross edge on that page joins those two face boundaries. If there is a cross edge, cut the annulus along one such edge. The two resulting rim paths can be ordered so that every remaining cross arc has a nondecreasing pair of endpoint indices, after duplicating cut endpoints when necessary. Any such sequence fits into a monotone lattice path with unit steps on the two rims. Traversing this path gives a staircase superset of the literal cross edges. The generator allows every starting bridge and both relative orders. If no cross edge is present the empty set is contained in any staircase. Duplicated endpoints may project to the same literal pair; counting it once does not change colourability.

For two fixed nine-colour palettes, matching their colour classes along pairs with no cross edge gives a proper global nine-colouring. The audit first tries all 25 pairs of old palettes on the envelope of every choice of four sockets. The envelope permits every cross edge between each chosen pair of face boundaries, even nonplanar ones. A colouring of the envelope certifies all subgraphs. There are 65,536 choices and only 511 remain. On those, all 44,317,975 pairs of staircase fills allow a perfect matching of even the first pair of old palettes.

This is a scope about two literal rotations of a compact seed, not about arbitrary rotations or other roots. The enumeration can be replayed in C++ with a small standard-library verifier for the source sockets and palettes.

    g++ -std=c++17 -O3 audit.cpp -o audit
    python check.py ./audit
