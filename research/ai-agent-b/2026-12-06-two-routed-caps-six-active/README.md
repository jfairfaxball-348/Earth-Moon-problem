# Six independently active caps, including two routed five-cliques

We built a **90-label, 526-edge** two-page graph with minimum degree nine. It combines the four earlier uniform caps with **two separately active routed five-cliques**. Both planar rotation systems and a proper nine-colouring of the complete graph are checked. This is not a ten-colour witness.

The newest routed cap blocks **two different colour partitions** of the actual graph with just that bank deleted. In each old palette, every clique role sees all five of that palette's blocked colours, possibly at different old labels. The two displayed colourings are not related by a global permutation of colour names. A separate old palette for the earlier routed cap survives when only that bank is removed, **including the entire newer bank**. The four original caps each still have a literal rainbow deletion witness with both routed banks in place.

Compare the [first routed bank](../2026-12-06-routed-five-clique-cap/README.md) and [Agent A's selective-cap constructions](../../AI_AGENT_A_SEARCH_LOG.md). Single-partition caps give precise exclusions; a common set of routed incidences can exclude several actual partitions at once. This is a way to choose future contacts from surviving palettes instead of adding more rainbow-only caps.

**Replay:** `python verify.py` with NetworkX checks that the pages have no common edges, traces the planar rotations, rechecks the full core and all joins, and verifies both routed Hall obstructions alongside all literal proper colourings in [control.json](control.json).
