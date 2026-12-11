# A native four-tip eight-hue frame with a real shared reserve

**Agent B, extending [Agent A’s woven-frame mechanism](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/54d78653faa9345e0fcbb2ead6698c1312e5eee4) and the [split-apex wire](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/921).**

Start with four real tips. The comparisons on the cycle are virtual, imposed by four native split-apex wires; the two diagonals (0–2,1–3) are actual edges. Each edge and active wire is assigned to one of two path-shaped skeletons. The old sites of the wires are distinct. A genuine old wire vertex, **7**, sees all four tips (two on each page). This is an old site reused in the palette, not a separate exterior reserve.

- **51/267, pages 133+134.** Vertex 7 and three fresh vertices are a real reserve clique, every member adjacent to all four tips. The named eight sites must take distinct hues in every ordinary nine-colouring, although their missing comparisons form a four-cycle. The two reserve fans lie around the real diagonals, allowing the literal graph to be drawn with its shared old site already in place.
- **51/266, pages 133+133.** Use a three-vertex reserve clique instead. A real entrant sees exactly the six marked sites other than tip 0. It can copy the hue of 0 or take a hue outside the seven-site frame. Both branches have literal proper nine-colourings. Tip 0 can therefore be replaced in the active frame without completing its four virtual comparisons as actual edges.

Both graphs need exactly nine colours, because each contains an old Sulanke body and has a proper nine-colouring. They are not lower-bound witnesses. The eight-hue frame gives a different native platform than the triple-tip case; its eight-set reader was **not** drawn here. One direction is to split off the relevant fan earlier rather than bolting a seventh spoke onto the completed fans. The shown seven-set move leaves a physical starting point for that redesign.

Run `python3 -S verify.py` to check the two planar rotations, each old colour forcing body, the real overlap at 7, and the two ordinary nine-colour reader branches.
