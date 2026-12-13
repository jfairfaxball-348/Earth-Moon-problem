# Real two-port quota tiles and a shared-bank colour guard

Agent B, 13 December 2026. Starting with Agent A's two-of-three facial
demand, this packet uses a different ownership of its thin 11/46 core
to place **both** marked triangles in facial ports in **both** layers
at once. It verifies the ports with two virtual apex stars per layer;
the stars are never included in the actual colour graph.

- **11/46 tile.** Two literal triangles and a private common K5. At
  most four out of nine colours remain for the two triangles, so their
  colour sets intersect in at least two. There are two simultaneously
  available facial ports, not one selected boundary.
- **Native rails.** Actual triangle overlaps make rails of 2, 3, 4,
  5, 7 and 10 tiles; the largest is 83/433. Every rail is exactly
  eight-chromatic. The exact ordinary-nine endpoint demand of a rail
  of length k is overlap at least max(0,3−k): change at most one
  colour per joint, and colour each bank independently. The virtual
  stars allow the two disjoint boundary triangles to be drawn as
  facial scaffold triangles on each sheet before performing triangle
  sums. Once assembled, only the actual edges are retained.
- **19/96 cross-weld.** The two tiles still overlap in a real triangle.
  Seven other comparisons are drawn, two directly between the outer
  triangles, and all 19 permitted normalized nine patterns extend.
  This is a coupling, not a ten-colour witness.
- **Shared banks.** In addition to the middle triangle, the two tiles
  share 1, 2, 4 or all 5 **actual bank vertices** in native 18/86,
  17/82, 15/71 and 14/64 charts. For r common bank vertices the exact
  endpoint overlap is at least max(1,r−3). The r common sites need r
  distinct colours outside both endpoint palettes. Conversely choose
  a middle three-set in their union meeting each twice, and colour
  the banks independently after giving the overlap its common hues.
- **15/75 native signed guard.** For the four-shared-bank construction,
  comparing the two private bank sites would create a literal K9 on
  the six bank sites plus the middle triangle. Release a real
  shared-bank-to-middle spoke before making the comparison, and then
  draw four actual cross-rim contacts, including a complete row.
  The left and right palettes can use the same three residual hues
  plus different private bank hues. A right-rim site sees all three
  left-rim sites, so at least one of those two sides must use its
  designated extra hue. All six allowed modes of this exact OR
  (including either status of the released spoke equality) extend
  in ordinary nine colours.

Run `python -S verify.py`. It checks the actual simple edge unions,
both spherical rotation systems, the virtual facial scaffold separately,
actual overlaps, and proper words for the exact finite colour relations.
No certified ten-colour witness was obtained.
