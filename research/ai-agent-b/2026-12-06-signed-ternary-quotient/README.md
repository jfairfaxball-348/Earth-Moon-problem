# A drawable split-clique gate on three equality flags

Split three vertices of an abstract ten-clique into three labelled pairs. Keep the other seven vertices as a clique. Each split pair collectively touches every one of the seven old vertices; each pair of split pairs has at least one cross-edge. When all three pairs are identified, the resulting graph is literally a ten-clique. Accordingly, a nine-colouring of the split graph cannot give the same colour to the endpoints of all three pairs. This is an unconditioned colour implication, not a test with a fixed exterior colouring.

The checked **13-vertex, 45-edge** graph has two real planar layers. In its exact three-flag projection the only forbidden value is (equal, equal, equal). The other seven values are backed by distinct concrete proper nine-colourings.

The ports are intended to connect to a complementary tile: a ten-clique missing three disjoint edges. The three missing pairs there cannot all be differently coloured with nine colours. Each side has a real common-face opening for the pair used as the seam, on both pages. Joining those two pairs produces the checked **21-vertex, 87-edge** graph. The two remaining positive pairs cannot both be different while the two remaining negative pairs are both equal: the positive tile would require the shared pair to be equal, and the negative tile would require it to be different. The other **15** outer flag values all occur as literal full proper nine-colourings. Neither side by itself supplies that four-flag constraint. The forbidden joint value also has a separately checked external DRAT proof.

    python -m pip install networkx
    python check.py

The independent checker reconstructs the relevant graph or quotient and checks the proper colourings as well as both rotations. This is a construction component, not a ten-colour Earth–Moon witness.
