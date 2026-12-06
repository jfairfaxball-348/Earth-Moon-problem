# An exact-ten target forbidding every corner of a three-flag cube

Use three disjoint equality pairs and identify them across eight labelled modules. Each module forbids a different binary assignment of the three flags:

- The positive and negative ternary clauses exclude the constant assignments.
- Three orientations of the [mirrored positive mixed clause](../2026-12-06-two-interface-signed-hosts/README.md) exclude the assignments with one 1.
- Three orientations of the [isolated-seam Horn clause](../2026-12-06-isolated-horn-clause/README.md) exclude the assignments with two 1s.

The graph therefore cannot be properly coloured in nine colours, irrespective of its geometry. The **104-vertex, 594-edge** target has a checked ten-colouring and no nine-clique. This is a different constructive source from the odd-ring alternation.

The bundle also contains a verified **129-vertex, 610-edge** two-page lift with a proper nine-colouring. It starts with each component separately drawable, then makes as many safe label identifications as the traced run found. Its quotient map retains every target edge; some edges in the physical lift coalesce to the same target edge. There are still 22 distinct physical flags where the target has three. The target is **not** claimed biplanar.

    python -m pip install networkx
    python check.py
