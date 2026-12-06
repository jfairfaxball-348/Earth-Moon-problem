# Up to three old vertex identifications cannot increase the bound here

Take the fixed 38-vertex, 193-edge clique-six root. Impose up to three equalities of pairs of old labels and identify labels transitively. If no original edge has both endpoints in one final equivalence class, the resulting simple quotient has a proper nine-colouring. This result does **not** assume that the quotient is biplanar.

Any equality of originally adjacent vertices would produce a loop, so the exact test starts from the 510 old nonedges. The verifier checks every archived colouring on every old edge and uses bit-set intersections to find a literal common old palette for the requested equalities. If no palette is found, it independently performs the transitive identification and checks for an old edge collapsed to a loop.

| Distinct equalities | Covered by an old nine-colouring | Would identify ends of an old edge | Uncovered |
| ---: | ---: | ---: | ---: |
| 1 | 510 | 0 | 0 |
| 2 | 125,904 | 3,891 | 0 |
| 3 | 19,994,373 | 1,984,247 | 0 |

An old proper colouring descends to the quotient exactly when it is constant on each identified class. The 13,128 literal old colourings therefore certify all valid cases. The result does not cover adding edges to a quotient, deleting old edges before identifying adjacent labels, or four or more equalities.

    g++ -O3 -std=c++17 check.cpp -o check
    python unpack.py palette-deck.json.gz ../2026-12-06-all-drawing-single-stars38/full.json.gz | ./check
