# One shared donor supplies two virtual edges

The [split donor](../2026-12-06-unconditional-virtual-distinction/README.md) has two nonadjacent terminals that must be differently coloured. Add a third terminal through real face openings, so it and the centre also collectively touch every vertex of the same nine-colour donor. One actual edge joins the two leaves. Thus the **14-vertex, 67-edge** graph forces three different colours on its three terminals, using two implied differences from a single shared donor and one real edge.

The [overlapping positive core](../2026-12-06-overlapping-isolated-seams/README.md) has two seams meeting at label 9 and an actual edge 0–8. Place the centre at 9 and the leaves at 0 and 8. On one sheet the components join along the existing edge 0–8 (9 was isolated in the core); on the other they join only at 9 (0 and 8 were isolated there). Both virtual differences deny the seam equalities. The other four flags still form a positive clause, with all fifteen allowed phases witnessed by full proper nine-colourings.

This uses **21 vertices and 105 edges**, versus 32 vertices and 161 edges for the earlier construction with two separate virtual-edge donors. The implication and planar pages replay independently. Neither graph is a ten-colour witness.

    python -m pip install networkx
    python check.py
