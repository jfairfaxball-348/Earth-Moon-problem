# A triangulated four-ring on the old clique-six root

Use the same 163 labelled old-page drawings. In a simple old face on a primary page put a cycle of four new vertices and one of its two diagonals. Four distinct anchors divide the old boundary into closed arcs, one full arc joined to each new vertex. Number the new labels along the ordered primary arcs. On the other page partition the four new labels into groups, using a distinct simple old face for each group. A group of size 1, 2, 3 or 4 is respectively a full star, adjacent arc pair, triangular ring, or triangulated four-ring. For two four-rings page 1 is primary; the other ring may permute the four labels freely. Keep duplicate edges on page 1.

| Group sizes on the other page | Labelled placements | All four new degrees at least nine |
| --- | ---: | ---: |
| 1+1+1+1 | 123,438,025,776 | 1,457,483 |
| 1+1+2 | 89,758,554,864 | 1,216,966 |
| 1+3 | 1,375,346,016 | 0 |
| 2+2 | 5,338,248,816 | 7,294 |
| 4 | 4,028,832 | 0 |

The new vertices induce either a K4 or a K4 minus the missing primary diagonal. Each has at least six old neighbours to survive; a vertex on the missing diagonal needs seven. If all four new vertices are in one old face on both pages, their degree sum is at most B+C+8+12, where B and C are the two old face lengths. On the listed drawings this is always below 36.

Each of the **441,134** different surviving ordered supports extends the **same old palette** as the [triangular ring proof](../2026-12-06-exact-triangle-face-rings/README.md). The independent replay uses Hall's condition for four distinct colours. If there is a missing diagonal, it also tests giving its two endpoints one shared colour; that is Hall's condition on three lists with their intersection as one list.

When a new vertex has degree at most eight, remove it and colour it last. On a page where it occupied an arc sector, give that sector's old boundary to a neighbouring sector. The remaining sectors can then be completed as a full star, adjacent arc pair or new triangle as their size dictates. This only adds edges to the reduced graph. The earlier triangular-ring result therefore covers the low-degree case. The replay here checks the high-degree list-colouring step and uses that earlier exact result for the rest.

    python ../2026-12-06-exact-triangle-face-rings/check.py ../2026-12-06-exact-triangle-face-rings/receipt.json ../2026-12-06-exact-two-face-stars/certificate.json.gz
    python check.py receipt.json ../2026-12-06-exact-two-face-stars/certificate.json.gz

This is a construction closure for the stated old drawings, not all four-new-vertex extensions or all embeddings.
