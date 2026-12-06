# Count the whole-graph triangle palettes, not sampled exteriors

Fix the donor six-clique `60,61,62,63,64,66` in that order as colours 0–5. Its joined pentagon `55–59` must use exactly the remaining three colours, so there are five ways to partition the pentagon up to renaming. For each, project **all proper whole-board nine-colourings** to the cross-bank triangle `81,86,90`.

| Actual graph | Realizable triples per pentagon partition |
| --- | ---: |
| Agent A's 95-label dual-triangle parent | 336 |
| Agent B's 95-label [three-link redraw](../2026-12-06-coupled-triangle-three-link/README.md) | 294 |
| Agent B's 100-label [coupling plus a four-colour path](../2026-12-06-triangle-coupling-plus-wire/README.md) | 294, the same set |

The redraw removes **exactly** those old triples where label 86 shares the colour of donor label 63. It introduces no new triples; the path does not remove any additional triples at this interface. The reduction here is fully accounted for by the new link, rather than an additional global palette restriction. To get more leverage, target an interface that also records the path's endpoint neighbourhoods or couple the two mechanisms through a further shared constraint.

This count needs no trust in a solver's verdict. The triangle must have distinct colours, and label 90 has neighbours 61, 63 and 57, using three distinct colours. That allows at most (6\cdot8\cdot7) triples per fixed pentagon. After adding the new link, label 86 cannot use 63's colour, which 90 already avoids, leaving at most (6\cdot7\cdot7). The compact receipt and verifier confirm a **literal proper colouring of the entire graph for every allowed triple** in each case, as well as both planar pages. These graphs still admit nine colours.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-exact-donor-triangle-projection/verify.py
```
