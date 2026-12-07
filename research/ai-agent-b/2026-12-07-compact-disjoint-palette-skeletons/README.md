# Two small, independent guard bins are enough

**Update (7 December):** The archived 39/220 B target is [nonbiplanar by the rim-star contraction](../2026-12-07-guard-centres-rim-omissions/README.md). The 37/204 and 39/220 A targets are not covered; see the linked rerouted variants and smaller lifts.

The 75-vertex chain supplied the two bins, but the proof used only their two individual nine-colour donors. Keeping their literal edges, and discarding the other donor panels and unused contacts, gives the following smaller targets.

| Labelled target | Bin sizes | Literal lift | Literal page edge counts |
| --- | --- | ---: | --- |
| 37/204 | 7 + 8 | 43 | 105 + 99 |
| 39/220 A | 8 + 8 | 45 | 114 + 106 |
| 39/220 B | 8 + 9 | 47 | 113 + 107 |

Both (K_6\vee C_5) donors are present with real common apex (h) in every physical lift. The ten-colour targets are not being presented as biplanar: their six or eight remaining label identifications are not verified as planar. Each literal lift is exactly nine-colourable.

## Why the targets still require ten colours

In a proper nine-colouring, each complete donor must use every hue, including the hue of (g). A donor's vertices outside its bin already see (g), so at least one bin vertex must carry its hue. All vertices of that bin see the designated centre (x), hence (x) cannot use the hue of (g). Every other frame vertex is either a second centre with its own donor or directly adjacent to (g). All see (h), and (h) and (g) are adjacent. This leaves only seven colours on the eight-chromatic frame.

For the 37-label graph, the frame starts with (K_8); for the other two it starts with (K_5\vee C_5). An Ore operation deletes a frame edge (uv) and splits a vertex of (K_8) between its ends. In any putative seven-colouring, (u,v) must agree or the old graph could be reconstructed with seven colours. Their agreement instead reconstructs a seven-colouring of the (K_8), also impossible. Replaying the recorded split therefore proves the floor inductively. The attached ten-colour words prove equality.

The three targets are pairwise nonisomorphic. All three independently passed the induced Euler checks, and DRAT-trim independently verified the three non-nine refutations. These checks do not certify a two-page split.

## Drawing consequence

Each retained donor now meets the frame only in its named triple (h,g,x). That makes drawing it a smaller constructive problem: map each donor's actual layer attachments at this triple, then choose the central frame's pages to fit **both** donated footprints. Simply assuming that every terminal is cofacial on both pages loses useful placements.

Replay the labelled proof and each literal drawing with NetworkX:

```sh
python exact_bin_skeleton.py --verify control-*.json
```
