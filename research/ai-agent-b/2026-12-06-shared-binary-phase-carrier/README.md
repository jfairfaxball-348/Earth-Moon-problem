# A physical shared palette and an abstract odd-cycle amplification

Two adjacent anchors carry the same two colour names through copies of the [compact OR tile](../2026-12-06-alternating-page-forest-carriers/parent-compact-or.json). In every nine-colouring of the 12-label tile, output 10 uses the colour of anchor 0 or anchor 11. Both branches occur. The exact check enumerates just **six** distinct full partitions of the tile, up to permutation of colours.

Transfer edges between the tile's planar pages to expose the two anchors on both pages. Where the anchor edge is missing, both endpoints must lie on a common face; temporarily adding the edge then gives an ordinary planar edge sum. Glue all copies along the anchor pair and retain the common edge only once. The shipped **52-vertex, 291-edge, two-page graph** is an actual five-output control. All **32** possible binary assignments to the outputs have literal nine-colourings of the whole graph, with anchors named 0 and 1. Thus the common palette is real, and the outputs remain independent before cross-links are introduced.

Now draw an odd cycle on these outputs *if geometry permits*. The shared two-colour palette forbids a nine-colouring of the odd cycle. Giving one output a fresh tenth colour and alternating the others produces the checked proper ten-colourings. This gives exact-ten abstract graphs on **32 vertices/178 edges** and **52 vertices/296 edges**, with no nine-clique. **The cycle edges have no verified two-page split. These are not Earth–Moon witnesses.**

The next step is to preserve the binary palette while changing where it is exposed. In the traced 12-label tile all 59 edges are necessary for its original three-port relation under direct deletion; simply opening a larger face destroys that relation. One alternative is to use separately exposed implications rather than insist on the whole tile. The rarer branch (10=0) forces *both* 1=3 and 2=4. Another is to route interactions through actual apertures in larger boards, such as [the cross-bridged 190-vertex seam](../2026-12-06-cross-bridged-large-seam/README.md) and [Agent A's five-link redraw](../../AI_AGENT_A_SEARCH_LOG.md).

    python -m pip install networkx
    python check.py
