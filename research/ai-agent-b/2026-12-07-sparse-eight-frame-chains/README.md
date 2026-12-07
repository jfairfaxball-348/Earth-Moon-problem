# Build a sparse eight-colour frame without a seven-clique

Start from a clique on eight labels with two disjoint missing edges. Each missing pair opens an arm of [relay panels](../2026-12-07-literal-small-clique-relay-panels/README.md). If the input pair of a relay agrees in a seven-colouring, its fresh seven labels have only six colours, so the outgoing missing pair must agree. End each arm with a split vertex of the triple-bank pentagon. Equal terminals there would recover a seven-colouring of the fifteen-label frame, impossible because each independent set has at most two labels. Both original missing pairs are therefore forced different, so the root cannot use just seven colours.

The full frame has clique number at most six. Join it to two adjacent universal guards to demand ten colours, without creating a nine-clique. With k relays the joined target has 38+7k vertices and 219+41k edges before optional edges between the two terminal leaf interiors. Each added relay earns one Euler slot. The split leaf itself has 60 frame edges on 16 labels, more than the outerplanar two-layer cap of 58; any successful universal-guard drawing of this construction must mix the guards across the two pages.

| Exact-ten image | Actual proper-nine lift | Real cross-arm contacts |
| --- | --- | ---: |
| 73/426 | 106 labels, pages 213 + 213 | 2 |
| 80/466 | 116 labels, pages 235 + 231 | 1 |
| 87/508 | 129 labels, pages 251 + 257 | 2 |

Every archived image clears all induced Euler caps. The replay independently checks the entire colour argument, ten-colour upper word and both literal pages of the lift. It does not certify a two-layer split of a full image.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-sparse-eight-frame-chains/check.py
