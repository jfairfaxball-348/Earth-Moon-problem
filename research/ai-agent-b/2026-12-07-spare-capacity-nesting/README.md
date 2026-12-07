# Two nested drawings with spare capacity, and a larger guard ring

The lighter palette in [Save capacity in the palette](../2026-12-07-spare-capacity-star/README.md) now has two literal nested descendants. Because the lighter six-cycle host saves three contacts, the nested targets no longer require the two-triangulation geometry already refuted for the saturated 50/288 target.

| Construction | Actual drawing | Verified pages | Exact-ten quotient |
|---|---:|---:|---:|
| Nested star, five shared anchors | 58 / 280 | 138 + 142 | 49 / 280 |
| Nested star, four shared anchors | 59 / 285 | 142 + 143 | 50 / 285 |
| Thin, seven-donor guard ring | 103 / 507 | 255 + 252 | 87 / 507 |

All three actual drawings have proper nine-colourings. The exact-ten quotients do not have certified planar splits.

The new nested targets have **two and three spare edges** respectively, rather than both pages forced to be triangulations. Their local centres and leaves still lie on opposite donor sheets before the old shared blocks are attached. Every labelled quotient edge is preserved.

The larger [residual-hue relay](../2026-12-07-residual-hue-rings/README.md) uses seven donors and just seven literal inter-donor guard edges. The first donor's sole allowed slot forces alternate rows around the cycle, until the closing link would give two adjacent guards the same hue. These are distinct, physically constructed candidates at different orders, not larger caps on the old blocked drawing.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-spare-capacity-nesting/check.py
```

The checker reconstructs both lighter nested quotients and the seven-donor guard relay, checks the actual page rotations, the exact edge images, and the literal upper colourings.
