# Replace missing stars of a ten-clique by shared-donor virtual edges

Remove two disjoint stars of two edges each from a ten-clique. The literal graph no longer contains a nine-clique. Use one [shared-donor virtual triangle](../2026-12-06-shared-donor-virtual-triangle/README.md) at each star: the centre must differ from both leaves even though neither spoke is drawn. Together with the remaining literal edges, the ten host labels still require ten distinct colours.

This yields a **32-vertex, 173-edge** exact-ten target; removing three stars and restoring them virtually gives a **43-vertex, 237-edge** target. Proper ten-colourings are explicit. Unlike a separate copy for each missing edge, the two implications in each star use the same donor.

The archive gives actual drawable lifts preserving every edge of the two targets under a labelled quotient map. The 32-vertex target has a **34-vertex** two-page lift with only two excess labels; the other has a **46-vertex** lift with three. The split flags form exact negative clauses: every partial-equality pattern except all-equal has a literal proper nine-colouring (three and seven feasible cases respectively). Both planar pages replay independently. The targets after all identifications still have no certified two-page split.

    python -m pip install networkx
    python check.py
