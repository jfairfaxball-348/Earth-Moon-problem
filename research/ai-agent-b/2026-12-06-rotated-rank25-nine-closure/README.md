# Nine-colouring proof for two rotated edit neighbourhoods

These are the two selected controls in the [rotation-patch checkpoint](../2026-12-06-rotation-patch-alpha-controls/README.md), with 27 and 28 vertices and 17 and 80 independent four-sets respectively. Both actually need **exactly eight colours**, not nine: the archive gives a literal eight-clique and a proper eight-colouring for each. It gives the same certificate for a separate 27-vertex label-quotient control.

On each of the two selected roots, every biplanar graph obtained by the following edits has a proper nine-colouring:

- Keep every old edge in its original page unless you delete it. Delete up to two old edges, chosen only from the specified pool of 25.
- Insert up to seven old nonedges, each assigned to at most one page.
- Allow arbitrary re-embedding of both pages.

The 25-edge pool minimizes the original independent-four sets that would be created by a single deletion; for the order-27 root a newly independent triple containing the specified anchor receives weight eight. Ordered endpoints break ties. The checker recomputes the pool. The proof itself does **not** assume any bound on the edited graph's independence number.

| Root order | Checked nonplanar cuts | Nine-colour palettes used in the obstruction | External replay |
| ---: | ---: | ---: | --- |
| 27 | 1,805 | 70 | Verified |
| 28 | 2,174 | 65 | Verified |

A graph with no proper nine-colouring would have to break each of the displayed palettes, while also avoiding every planar obstruction. The independently regenerated ordinary CNF expresses that necessary combination and is externally refuted. This says nothing about an old deletion outside the pool, more insertions, transfer between pages or added vertices.

    python -m pip install networkx python-sat
    python check_eight.py exact-eight.json.gz
    python check.py check controls.json.gz --out /tmp/rotated-ranks --checker /path/to/drat-trim
