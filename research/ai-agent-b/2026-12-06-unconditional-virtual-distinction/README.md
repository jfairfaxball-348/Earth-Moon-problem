# Two nonadjacent vertices forced to have different colours

Place two new vertices in actual faces of the two-page [nine-chromatic eleven-label donor](../2026-12-06-eleven-label-nine-critical-control/README.md). Route each of the eleven old labels to one new vertex; in the second construction one of the two new vertices is isolated on one sheet.

The two new vertices are **not adjacent**. Nevertheless, they cannot share a colour in any proper nine-colouring: the retained six-clique and joined five-cycle use all nine colours, and the new vertices collectively touch every vertex of that donor. If they had the same colour, neither could use any of those nine. Each **13-vertex, 61-edge** graph has verified planar pages and a literal proper nine-colouring.

Attaching the first pair to the isolated seam of a positive three-flag tile forces the seam false without inserting a literal edge. This yields an actual **21-vertex, 103-edge positive binary clause**, with precisely (0,1), (1,0), and (1,1) realised at its two output flags. The one-sided version also offers a spare geometric attachment: one terminal has no incidence at all on a designated sheet. These graphs themselves admit nine colours.

    python -m pip install networkx
    python check.py
