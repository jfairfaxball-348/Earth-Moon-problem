# Two further bounds on exposed terminal gadgets

Use the two old induced pieces of the order-38 graph with terminals 7 and 8. As in the [first peeling bound](../2026-12-06-exposed-left-terminal-peeling/README.md), keep every old edge and require both planar pages to admit the virtual edge 7–8. Do not colour this virtual edge.

## Five new labels on the 19-label piece

There is still a proper nine-colouring with the terminals **different**. If a new label has degree at most eight, use the earlier four-label result and restore it last. Otherwise the two page budgets force all five new labels to induce K5, with exactly five old neighbours per label: their degree sum is at least 45, at most 35 plus their number of internal edges.

For a terminal-different old palette, the five available-colour lists each have size at least four. Hall's condition can fail only if all five lists are the same four colours. Thus each old support is rainbow and the supports see exactly the same five colours. Apply this to all 35 archived terminal-different palettes. The replay compares all 5-subsets: the 254 supports that are rainbow in every palette have pairwise different colour signatures. Hence a failure on the entire bank would require the five new labels to have exactly the same old support. Each of the 254 supports contains an old K4, and that K4 with the new K5 gives K9. A biplanar graph cannot contain K9 ([classical Battle–Harary–Kodama/Tutte obstruction](https://rstation.ai/problems/earth_moon/papers/13)).

## One new label on the 21-label piece

There is always a proper nine-colouring with the terminals **equal**. The old piece has 98 edges and no common old neighbour of its terminals. Thus the new label can supply a triangle around the virtual edge in at most one page. In a connected page where the virtual edge is not a bridge, each nontriangular incident face costs at least one edge of Euler deficit. The single possible triangle cannot be both incident faces of that edge in a connected graph of order 22. A page where the edge is a bridge already has deficit at least two; a disconnected page has deficit at least three. Consequently the two pages together have deficit at least three below full triangulation. Including the two virtual copies, the new vertex has at most 17 old contacts. The replay checks all 17-subsets against 18 literal terminal-equal old palettes: some palette always leaves a colour available. Smaller supports inherit the cover.

These are scoped obstructions to the two exposed-terminal constructions. They do not cover unrestricted new edges, removal of old edges, or gluing without both exposures.

    python check.py evidence.json ../2026-12-06-all-drawing-single-stars38/full.json.gz
