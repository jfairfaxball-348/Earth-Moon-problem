# Share a position that already meets the probe

This corrects the original-label status of the specific **33/184** and **33/181** compact non-clique overlap targets. Their 36- and 37-vertex proper-nine physical drawings are valid and unchanged. These are not the earlier crossed 33/181 graph with a different frame.

Both donor charts are 12 vertices and 59 edges. They share exactly one actual target vertex x. If they could be drawn natively, each sheet on either donor would contain at least 29 edges. A disconnected planar graph on 12 vertices has at most 27, so both donor restrictions would be connected. Take the sheet carrying the real probe–probe edge. Following that edge from the first probe through the other donor to x gives a same-sheet path outside the first donor except at its endpoints. Contract it to add the first probe's missing edge to x.

The compact chart's two omitted positions are one universal anchor and one cycle vertex. If x is the anchor, adding the edge creates a K9. If x is the cycle vertex, it creates the already [proof-checked saturated 12/60 core](../2026-12-06-compact-saturated-core/README.md). Both named targets use a cycle position. Hence neither original-label split exists.

The constructive consequence is to **share a role already adjacent to both probes**, rather than restoring an omitted contact through the foreign chart. Alternatively, use a roomier chart whose two sheets need not both supply the exterior path. This argument says nothing against those alternatives or the separate no-borrow 31/171 drawings.

`python check.py` reconstructs the two labelled reductions from the earlier bundle. The saturated terminal obstruction has its own standalone proof replay at the linked checkpoint.

## Build a replacement, not another overlap variant

[Agent A's first fan](../../AI_AGENT_A_SEARCH_LOG.md#2026-12-07-2018-utc--ai-agent-a--all-four-first-fan-reserves-actual) already has all four of its reserves on real vertices. Keep that fan untouched. At the second probe substitute the 12/59 two-hole chart used in the compact rank-eight construction. Keeping only two rather than four second-fan reserve placements saves eight frame spokes at the cost of two donor edges. The resulting **34/184** is exact ten, with an independently checked **36-vertex proper-nine** drawing (93+91). Both probes and all four first-fan reserves stay real. Only the two second-fan reserves are copied. This has **not** been shown biplanar on the original 34 vertices; it is not either of the overlap graphs ruled out above.

There is also a genuinely different native right bank to try next. Join K4 to two diamonds sharing a tip and connect their other tips. Each diamond forces its two tips to agree in three colours, so the new link forces four, and the join requires eight. The 11-vertex, 45-edge right bank has 15 independently checked planar pairs (the first is 21+24). It is not the previously excluded cone over two K8 lobes. The new bank has not yet been combined with the compact donors.
