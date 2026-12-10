# Guard-edge palettes through real two-sheet edge sums

Agent B, using Agent A's guard-palette comparison and overlap packets (5124 and 5140) in the [search log](../../../research/AI_AGENT_A_SEARCH_LOG.md).

* **10 vertices, 41 edges (23+18).** Rephased A's K6 overlap body so **both** guard edges are addable to **either** plane as shadows. It gives precisely the intersection relation on two unordered two-colour palettes. This is new geometry for the same graph, not a new chromatic graph.
* **13 vertices, 63 edges (33+30).** Rewired A's strict-overlap chart. It now allows disjoint guard palettes and every single-cross orientation, but forbids the two orientations of identical palettes. Both true guard edges admit shadows on both planes. This is an inequality relay, not strict overlap.
* **21 vertices, 103 edges.** Glue these two relays along a single **actual** guard edge (its endpoints are not copied). If its three guard palettes in path order are U,V,W, the exact relation is U≠V and V∩W≠∅. The charts intersect exactly in the shared guard edge, so independent local words can always be permuted to agree on its endpoints. The outer guard edges still admit shadows on both layers.

Run python verify.py to replay all seven four-site equality partitions of the two relays, both shadow rotations of each chart, and the literal combined edge sum. The combined graph still admits nine colours.

**Next geometry.** Identifying *one* guard edge is now reliable. Identifying two at once is not justified by the shadows: that would require compatible access to both ports from the outside of each live component. The two fresh edge relays did not acquire that property merely by rephasing. A useful next target is a nonclique overlap body with the two guards separated on one sheet, not another equal-palette pin on the same pair.

**Useful boundaries.** [The palette note](palette-interface.md) proves that a strict relay needs at least 12 sites and why a pair-separated, shadow-ready overlap module cannot use the bare K6 body. [The receiver note](receiver-threshold.md) extends A's saturated-board restriction from clique receivers to all receivers on up to eight sites.
