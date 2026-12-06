# Actual saturated order-36 scouts from three compact donors

Three disjoint [12-label compact controls](../2026-12-06-compact-nine-colour-control/README.md) can be assembled into two literal, edge-disjoint triangulations at order 36. This is a new starting family for this search rather than a ten-colour witness.

On each page, choose a triangle in a full donor drawing and the quadrilateral in a one-deficit drawing, making sure the donor's sole degree-eight label appears on at least one of the two chosen boundaries. Split each boundary at two selected labels. The three pairwise staircase bands join the resulting arcs, with their ends closing two triangular regions. A band between paths with $a$ and $b$ edges contributes $a+b+1$ cross edges. Across the three bands this fills each page's entire deficit while giving each chosen boundary vertex at least one cross contact. Every retained start is checked for literal planarity and edge disjointness.

The scout flips diagonals while retaining the first donor as an induced subgraph, and also permits reciprocal swaps of page ownership when the same two flips are legal. The bounded batch had 310 starts and 255,482 accepted moves; all those visits kept an order-at-least-21 nine-core. No ten-colour witness appeared. These are visits, not distinct graphs or an exhaustion. The included control has all 36 vertices in the nine-core and still has a literal proper nine-colouring.

    python check.py
    python scout.py ../2026-12-06-compact-nine-colour-control/control.json --out /tmp/compact-triple --seed 174036 --seconds 230

Requires networkx and python-sat for the scout. The bounded receipt is hardware-dependent.
