# One exposed page suffices on the right-hand 21-label piece

Fix the old 21-vertex, 98-edge side of the known order-38 cut at terminals 7 and 8; keep every old edge. Add one vertex x with arbitrary old contacts and allow arbitrary page assignments and re-embeddings. **If the terminal pair can be joined by a virtual edge in at least one planar page, the augmentation has proper nine-colourings with both terminal relations.** The virtual edge is not part of the graph being coloured.

The original right piece has a certified proper eight-colouring with different terminal colours; colour x in a ninth colour. For equal terminal colours, the literal palette bank includes a palette isolating each old nonterminal in its own colour class and a palette whose one class is precisely the two terminals. Use that colour on x if x misses a nonterminal or misses both terminals. Only the case where x meets all 19 nonterminals and at least one terminal remains.

After adding one virtual terminal edge, the sum of planar capacities at order 22 is 120.

- If x misses exactly one terminal, the graph has 119 edges including the virtual edge. The virtual edge has no common neighbour (the old terminals have none). But with a joint deficit at most one, its page has at least 3·22−7 edges and every edge must lie in a triangle. Contradiction.
- If x meets both terminals, the graph has 120 edges including the virtual edge. Both pages must be triangulations, and every edge of a triangulation on 22 labels has two distinct incident triangle tips. Only x can be a common neighbour of the virtual edge endpoints. Contradiction.

For the planar facts: a simple planar graph of order at least four with deficit at most one has no cut vertex or disconnected components. At a cut, splitting into parts and adding their Euler bounds gives at most 3n−8 edges; if disconnected one can add a bridge first. The sum of the facial excesses over length three is the deficit. At most one face is not triangular, so every edge has a triangular side. In a triangulation on more than three vertices the same triangle cannot bound two faces.

## Consequence for the original two-piece seam

The unchanged left root has seven edge-disjoint terminal paths in page 1 and four in page 2. The replay checks them literally. Thus moving at most ten original edges between pages cannot break every terminal path on both left pages: each broken path needs its own transferred edge on its original page. Added edges do not break paths. In a planar embedding of the shared seam, a left terminal path has its interior outside the right piece. It follows a face of the right page, allowing the virtual terminal edge there. The one-apex right piece therefore offers both terminal relations. It can be glued to **any already nine-colourable** left augmentation respecting the two-label seam, after permuting the right colour labels to agree at the terminals. This does not cover two new right vertices, deleted old edges, or a left piece that already needs ten colours.

    python check.py evidence.json ../2026-12-06-all-drawing-single-stars38/full.json.gz
