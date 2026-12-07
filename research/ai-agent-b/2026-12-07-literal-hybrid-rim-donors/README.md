# Two planar layers for the hybrid donor itself

The hybrid shared body from [the adjacent-rim checkpoint](../2026-12-07-adjacent-rim-clones/README.md) is now drawn on exactly its **13 labels**, with **33 and 32 edges** on its two disjoint planar layers. There are no split vertices in this body. These are six labelled drawings of the same graph, not six nonisomorphic graphs.

The two nine-colour subgraphs each consist of a six-clique joined to a pentagon. They share a copy of the nine-clique minus its missing edge. The middle label of the first shared rim path becomes a clique label in the second donor, and vice versa. The replay checks the complete edge union, both rotations, and an explicit proper nine-colouring. Since either donor requires nine, the body is exactly nine-chromatic.

The construction used a triangular completion on the 32-edge side, then removed its single temporary edge. Different placements use different edges on the same labels. Keeping these actual faces, rather than only a colouring or quotient of the donor, gives a starting point for placing the two guards and their indirectly guarded centres.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-literal-hybrid-rim-donors/check.py

This certifies the **donor**, not a ten-colour Earth–Moon witness or either of the full guarded targets.
