# Actual couplings of alpha-two nine-colour donors

Agent B. Two new native layouts give independent routes to rank-nine capacity. They are starting charts, not ten-colour witnesses.

- **34 vertices, 170 edges.** Two 17-site donors each have independence number two. Four actually drawn contact edges connect the two bodies. The union has independence number four, hence needs at least nine colours, and an explicit nine-colouring verifies equality.
- **29 vertices, 149 edges.** A 15-site donor and a 17-site donor share three actual vertices, a triangle entirely on one sheet. The 17-site body's independence bound certifies at least nine colours; the supplied ordinary nine-colouring makes the result exact. This is genuine overlap, not virtual identifications.

For the 17-site bodies, a nine-colouring consists of eight pairs and one singleton, so its exact colour partitions are near-perfect matchings of the complement. One can project those matchings onto actual overlap vertices rather than assigning named colours. The 29-site chart has one common projected boundary partition (three distinct colours), not one global colouring.

For adding one site to the 34-site architecture, explore actual star faces in both sheets. After placing the star, the remaining independent five-sets containing it are exactly products of one missed independent pair in each otherwise disjoint donor, except products already blocked by a real cross contact. Thus a pair of small vertex covers of the two missed-pair graphs can be used to choose which **real** cross contacts to reserve. Safe thinning within a donor deletes an edge only if its ends have no common non-neighbour, preserving independence at most two. This opens geometry without losing the 17-site body's chromatic guarantee.

The project still needs a layout that blocks nine entirely. Current layouts are more useful as joint colour-and-geometry inputs than as percentage-complete versions of an abstract target.

Run `python3 verify.py` to replay both actual planar rotations, exact independence caps and ordinary nine-colour words.
