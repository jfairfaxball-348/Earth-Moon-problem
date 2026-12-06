# Fixing an equality flag by a real operation on both planar layers

The [signed ternary construction](../2026-12-06-signed-ternary-quotient/README.md) can be simplified physically, not just as a Boolean formula. Reassign edges between the two layers, then either identify the endpoints of an equality flag with both layers kept planar, or draw a new edge to require them to be different.

| Operation | Resulting two-page graph | Exact forbidden values of the remaining flags |
| --- | --- | --- |
| Identify one pair in the negative three-flag gate | 12 vertices, 45 edges | (1,1): a binary NAND |
| Identify one of the negative-side pairs of the four-flag gate | 20 vertices, 87 edges | (0,0,1) |
| Draw the edge for one positive-side pair of the four-flag gate | 21 vertices, 88 edges | (0,1,1) |

A flag is 1 when the two named vertices share a colour. The forbidden values follow by restricting the two checked parent relations. Every other value in each row has a literal proper nine-colouring of the whole resulting graph. The cut-down NAND is particularly useful for future construction: the two negative flags now come from a single small drawable graph, not two conditional experiments. All graphs here admit nine colours.

    python -m pip install networkx
    python check.py
