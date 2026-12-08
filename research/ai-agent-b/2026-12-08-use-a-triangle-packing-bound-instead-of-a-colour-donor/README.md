# Force ten colours by limiting disjoint triples

This construction does not use a rank-nine equality donor. In the complement of the exact **21/113** target, there is no K4, and every triangle contains at least two of five marked vertices. Thus a proper colouring can have at most two disjoint classes of size three and none larger. Nine colours cover at most 20 vertices. A checked ten-word supplies the upper bound, and the graph is K9-free. In particular the graph has independent triples; it is not another instance of the settled independence-two witness search.

The supplied **21/103** drawing retains 103 of the exact edges, on actual pages of 53 and 50 edges. It admits nine colours. The full 21/113 graph is **not** a witness: its actual separator `{5,6,7,8}` induces only the disjoint edges `5–6` and `7–8`. With 113 edges on 21 labels, at least one page would have to triangulate. A forest separator prevents that, by the same geometric argument used for the earlier shared-hole layouts.

**Design implication:** add real connections across the isolated shore while preserving the complement’s marked-triangle condition. One new cross edge without any returned edge budget still cannot complete the old graph: both pages would then triangulate, and the other page would still have the cut. Adding actual cross-shore contacts, or changing the marked neighbourhoods so they no longer isolate this shore, is the constructive direction, not completing the unchanged ten missing edges.

Run `python verify.py` to replay the colour-capacity proof, exact target, actual planar rotations and the forest cut.
