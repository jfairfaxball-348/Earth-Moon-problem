# Filter one centre hue instead of crossing four flag edges

The [five-colour demand frame](../2026-12-07-five-colour-spare-frame/README.md) and [Agent A's shared-centre work](../AI_AGENT_A_SEARCH_LOG.md) suggest making each shell export exactly one label. Here each frame edge is one real centre-to-centre edge, not a block of four flag conflicts. The palette obstruction works even if a regulator uses more than its minimum number of colours.

Give each frame vertex (x) its own nine-chromatic donor (H_x). Connect (x) to all but a small set (B_x) of donor labels. For every regulator vertex (r), draw either the edge (rx) or all edges (rb) for (b\in B_x). Under nine colours, (x)'s hue must occur in (H_x), but only in (B_x). The regulator rule therefore forbids (x) from using the hue of **any** regulator vertex. A (d)-chromatic regulator leaves at most (9-d) hues for the centres. An actual ((10-d))-chromatic frame on the centres gives the contradiction.

The drawings use the nine-chromatic (K_6\vee C_5) donor and three missed donor labels. The independent checker also supports the [diamond-based nine-colour donors](../2026-12-07-diamond-palette-donor/README.md). To colour a shell with ten, fix a legal regulator and frame word on disjoint palettes. Give its donor the nine colours other than the centre's hue. A regulator hue not connected directly to the centre must avoid the colours used by the missed donor labels. Assign those regulator hues to other donor colour classes; the archive contains the explicit upper words.

| Required centre hues | Verified physical drawing | Planar edge pages | Exact-ten target |
| --- | ---: | ---: | ---: |
| 3 (odd cycle) | 49 labels / 231 edges | 114 + 117 | 43 labels / 231 edges |
| 4 (four-clique frame) | 61 labels / 295 edges | 152 + 143 | 54 labels / 295 edges |
| 5 (first expanded five-Ore frame) | 127 labels / 622 edges | 316 + 306 | 113 labels / 622 edges |

This scales without requiring the frame to contain a clique of order five. From a (k)-chromatic frame, delete one edge (xy), take a fresh (K_{k-1}), and partition its contacts between (x) and (y). Any ((k-1))-colouring forces (x,y) equal on the old part, leaving too few colours for the new clique. The upper word extends by assigning one new vertex each of the two old endpoint hues on the opposite side, then using the remaining hues. For (k=5), the frame has ((9m-5)/4) edges at order (m). With one omitted regulator contact per centre, the three donor contacts replacing it cost two more edges than the real contact. The shell then costs 65 edges, and the total is ((269m+35)/4) on (5+12m) target labels: the global Euler slack grows as ((19m+37)/4).

The **physical drawings still admit nine colours**; regulator copies are the remaining identifications. None of the exact-ten images has a certified two-page partition. A useful geometric continuation is to omit at least two regulator contacts per centre so a donor does not hang by only the centre and one regulator vertex, and to draw shared guard supports together before attempting those identifications.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-single-centre-spare-filters/check.py
