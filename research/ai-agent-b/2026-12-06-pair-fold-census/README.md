# Fixed-page single identifications of 34 recombined bases

We checked every nonadjacent vertex pair in these 34 literal two-page graphs. None of their single-pair identifications can both require ten colours and retain the inherited page placements.

For each nonadjacent pair, identify the higher label with the lower one and suppress duplicate edges within a page. The eliminated label is kept as an isolated bookkeeping vertex, which does not change chromatic number or planarity. If the same quotient edge occurs on both pages, it may be placed on either; all other edges keep their inherited page.

| Certificate | Labelled pair cases |
| --- | ---: |
| Explicit proper nine-colouring of the quotient union | 5,566 |
| A nonplanar subgraph using only unavoidable edges on one page | 20,163 |
| A shared edge that admits neither placement, with a literal obstruction on each page | 26 |
| **Total** | **25,755** |

This concerns only one identification in the supplied bases, with the fixed placement rule. It does not rule out switching other edges between pages, adding edges after identifying the pair, multiple identifications, or arbitrary two-page decompositions of the quotient.

**Replay:** Run **python verify.py** with NetworkX. It reconstructs the full nonedge list and every quotient, checks each colouring or nonplanar witness independently, and rejects any missing or unresolved case. The compressed evidence is split into three self-contained roster shards.
