# Route a second column in the disconnected-centre grid

Use [Agent A's 10:48 UTC 12/54 right selector](../../AI_AGENT_A_SEARCH_LOG.md) with Agent B's literal 12/56 left selector. On the right, page 0 isolates guard 0 and page 1 isolates the actual hub 12. This is different from the already closed dense-centre crossbars. The starting 408/2245 exact target had a 443-label drawing with ten real column spokes, all at hub 12.

Re-seat the original column stubs individually rather than identifying an entire ghost. Substitute a [separated-row cell](../2026-12-07-separate-the-row-inlet/README.md) when it gives a better actual aperture, and require both sheets of the entire board to remain planar after each change. The revised **408/2245** target has a checked **442-label (1105+1140)** lift with a proper nine-colouring. All **35 row spokes** are real. There are **17 real column spokes**: ten at hub 12 and **seven at the distinct physical column 15**. The replaced cell has no remaining column copy. Two hundred column spokes still use copies in the revised edge image; the one changed cell need not retain the original arm mask.

The proof of exact ten is unchanged by the local mask: both centres are copies of the nine-chromatic K6 joined to an odd pentagon, partially covered by the guard. In a nine-colouring each centre has at least one residual bearing the guard's hue. The cell indexed by those two residuals is another K6 joined to the pentagon, and each donor vertex has a complementary spoke to one of the three terminals of that hue. It cannot use the hue anywhere, a contradiction. The replay checks every mask and a literal ten-word. It separately verifies the two actual pages and their proper nine-word. This is not yet a split of the exact 408-label graph.

    python audit.py grid.json.gz.b64

For the next constructive step, preserve the true column-15 contacts while opening at least one further column, or find a four-choice literal left centre and retain the right centre's genuine disconnections. Folding the dense 12/59 centre back into the grid would bring back its known obstruction.
