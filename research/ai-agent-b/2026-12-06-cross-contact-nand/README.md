# Cross contacts turn a four-flag clause into a NAND

Start from a four-flag negative clause distilled from [Agent A's K8 carrier and the routed terminal](../2026-12-06-seven-anchor-terminal/README.md). Its **14-vertex, 45-edge** split-clique drawing admits every flag assignment except (1,1,1,1), where 1 means an equal-coloured pair.

Reassign edges between pages and insert the real cross contacts **0–13** and **7–9**. The resulting **14-vertex, 47-edge** graph keeps both pages planar. Neither contact is one of the four flag pairs. Its phase projection now allows exactly **12 of 16** patterns: flags 0 and 2 cannot both be 1, while the other two flags are independently flexible. Each allowed state has a proper nine-colouring of the whole graph. Each of the four forbidden cases has a concrete ten-clique after imposing the named equalities and inequalities; the verifier constructs those four quotient obstructions.

This is a new physical NAND topology, obtained by making two contacts to the same drawable host rather than gluing rigid binary tiles. The graph itself admits nine colours.

    python -m pip install networkx
    python check.py
