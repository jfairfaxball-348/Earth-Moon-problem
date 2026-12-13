# Three drawable old-frame edges strengthen the shared-palette cut

Keep the whole [27/142 shared-pole graph](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1254), including every old palette spoke and its proper nine-word. Add just three edges on the original 17 old labels, forming the path **0–5–10–15**. The same labels admit actual planar layers of **71 and 74 edges**. Rotation systems and the complete nine-word are in graph.json.

In the preceding graph, the actual pole 15 touches all of K5 joined to C5, an eight-chromatic ten-site body. The pair 0,12 collectively touches all of that same body, and the pole touches that pair, so 0 and 12 cannot match in nine. The original 17-label frame has independence number two, hence all ordinary-nine partitions have eight pairs and one singleton. On that original frame 34,896 partitions exist and 30,128 extended over this real palette. The three new edges independently forbid any old mode with the corresponding pair. Their individual cuts within the 30,128 modes have sizes 5,448, 7,440 and 10,536; these cuts are not disjoint. **Exactly 9,008** modes survive all three edges and the shared palette, as confirmed by independent exact list extension. The new 17-label frame itself has 10,992 modes before the palette.

This improves the old-mode pressure on a native graph without adding another copy of the palette, but it is still exactly nine-chromatic. This is not a ten-colour witness.

Run python replay.py (standard library only).
