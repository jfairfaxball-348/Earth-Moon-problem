# Four active palette caps with mixed bank sizes

The [76-label control](../2026-12-06-three-active-palette-caps/README.md) has three seven-port triangle caps. Here we installed a **six-port four-clique cap** without losing any of those three literal joins or the nine-chromatic donor. The resulting **80-label, 466-edge** graph has two independently checked planar pages, a full degree-nine core, and a checked proper nine-colouring. It is not a ten-colour witness.

Each of the four caps independently excludes an actual palette. For each cap in [control.json](control.json), delete its bank and keep every surviving edge, including all other caps. An explicit proper nine-colouring of that deletion displays every port in a different colour. This leaves only three colours for the new four-clique in the six-port case, and only two for the triangle in each seven-port case.

The new bank was placed by opening real disks, putting a star-shaped part of the four-clique on one page, and using separate opposite-page disks for the remaining bank components. The audited object is the resulting labelled graph, not a planarity assertion about a proposed contact pattern. The mixed sizes exclude different kinds of palette even when none of the ports themselves forms a clique.

**Replay:** `python verify.py` with NetworkX. Checks both labelled spherical rotations, all four complete bank joins, minimum degree nine, the surviving donor and all five explicit colourings.
