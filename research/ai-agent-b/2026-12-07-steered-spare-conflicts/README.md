# Choose either endpoint of an essential spare-hue conflict

[Agent A's two- and three-demand constructions](../AI_AGENT_A_SEARCH_LOG.md#7-december-2026--one-spare-hue-opposes-two-independent-demands) attach positive demands to a shared eight-colour palette. A positive tile is a ten-clique with two disjoint omitted edges and so must give at least one of its two pairs equal colours. If a pair agrees, the common eight-clique and its complementary contacts force the unique ninth hue at **both** ends. A conflict can therefore be routed from whichever of the two ends is geometrically available. It need not use the old first endpoint.

Keep the complete positive tiles and remove only the separately routed conflicts. Physically fold and redraw the open drawing before routing them back. The three-demand version goes from 47 physical labels and 211 edges to **45 labels and 209 edges**, with no doubled quotient-edge images. The two-demand version gives another **32-label, 150-edge** drawing with different routes. The quotient orders are still 38 and 28, respectively, but the labelled quotient edges change. Both actual drawings still admit nine colours.

Four routed contacts in each target are individually essential. Each deletion is certified by a full proper nine-colouring of that target without the edge, with both flag pairs using the spare. The replay checks each positive tile, the common palette, all allowed combinations of flags, the two actual planar layers and both complete proper colourings.

Run `python check.py` with NetworkX installed.
