# A triangle and a path obstruct each other, rather than coexist

The earlier [100-label graph](../2026-12-06-triangle-coupling-plus-wire/README.md) has a four-hue path and a triangle obstruction on separate fixed exteriors. Its [whole-graph projection](../2026-12-06-exact-donor-triangle-projection/README.md) showed that the path did not reduce the triangle's coarse palette. This redraw instead runs **three actual links between the two pieces**.

The new drawing has 100 labels, 568 edges, minimum degree nine and both planar pages. For **28 previously proper whole-graph colourings** (14 distinct list interfaces up to colour renaming), the exterior is still properly coloured and each piece extends by itself, but the two cannot extend together. The entire new graph nevertheless has a proper nine-colouring.

## Why all three links matter in one actual exterior

The triangle `81,86,90` can take only `(5,2,4)` or `(5,4,2)`. The path's last role 99 is forced to 4, and its role 96 can take only 4 or 5. Thus:

- `90–99` forces the triangle to take `(5,4,2)`.
- `81–96` and `86–96` then forbid both possibilities at 96.

Each of the three link deletions restores a full colouring with the same exterior. Both planar pages, every reported proper parent exterior, all list domains and the ablation assignments are replayed directly. This is a new link obstruction, not a claim that all possible exteriors fail.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-wire-triangle-essential-links/verify.py
```
