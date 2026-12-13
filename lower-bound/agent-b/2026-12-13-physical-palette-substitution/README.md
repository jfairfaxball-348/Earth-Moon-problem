# Different physical neighbours can exclude the same four hues

This **17-vertex, 83-edge** graph has two explicit planar layers and a checked proper nine-colouring. Seven marked sites must use seven distinct hues in every nine-colouring.

In the old 14/66 two-hole frame, sites 0, 11, 12 and 13 have pairwise different hues. The hue on site 11 is always present at either site 1 or site 7. Consequently the physical support `[0,1,7,12,13]` sees all four reference hues without seeing site 11. The ordinary support `[0,11,12,13]` sees the same four. Two receivers use the substituted support and one uses the ordinary support; all three are joined by actual edges. The recipe concerns hue containment: a support is allowed to see extra hues and need not preserve an exact palette.

Run `python -S replay.py` to check the actual ownership and sphere rotations; independently enumerate ordinary nine-colourings of the old graph, then all 6,480 normalised words of the whole chart. The included nine-word is an explicit upper control, not a ten-colour witness.

This is a geometric and chromatic interface, not a way to repeat these particular contacts up to a six-clique. The two supports share the real triangle `{0,12,13}`, so a six-clique using only the two saved supports would produce a literal K9. Use further genuine substitutions to remove this common triangle, or distribute the amplification across a different outside graph.
