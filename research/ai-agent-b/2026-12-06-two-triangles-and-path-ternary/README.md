# Couple two triangles and a sparse path on one board

The [two-piece triangle–path board](../2026-12-06-wire-triangle-essential-links/README.md) supplies the starting graph. Redraw its page pockets to couple the donor triangle `61,63,66`, the cross-bank triangle `81,86,90`, and the path `95–99`. The result has **100 labels and 560 edges**, minimum degree nine, two planar pages, and a literal whole-board nine-colouring.

On two distinct previously proper whole-board exteriors, **each pair** of pieces can be coloured together with that same exterior frozen, but the three pieces cannot all be coloured together. The standalone list domains have sizes 1, 7, 108 in the first exterior and 3, 6, 36 in the second. The verifier directly enumerates those finite compatibility relations and checks the three explicit pair witnesses in each case. It also checks two full-colouring ablations of pair-link blocks per exterior; we do not claim every such block is necessary.

This is a physical three-piece constraint, not a proof of failure for all exterior colourings.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-two-triangles-and-path-ternary/verify.py
```
