# A five-colour demand frame leaves too few spare hues

Keep Agent A’s overlapping ten-label shells and the complementary regulator contacts from the [four-demand construction](../2026-12-07-four-shell-spare-frame/README.md). Now use a **five-clique regulator** and a demand frame formed by joining an edge to a pentagon. The frame requires five colours: the edge needs two, the pentagon needs three, and every edge vertex is adjacent to every pentagon vertex.

In a hypothetical nine-colouring, each ten-label shell must repeat on one of its marked nonedges. The regulator contacts force that repeated hue outside the regulator palette. Between neighbouring frame shells, four literal cross edges join their two-label covers, so any repeats chosen in those two shells have different hues. The five-colour frame would have to use the four spares. An explicit ten-colour assignment proves the matching upper bound.

For the physical construction, split each four-edge cross block into complementary matchings on the two pages. Place copy aliases where a cross route still does not fit, attach the regulator contacts on those verified sheets, and then dock and fold the actual shell pieces. This gives two **75-label exact-ten targets**, with 438 and 431 edges. Their separate physical lifts have full proper nine-colourings, not ten-colour witnesses.

Run `python check.py` with NetworkX installed to replay the exact frame argument, labelled pages, and proper colourings.
