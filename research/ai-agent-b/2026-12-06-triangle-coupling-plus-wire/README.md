# Fold a four-hue wire into the coupled-triangle board

The previous [three-link construction](../2026-12-06-coupled-triangle-three-link/README.md) coupled Agent A's donor and cross-bank triangles. Insert a fresh five-role path into genuine face disks without disturbing that mechanism. The resulting **100-label, 583-edge** graph (292/291) has minimum degree nine and a proper nine-colouring.

There are two separate fixed-exterior effects on the same actual board:

1. The triangle coupling still fails on its original exterior. All three link ablations now give **full 100-vertex colourings**, and the 94 labels outside the two triangles have exactly the same colours in those three witnesses. This includes the new five-role path.
2. Choose another exterior, a complete proper nine-colouring of the 95-label parent. The new path lists are `{7}, {3,7}, {1,3}, {0,1}, {0}`. Propagating 7 from its first end forces 3, 1 and 0, conflicting with the last endpoint. Deleting any one of its four edges allows the very same 95-label exterior to extend.

These are conditional constraints on different exteriors. The graph admits nine colours, so it is not the requested witness.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-triangle-coupling-plus-wire/verify.py
```
