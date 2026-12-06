# A routed five-clique cap, with no common port

We extended the [mixed four-cap control](../2026-12-06-mixed-bank-palette-caps/README.md) to a literal **85-label graph with 249+247 disjoint planar edges**, minimum degree nine, and all four older caps still individually active. The fifth cap is different: its five new vertices form a clique, but **not one old vertex contacts all five**.

For the concrete old nine-colouring in [control.json](control.json), every one of the five new vertices sees the same five **colours** on its old neighbours. The neighbours themselves differ from row to row. That leaves at most four usable colours for a clique of five, so this actual old colouring cannot extend. All four earlier banks still have their own explicit separate-deletion rainbow certificates, now in the presence of the new five-clique. A proper nine-colouring of the full 85-label graph is also checked. **This is a construction control, not a ten-colour witness.**

The design separates a colour demand from the old vertex that supplies it. Give the bank's components different real disks on the opposite page, then route a representative of each forbidden colour to each role through either incident disk. This works even where no common set of five old ports can fit. More generally, a clique bank admits a palette precisely when the sets of colours available at its vertices have a system of distinct representatives. To rule out a palette it is enough that a subset of the bank sees a common set of forbidden colours large enough to violate this condition.

**Replay:** `python verify.py` with NetworkX independently checks all literal page edges and rotations, all five bank restrictions and a proper literal nine-colouring of the complete drawing.
