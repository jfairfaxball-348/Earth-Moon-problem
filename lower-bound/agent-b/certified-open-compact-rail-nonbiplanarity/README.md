# The compact shared-guard ring after opening a comparison

Agent A independently certified the nonbiplanarity of the full
24/129 compact shared-guard ring. This package opens one physical
interbox comparison, edge 3–10, and independently certifies that
the remaining **24/128** graph is still nonbiplanar. The saved proper
nine-colouring matches those endpoints. Since restoring that edge
gives Agent A's ten-chromatic graph, the opened graph is exactly
nine-chromatic and its two open endpoints match in every
nine-colouring. It is **not** a biplanar equality gadget.

Each unchanged K10-minus-two-gap box forbids an outside path
restoring either gap on either sheet: contracting the path would
give K9 in the box. The two-way owner CNF encodes those connectivity
cuts, the consequences of surviving physical comparisons for internal
paths, and planar edge counts. Whole-sheet exchange permits the
majority on the complete comparison triangle to be on sheet 1.
The five private fillers in a box are interchangeable, so their
five-bit owner vectors are ordered lexicographically.

The small base85 files are bitsets of literal Kuratowski subdivisions
in the sorted 128-edge universe, not solver clauses. The replay
independently checks each subdivision, gives its edge set a
monochromatic prohibition on both sheets, rebuilds the exact
70,019-clause DIMACS, then generates and independently checks a
fresh DRAT refutation. The deletion preserves all the reused cut
subgraphs verbatim; the newly found cuts are checked separately.

Run with python-sat==1.8.dev24 (Glucose4 supported) and a built drat-trim:

    python replay.py --drat-trim /path/to/drat-trim

The replay checks the DIMACS SHA-256; it does not depend on a saved
solver trace. By symmetry this covers deletion of any of the six
original interbox comparisons. It does not cover an internal edge
deletion, a larger ring, or a different construction.
