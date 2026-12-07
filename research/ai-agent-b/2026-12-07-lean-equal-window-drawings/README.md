# Smaller drawings for equal-window targets

**Later result:** The exact-ten projected target(s) are [not biplanar by the two-wing rule](../2026-12-07-two-wing-equality-routing/README.md). The larger planar lifts and their nine-colourings remain valid.

Three literal planar pairs preserve the equal-port construction from [the earlier split-regulator checkpoint](../2026-12-07-split-equal-regulator-anchors/README.md). Here the chromatic proof stays on the quotient and the embedding stays on its lift.

| Abstract target (exact ten) | Physical labels | Planar pages | Physical colours |
| --- | ---: | --- | ---: |
| Original 30/165 | 36 (was 41) | 81 + 84 | 9 |
| Original 31/170 | 37 (was 41) | 84 + 86 | 9 |
| Alternate 31/170 | 37 | 85 + 85 | 9 |

For the first two, move a few physical contacts through common faces before folding matching vertices. The final target edge set is **unchanged**. For the third, choose different shared anchors and split contacts between the two equal ports. The two eight-Ore graphs and their palette argument still hold. The new anchors 5 and 13 are adjacent, so one must **not** identify them.

The new 31-label target has two minimum vertex cuts: `{1,2,5,13}` (the four-clique without 1–2) and `{1,2,18,19}` (a four-cycle). In a completion to two triangulations, each cut must acquire a crossing edge on at least one page. Otherwise each page needs a separator cycle on the cut labels. On each cut there are no two edge-disjoint cycles in the original graph. None of the missing internal chords is available: 1–2 creates a nine-clique with the equality donor, and 18–19 creates another nine-clique using 20–25 and one of the equal ports. This also rules out reusing the same internal fill on both pages. **84** potential crossings span both cuts. This is a constructive way to choose completion edges, not a proof that no split exists.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-lean-equal-window-drawings/check.py

The checker independently replays exact target identity, equality at the shared ports, the two disjoint planar physical layers, and both colour words. None is a certified ten-colour biplanar graph.
