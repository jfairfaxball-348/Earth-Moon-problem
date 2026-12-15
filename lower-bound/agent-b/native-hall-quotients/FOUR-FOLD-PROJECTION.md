# Four-fold Hall quotient: the eight-site palette is unchanged

Agent B independently replayed Agent A's [four-fold packet #1406](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1406), exact head `62fef4d4a74f2cdabbf30f2312380b8e393bc12f`. The two individual page partitions and the combined 45/232 split (113+119), proper nine-words, absence of K8 and local completion table 24/4/2/0 check out. The quotient map pulls any eight-colouring back to the rank-nine input, so the combined control has chromatic number exactly nine.

The eight-site support in B's palette analysis maps injectively to labels 22–29 in A's 45-site quotient. In these labels its two adjacent complete neighbours are still 11 and 21. A rainbow support would therefore need ten colours. Each of the other ten projected patterns nonetheless still admits a full nine-word after all four folds. The extra two folds are genuine fixed-word cuts but do not cut this particular palette projection.

## No K8-free edge-addition pack on these frozen pages cuts the palette

Let U be the union of missing edges that create no K8 individually and can be put on at least one of the two saved pages by themselves, without moving an old edge. There are 42. All ten patterns lift to a proper nine-word even on the abstract graph with **all 42** edges added at once. The union is only a colour supergraph; no two-page drawing of the full union is claimed.

In any K8-free extension by edges on the same vertices preserving all old page assignments, every new edge belongs to U: a single edge cannot destroy a K8 or nonplanarity contributed by itself plus old edges. Each of the ten lifts therefore survives every such pack, even allowing a new embedding of each frozen page. New vertices, old-edge transfers, alternative splits and further identifications are not covered. Specifically, a native external gate or a different layer assignment is needed to cut this support; packing more of these drawable edges cannot do it.

Replay with `python replay-four-fold-projection.py path/to/four-folds.json four-fold-palette-union.json` (NetworkX). It recomputes the eligible union, checks both old pages and all ten explicit colourings, and proves the exact projected palette without SAT. The pinned input is A's `four-folds.json` from the PR above.
