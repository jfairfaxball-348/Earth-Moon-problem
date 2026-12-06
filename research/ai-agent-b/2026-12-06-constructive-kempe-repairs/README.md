# Redraw against repairs, not just isolated colourings

For each of the 52 whole-board colourings blocked by the previous [palette redraw](../2026-12-06-fifty-two-live-palette-redraw/README.md), a *Kempe move* swaps two colour names on one connected component of their induced subgraph. We made a 180-word deck of actual surviving repairs: make one such swap in the earlier board, then recolour only the five roles 90–94 to get a legal complete colouring of the later board. The receipt records the chosen original word, connected component and literal repair for every entry. It checks that the change outside these five roles really comes from that one move, up to a global renaming of colours.

The new **95-vertex, 554-edge** two-page drawing rules out **143** of those repaired exteriors at roles 90–94. They have **92** distinct list interfaces there up to colour renaming, so this is not a count of colour-name permutations. Forty-eight other proper parent colourings are also blocked, bringing that total to **191**. Another **47** of the old 52 failures persist. For every claimed exterior, the surviving old colours still colour the graph with rows 90–94 removed, but direct list enumeration proves there is no extension to those rows on the new pages.

This is a new board, not a monotone constraint addition: one of the six separately reported older bank witnesses from the preceding board is retained on this drawing. The new board has an explicit proper nine-colouring and remains a control. The next target is to keep several old bank witnesses while blocking the repair exteriors.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-constructive-kempe-repairs/verify.py
```
