# One physical host, two different interface types

Start with a negative clause made by splitting vertices of a ten-clique. Its equality flags cannot all be true. Reserve two distinct interfaces in the **same drawing**: one has opposite endpoints isolated on opposite sheets, and one has a common face for the pair on both sheets. Hang a rigid binary positive clause on the first interface and a ternary positive clause on the second. Attaching the first uses one-vertex sums and does not consume the second interface.

This builds four verified graphs on **31, 32, 33 and 34 vertices**, each with **130 edges**. In each exact projection there is just one forbidden outer pattern: all three exposed positive flags false and all remaining negative flags true. The positive sides would then require both seam flags to be true, and the negative split clique would identify back to a ten-clique. The bundle contains whole-graph nine-colourings for every other outer pattern, from **63** to **511** patterns per graph.

There is also a **mirrored construction**. Give the positive clause the isolated interface instead: draw the remaining eight labels on two outerplanar pages and cone one different terminal onto each page. This directly supplies opposite isolated seam endpoints. It attaches to the [binary NAND](../2026-12-06-physical-signed-flag-restrictions/README.md) without requiring the NAND's pair to have a common face. Three 20-vertex builds use 87, 86 and 85 edges, with 7, 15 and 31 complete outer patterns respectively.

None of these is a ten-colour witness. They demonstrate independent interface types and larger projected constraints, so new constructions need not rely on opening the same rigid two-terminal face repeatedly.

    python -m pip install networkx
    python check.py
