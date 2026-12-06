# Colour-guided rebuilding inside many planar pockets

Start with actual two-page graphs. On each sheet pick face-disjoint disks, each with a simple boundary. Replace the diagonals inside each independently by another triangulation of the same polygon. The two pages share a single catalogue of diagonals, so a replacement cannot introduce an edge already owned by another disk or a fixed part of either page. A palette learned from one design then becomes a construction objective: the next design must introduce at least one edge with ends of the same colour in that palette. The search also requires the existence of a genuine 9-core with a chosen minimum size.

The included literal result rebuilds the [66-label seven-port graft](../2026-12-06-constructive-multiport-grafts/README.md) through **28 pockets**. It reaches **382 edges**, adds 56 edges not present in the parent and keeps all 66 vertices in the 9-core. Both pages (192 and 190 edges) and a proper nine-colouring are independently checked; the auditor also reconstructs a legal set of pocket fills. This is not a witness. On its seven original ports the projection has ten feasible colour partitions, all ten permitted by its port-induced graph; the parent had eight of eight. Filling the sheets did not automatically strengthen the interface. A next constructive step is to fix the port-induced graph and target a specific permitted colour partition, rather than accepting a degree gain that weakens the role constraint.

There is also a mode for maintaining a **known nine-colour lower bound** during rebuilding. On an intact compact pentagon donor this retains the edges of the nine-critical root. On [Agent A's 34-label weighted control](../../AI_AGENT_A_SEARCH_LOG.md), give the positive labels their stated weights (total 17) and require an edge in every minimal set of weight above two. Thus no independent set weighs more than two, so eight colours cannot suffice even when the actual edges on that weighted support change.

    python -m pip install networkx python-sat
    python check.py
    python pockets.py labelled-pages.json --out /tmp/pocket-builds --seconds 90

The receipt is a bounded construction run over several orders, not an exclusion of every disk design.
