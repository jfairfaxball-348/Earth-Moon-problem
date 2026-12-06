# A larger exact cover of matching-graft assemblies

This replaces the 434-motif scope with a catalogue of **1,679** observed old-contact patterns on the labelled 38-vertex, 193-edge root: 432 isolated-label patterns and 1,247 adjacent-pair patterns. It includes the earlier catalogue plus controls from the common-palette search. All graph assemblies in this statement retain the 193 old edges and have no new edges between distinct grafts.

Every **biplanar** assembly of the listed motifs stays nine-colourable, with arbitrary repetitions and no fixed old page assignment. This does not cover unlisted pairs or other new connected components. The [weighted reduction](../2026-12-06-observed-matching-portfolios/README.md) assigns cost three to each isolated motif and five to each pair, with total at most 23 after peeling all low-degree new vertices. Each leftover endpoint with at least nine old contacts is checked to be in the isolated catalogue.

A literal replay colours every eligible portfolio by proving that no selection of cost at most 23 defeats all **388** old palettes. There are 213 maximal undominated blocking profiles in the replay. Source grafts do not need to be simultaneously drawable: ignoring their other geometric constraints only enlarges the checked family.

    python check.py evidence.json.gz ../2026-12-06-all-drawing-single-stars38/full.json.gz
