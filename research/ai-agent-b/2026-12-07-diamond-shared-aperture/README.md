# A shared aperture made from an alternative nine-colour donor

Replace a single edge of the six-cycle target with a different palette body: a joined \(K_5\) and two overlapping diamonds. The diamonds share the vertex opposite their other tips. Under three body colours those tips must agree with the shared vertex, but the tips are joined. The donor therefore needs nine colours, and two terminals together covering it cannot share a hue.

Four old clique labels are shared literally. After removing these four old labels, neither local page connects the two terminals. This applies to the alternative palette, not only the earlier joined pentagon donor. Ten shared edges are paid for once. The 59-vertex physical lift has 294 edges on pages 148 + 146. Assigning five old contacts to the opposite page then lets the two copies of one label be joined by a temporary edge on each page and contracted: 58 physical vertices with the same 294-edge image. The labelled target has 51 vertices, a proper ten-colouring, no nine-clique, and cannot be nine-coloured because restoring the forced difference would nine-colour its known exact-ten parent.

Both physical drawings have explicit proper nine-colourings. The 51-vertex target is only a quotient, not a certified biplanar witness.

Run `python check.py` from any directory with NetworkX installed. The replay independently checks both page rotations, the diamond edge set and shared-anchor property, both literal nine-colourings, the target's ten-colouring, and the extra real seam contraction.
