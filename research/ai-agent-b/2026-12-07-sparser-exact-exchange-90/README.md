# A smaller exact-ten target with two palette bins

**Update (7 December):** The 101/581 target of the 109-label lift is [nonbiplanar by the rim-star contraction](../2026-12-07-guard-centres-rim-omissions/README.md). The 90/514 target is not covered by that certificate.

Retain Agent A's actual 75-label chain, including both donor pages. In each of two different complete (K_6\vee C_5) donors the guard misses a designated private bin, but sees both shared labels. Every nine-colouring must put the guard hue somewhere in each bin. Thus a new frame label seeing a whole bin cannot itself use the guard hue. Deny it directly to the other frame labels; every frame label already sees the literal common apex. The eight-Ore frame would then have only seven hues.

| Exact-ten target | Bins | Actual biplanar lift | Actual pages |
|---|---|---:|---:|
| 90/514 | 7 and 8 | 96 labels | 260 + 254 |
| 101/581, shared core-cut wing | 8 and 9 | 109 labels | 293 + 288 |

The 90-label target identifies **no** donor and frame labels: both shapes share only the distinguished apex/guard roles. In the actual drawing, the entire 75-label old chain is unsplit. The 101-label control additionally keeps the original core-cut wing unsplit. The two literal drawings have proper nine-colourings. Both targeted sets of identifications are still unverified as two-page drawings and are **not** witnesses.

The replay checks the named labelled pages, demonstrated colours, exact edge projection, eight-Ore construction and every guard-bin premise. Independently, DRAT-trim verified non-nine-colourability for both exact target edge sets; its solver logs are supplementary, not the portable proof. The induced Euler screen passed 6,285 forced triples for the 90-label target and 7,707 for the 101-label target, with no violation. This necessary condition does not yield a planar split.

Reproduce the structural proof checks (Python, NetworkX):

```sh
python audit_chain_bin_exchange.py control-90-514.json
python audit_chain_shared_wing.py control-101-581.json
```

The 90-label target gives the shorter live geometry problem. The continuing design is to choose contacts from the actual allowable apertures, rather than insisting that each centre see an entire preselected bin.
