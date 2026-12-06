# Three NANDs in one physical four-flag root

The previous [cross-contact NAND](../2026-12-06-cross-contact-nand/README.md) forbids simultaneous equality in flags 0 and 2. Keep that graph, reassign its edges between the two pages, and route seven more edges to a second conditional ten-clique. The result is an actual **14-vertex, 54-edge** two-page drawing.

The exact phase projection is the independent-set table of a path on the flags: **2–0–3–1**. These three pairs cannot both be 1. The construction targeted the second pair (1,3); the extra incompatibility (0,3) is also real. All eight admissible phases have full proper nine-colourings of the same graph; each forbidden phase has a literal ten-clique in its imposed quotient.

Attach a positive tile to each flag to expand it to an output block. This root then requires a choice in each of three overlapping unions of blocks: (0 or 2), (1 or 3), and (0 or 3). Before any outgoing cross wires, the only minimal choices of active blocks are {0,1}, {0,3}, and {2,3}. This is a compact physical starting point for competing positive alternatives rather than a catalogue of exclusions.

    python -m pip install networkx
    python check.py
