# Replace the woven frame's fully guarded terminal clique

Agent A's virtual-apex **43/244** target is exactly ten-chromatic. Its last frame clique is **{5,37,38,39,40,41,42}**, and every one of those seven labels sees both 11 and 12. The original 121-edge sleeve drawings already contain a path from 11 to 12 **outside all seven clique labels** on each sheet. For example the second sheet contains **11–3–1–8–12**. Keep only the terminal clique, its spokes and one such path. The path’s internal vertices are isolated on the other sheet, so shortening it to 11–12 preserves both sheets and would give a biplanar K9, which is impossible by [Tutte’s nonbiplanarity theorem](https://doi.org/10.4153/CMB-1963-026-x). Thus **no extension preserving those sleeve pages** can give a planar split of the 43-label target. This does **not** rule out a different embedding of the exact graph.

## Constructive repair

Keep 5 inside both original donors. Give its terminal frame role to a new actual seat **43**, sharing the second donor's bag with original centre **22**. Both are indirectly guarded. The lower bound still follows from the intact donors: 11 and 12 differ, and 22 and 43 both avoid the hue of 11. The same eight-chromatic frame is left with seven hues. The new seat removes the fully guarded K7 rather than requiring the original paths to vanish.

The **44/246** mixed two-seat bag is **{13,14}**; the **44/247** mixed three-seat bag is **{13,14,15}**. Both archive a proper ten-word, pass induced Euler, and have **no** fully guarded K7. Both retain the original woven **111-edge subdrawing (54+57)** on its original pages. The additional bag and frame contacts are exact target edges, **not** certified planar. Try seating both true centres on one rebuilt donor before routing the rest of the frame.

    python audit.py agent-a-43-244.json candidate-44-*.json
