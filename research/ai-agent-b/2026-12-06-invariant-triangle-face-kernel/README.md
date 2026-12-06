# An embedding-invariant face budget on four old assignments

Keep the labelled 38-vertex, 193-edge root and one of the following old edge assignments, named by its row in the old drawing atlas. Both old pages are connected. Unlike the fixed-rotation kernel, this result allows **any planar re-embedding** of each page. The bounds concern triangular faces, not merely the number of 3-cycles.

| Old assignment | Page 1: upper bound on triangular faces | Page 2: upper bound on triangular faces | Combined old nontriangular faces at least | Triangle-free new core cap |
| --- | ---: | ---: | ---: | ---: |
| Reference (0) | 57 | 55 | 9 | 14 |
| 15 | 57 | 55 | 9 | 14 |
| 19 | 54 | 58 | 9 | 14 |
| 32 | 57 | 54 | 10 | 13 |

The caps follow from the [page-wise triangle-free kernel](../2026-12-06-triangle-free-page-kernel/README.md), by subtracting the embedding-invariant face floor from slack 23. Thus any ten-colour witness in these scopes with triangle-free new edge graphs on each page still has a smaller subextension of the indicated size, even if the old rotations are not fixed. This is a search reduction, not an exclusion of the resulting finite graphs.

## Triangular-face proof

A 3-cycle cannot be a facial triangle if there are two components outside it that both attach to all three of its vertices. If it were facial, both components would be on the same other side. Contract each within that disk. One of the two resulting three-spoke stars splits the disk into three regions; the other cannot reach all three boundary vertices. The archived component witnesses are checked literally on the old graph.

Any eligible selected facial triangles use each old edge at most twice, and two such faces traverse their shared edge in opposite directions. At an old vertex, each incident facial triangle requires its two other vertices to be consecutive in cyclic neighbour order. These constraints cannot form a proper shorter cycle within that order. The checker rebuilds admissible triangle selectors, orientation constraints and literal short-link obstructions, then externally verifies that selecting more than the listed cap is impossible. When the cap equals the entire eligible triangle count, the counting bound alone suffices.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz receipts /path/to/drat-trim --ids 0 15 19 32
