# Give each shared contact one owner before gluing

The [multi-anchor contact](../2026-12-07-multi-anchor-contact/README.md) and [nested star](../2026-12-07-nested-anchor-star/README.md) use old clique edges and passive contacts that already exist in the parent. The new drawings remove duplicate appearances of those contacts **before** assembling the pieces. Each shared contact is assigned to the old or new piece, not both. A candidate graft is retained only after both labelled page unions pass planarity. This opens apertures without dropping a single edge from the intended quotient.

| Replaced contacts | Actual vertices / edges | Verified pages | Exact-ten quotient |
|---|---:|---:|---:|
| One | 58 / 294 | 147 + 147 | 52 / 294 |
| One | 57 / 291 | 147 + 144 | 51 / 291 |
| One | **56 / 287** | **143 + 144** | 50 / 287 |
| Two | **56 / 288** | 145 + 143 | 50 / 288 |
| Two | **70 / 347** | 176 + 171 | 60 / 347 |
| Two | 71 / 352 | 178 + 174 | 61 / 352 |

These are actual proper nine-colourable drawings. Their exact-ten quotients come from the same virtual contact proof, with every single quotient edge retained. None has a certified full two-page quotient. The **143+144** 56-vertex lift is already balanced at the page sizes its 50-vertex target would require, a useful input for the remaining folds. The 288-edge target would require **144+144**.

## Replay

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-07-shared-edge-ownership/check.py
```

The verifier reconstructs the overlap and confirms ownership is a disjoint partition of the shared edge image. It then checks every local terminal path meets an old anchor, every retained old obligation and new contact, both actual page rotations and both literal colourings.
