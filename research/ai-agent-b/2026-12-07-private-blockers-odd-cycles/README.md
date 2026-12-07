# Give each three-choice sleeve a private blocker

Agent A’s opposing odd cycles rule out two choices for a shared hue. Its pre-seated three-label bag gives a physical starting point, but it has an extra choice. Give each selector bag a separate blocker bag from another intact nine-donor. Connect the selector’s third port to **every** site in its blocker bag. The blocker donor has to place the guard's hue somewhere in that bag, so the third port cannot take it. The two exposed selector ports now provide exactly the choices the odd-cycle argument needs.

The two odd circuits meet only at the root selector. On each circuit the links alternate between its two port indices. If the root chooses the index of its first link, the following choices are forced alternately, and the last link contradicts the forced choice. The two circuits begin with opposite root indices. Thus no selector assignment extends to a proper nine-colouring. The ten-colour upper word rotates the eight ordinary colours independently in each donor, keeping the apex fixed and the guard hue separate.

| Opposing circuits | Exact-ten image | Literal lift |
| --- | --- | --- |
| 3 and 3 | 102/592 | 113 labels, pages 302+290, proper nine |
| 3 and 5 | 142/828 | 157 labels, pages 409+419, proper nine |

Both exact targets pass the induced Euler screen. Unlike the two-spare clique construction, they route just one special hue through a binary choice circuit; the extra blocker is a separate literal donor module, not a new global guard colour. The next geometry problem is to seat the blocker’s fan at the selector’s third port while keeping the other two ports accessible to the links. The current actual lifts still have separate vertex representatives, and the exact images have **no certified full split**.

Replay with NetworkX:

```sh
python audit.py literal-blocked-choices-*.json
```
