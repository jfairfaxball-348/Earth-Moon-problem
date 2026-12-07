# Condense the four-centre drawings around the two regulators

Rebuild the [two owner windows](../2026-12-07-two-owners-in-each-window/README.md) with revised labelled frame and attachment choices, then draw and fold them. These are distinct exact-ten images of the same sizes as the first controls, not claims that each old labelled image was redrawn.

| Exact-ten image | Earlier actual size | New physical drawing | Verified planar pages |
| --- | ---: | ---: | ---: |
| 84 labels / 490 edges | 185 labels | 113 labels / 490 edges | 244 + 246 |
| 91 labels / 531 edges | 172 labels | 119 labels / 531 edges | 253 + 278 |

Every donor label already has just one literal appearance in both new drawings. The only repeated labels are the two regulators and three centres. Thus the remaining folds are concentrated at the window interfaces rather than throughout the donor and frame interiors. Both actual graphs still admit nine colours; the exact-ten targets still need a certified split.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-compact-four-centre-lifts/check.py
