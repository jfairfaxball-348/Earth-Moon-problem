# Exchange the two forbidden hues through a single apex

This construction avoids the [disjoint nine-Ore donor obstruction](../2026-12-07-disjoint-ore-donor-geometry/README.md). It starts from two eight-chromatic Ore bodies: each replaces a missing edge of (K_8) with a split (K_7) window. An alleged seven-colouring makes the missing-edge endpoints equal; the fresh (K_7) then has only six available colours.

Give both bodies a common universal apex (h), and add a regulator (g) adjacent to (h). In a nine-colouring the donor body must use all eight colours other than (h)'s. If (g) sees the donor outside a bag (B), its hue necessarily occurs in (B). In the other body, (g) is adjacent to every vertex except two centres that see the entire bag. Consequently every vertex of that body avoids both (h) and (g), leaving only seven colours for an eight-chromatic body. Each archived ten-word certifies equality. Overlap between bodies is permitted: the label map stays injective on each original body and keeps both regulators separate.

| Exact-ten target | Internal shared body labels | Literal lift | Literal pages |
| --- | ---: | ---: | --- |
| 32/171 | 0 | 38 | 88 + 83 |
| 31/169 | 1 | 40 | 84 + 85 |
| 30/166 | 2 | 40 | 83 + 83 |

All three targets pass the induced Euler caps. All three literal lifts admit **eight** colours. None certifies a two-page drawing of the target. The two bodies already share an apex, and the smaller designs add one or two further real label overlaps. A useful intermediate target is a literal 16/70 single-apex Ore body; when a planar split is available, two copies can be joined physically at that apex before routing the second regulator. The bounded fixed-chart tests did not find that intermediate split.

Replay: `python check.py exchange control-*.json` (NetworkX).
