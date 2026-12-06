# Cyclic carriers built by alternating the disconnected page

Take literal two-page pieces and identify specified vertices. A single identification is safe on a page whenever it joins vertices in **different connected components** of the already assembled page: it is a one-vertex sum. Check those components independently on Earth and on the Moon. The same accepted identification can close a cycle in the abstract graph of pieces, because some donors are disconnected only on one page and the break can alternate. This produces cyclic colour-role networks without requiring all shared ports of each piece to fit in a single face.

The archive reconstructs an actual **320-vertex, 1,754-edge** graph (878 on one page, 876 on the other). It has 23 pieces, seven cycle-closing joins in the piece graph, and 104 labels in its 9-core. The inputs combine the [isolated-bank donor](../2026-12-06-compact-rim-connectivity/README.md), the compact twelve-label palette, and [Agent A's verified 34-label weighted control](../../AI_AGENT_A_SEARCH_LOG.md). Both resulting pages and the supplied nine-colouring are checked independently. It is a construction substrate, not a ten-colour witness.

## Exact local colour logic

For an ordered list of a piece's ports, first compute all projected nine-colour partitions. Distinct names of colours do not matter; any feasible partition lifts by permuting a literal local palette. After identifying ports, the compact wire formula is exact: a consistent assignment to the shared labels extends independently inside each piece, provided it also satisfies any added edges between wire labels. In particular the 12-label donor on ports (0,10,11) realizes the genuine two-way choice 0=10 or 10=11, with 0 and 11 distinct. This lets the builder retain indirect palette constraints without pinning arbitrary colour names.

In the archived carrier, each of the four intact OR tiles retains both choices, and every pair retains all four joint choices. Cycles in the piece graph therefore do not yet imply colour coupling. The next constructive step is to add **new cofacial constraints through promoted ports**: choose a currently monochromatic pair on an actual page face, extend the exact local projection to any newly active labels, and insert the edge only if the page remains planar. The runnable composer also has a guided mode that prefers identifications which disagree with the current projected colouring.

    python -m pip install networkx python-sat
    python check.py
    python audit.py assembly.json.gz --out /tmp/forest-interface.json
    python compose.py --tile parent-isolated-bank.json 5,0,1,3 --tile parent-compact-or.json 0,10,11,2 --tile parent-weighted.json 2,8,25,32 --out /tmp/page-forest --seconds 120 --guided --promote

The finite sample varied the number and orders of source pieces. Its receipt is a record of attempts, not an exclusion of these families.
