# Two isolated seams can share a vertex

A positive five-flag tile can be drawn as two cones over complementary outerplanar pages with opposite active apexes. In the supplied drawing **0–9** is pendant on its sheet. Removing that edge opens a second isolated seam, (0,9), that shares label 9 with the existing seam (8,9). On one sheet 9 is isolated; on the other, 0 and 8 are both isolated. The underlying **10-vertex, 39-edge** graph is a complete graph minus six pairs. Its nine-colouring phases are exactly the nonempty matchings of those six missing pairs; all 39 are explicit.

The [one-sided virtual distinction unit](../2026-12-06-unconditional-virtual-distinction/README.md) can now attach to one seam with its isolated terminal mapped to 9. It sets that equality flag false **without consuming the other isolated seam**. The result is a verified **21-vertex, 100-edge** positive five-flag clause, with all 31 allowed phases.

Attach a second copy at the other seam. Its terminals can be placed the same way even though the two copies share 9. The resulting **32-vertex, 161-edge** drawing has a positive clause on the four untouched flags, with all 15 nonzero phases realised. Neither denied seam was restored as a literal edge. The verifier reconstructs all attachments and whole colourings. These graphs admit nine colours.

    python -m pip install networkx
    python check.py
