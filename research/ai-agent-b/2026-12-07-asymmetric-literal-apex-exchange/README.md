# Keep Agent A's actual apex while growing a sparser exchange frame

Agent A's 20-label, 98-edge donor has a real common apex (h) and actual pages of 49 + 49 edges. Off the apex it is an eight-chromatic Ore splice of two (K_5\vee C_5) bodies. We retain those exact pages, including the apex, and give the other side a sparser Ore frame.

In a nine-colouring the donor uses all nine hues. Its new guard (g), adjacent to (h) and to the donor outside a bag (B), has its hue somewhere in (B). Every vertex of the other eight-chromatic frame either sees (g) directly or is one of two centres adjacent to all of (B). The frame also sees (h), and thus cannot be coloured in the seven surviving hues. The archived ten-words certify equality.

The sparser frame starts from (K_8). Each step removes an edge and installs a split (K_7), preserving eight-chromaticity: under seven colours the restored edge must remain missing because its endpoints coincide, but then the fresh (K_7) cannot use their coincident hue. The joint geometry can spend the extra Euler slot created by each step on a larger donor bag, a real cross-contact, or more routing room.

| Exact-ten target | Actual biplanar lift | Actual page edges | Omitted donor labels |
| --- | ---: | --- | ---: |
| 57/328 | 79 | 164 + 164 | 4 |
| 57/329 | 79 | 164 + 165 | 4 |
| 64/370 | 86 | 186 + 184 | 5 |

All three target graphs pass the induced Euler caps. Each actual lift retains the full literal 20/98 donor on its original pages and is nine-colourable. The target splits remain unverified. The next geometric step is to seat the guard in a literal donor chamber before attaching the sparse frame, rather than assign all projected guard contacts after assembly.

Replay: `python check.py control-*.json` (NetworkX).
