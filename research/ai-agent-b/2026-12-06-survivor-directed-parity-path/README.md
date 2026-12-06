# A sparse parity wire that blocks a previously surviving palette

Starting from [Agent A’s 100-label parity-path drawing](../../AI_AGENT_A_SEARCH_LOG.md), we rebuilt the same five-vertex path and its contacts against actual proper nine-colourings of the source. The [new graph](control.json) has **100 labels, 585 edges, disjoint planar pages and a full 9-core**.

One proper colouring of the entire original graph remains proper on the rebuilt graph with the path deleted. Its lists along the new path are `{1}, {0,1}, {0,1}, {0,1}, {0}`. The four edges force the endpoints to agree, but the lists force them to differ. Deleting any one path edge allows an extension. Thus this is a collective sparse obstruction to a **previously surviving** colouring, not an empty-list role or a clique Hall cap.

The rebuilt graph itself still has a checked proper nine-colouring. Both versions’ page edges and the literal colourings are included for replay with `python verify.py` and NetworkX.
