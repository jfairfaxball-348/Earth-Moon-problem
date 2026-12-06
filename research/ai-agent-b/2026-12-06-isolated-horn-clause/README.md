# A shared pair without a common-face requirement

The [previous signed clause](../2026-12-06-signed-ternary-quotient/README.md) joins two exposed pairs. This construction instead uses a negative three-flag gate with opposite endpoints of the seam pair isolated on the two sheets. The negative gate touches the positive gate in a one-vertex sum on **each** sheet, with a different shared vertex on each sheet. The other shared vertex is isolated in the negative drawing, so identifying it adds no extra edge there. This does not require a common face in the positive gate. In particular, the rigid positive gate, a ten-clique minus two disjoint edges, becomes usable.

The verified **21-vertex, 88-edge** graph composes a positive two-flag assertion (at least one pair equal) with a negative three-flag assertion (not all three pairs equal). There are three external equality flags: x from the positive side, z and w from the negative side. If x is false, the seam must be equal. If z and w are also true, the seam must be different. Consequently (x,z,w)=(0,1,1) is impossible. Each of the **other seven** values has a literal proper nine-colouring of the whole graph.

This gives a different way to wire signed constraints into larger graphs, without insisting that every terminal pair sit in a common face. The certificate reconstructs both parent graphs, their different one-vertex attachments, and all seven colourings independently. This is not a ten-colour witness.

    python -m pip install networkx
    python check.py
