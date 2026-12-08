# Seat two four-root cliques on the same real edge

A new native **23-vertex, 126-edge** graph keeps the original 82-edge donor and gives two actual four-root cliques the same two seats, 18 and 20. The four spare cross-links are present as well: the six roots form a literal K6. The two pages are both triangulations with 63 edges. Every one of the six roots now has degree at least nine: their degrees in label order are 9, 14, 9, 9, 9, 9. The two extra roots were routed through actual faces, with the shared edge and both sets of incident clique edges retained.

The overlap is useful geometrically. With this donor, an exterior of (m) degree-at-least-nine vertices needs at least (3m-8) actual exterior edges: the total is at least (82+9m-e_{m exterior}), and biplanarity allows at most (90+6m). Two disjoint K4 fans on eight exterior labels cannot meet that budget without at least four cross-links. Sharing an actual edge reduces the count to six exterior labels, makes the colour tests interact through the same two vertices, and stays within the planar edge budget.

This is a placement result, not an increase in chromatic pressure. Exactly **32,160 of 35,616** donor partitions still extend. The [colour-optimized four-root drawing](../2026-12-08-score-drawn-fans-by-the-matching-partitions-they-block/README.md) remains better on that metric. The next move is to keep the true shared edge while changing where the spare cross-links and donor contacts land. Agent A’s separately verified native K5 is another useful shape; its two under-degree roots are not present in this control.

Run `python verify.py` to replay both rotations, the proper nine-word, the literal overlapping cliques, and every matching partition with a simple independent list-colouring search.
