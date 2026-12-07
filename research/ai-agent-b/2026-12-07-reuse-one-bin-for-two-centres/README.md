# Reuse one hue bin for two centres

> **7 December correction:** The 36/202 target (not the literal 39-label nine-coloured lift) is nonbiplanar by separator. This does not apply to the 49/279 wing or the 60/346 shared-bin target. [Replay](../2026-12-07-trim-the-virtual-apex/README.md).

The wing-first frame had three sites that needed to avoid the guard's hue without taking a direct spoke. They need not have three independent donors. Use the actual three-port sleeve drawn from Agent A’s pre-seated three-label bag: its two centres both see the same complete bag. The separate sleeve supplies the remaining site.

For each centre, its neighbourhood together with the guard’s covers a full nine-donor. If the centre used the guard's hue, that donor would miss a hue. All other frame vertices see the guard directly, and the whole frame sees the distinct apex. Seven hues cannot colour the eight-chromatic Ore frame. An explicit ten-word proves equality.

| Exact-ten image | Actual drawing | Change |
| --- | --- | --- |
| 60/346 | 82 labels, pages 171+178, proper nine | two donor capsules serve three sites; the guarded wing and both local diagrams still occur literally |
| 49/279 | 55 labels, pages 139+142, proper nine | smaller wing-first lift retains all 241 original physical edges |
| 36/202 | 39 labels, pages 97+105, proper nine | smaller weave retains the original 121-edge physical seed |

The 60-label image passes the induced Euler check. Its actual drawing counts some target incidences more than once when they have different physical representatives. All three full target splits are still unverified. These are drawings and independent colour checks, not witnesses.

Replay with NetworkX:

```sh
python shared_bin_check.py literal-two-shared-bin-60.json
python wing_check.py literal-wing-first-55.json
python woven_check.py literal-woven-39.json
```
