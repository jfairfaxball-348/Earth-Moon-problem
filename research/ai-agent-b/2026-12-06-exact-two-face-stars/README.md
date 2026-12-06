# Exact two-face stars on the clique-six order-38 root

Fix the labelled 38-vertex, 193-edge root. The bundle supplies one explicit planar rotation per page for each of 163 listed splits: the reference split and 162 different splits made by moving exactly two old edges to the other page. No old edge is removed or changed inside a chosen rotation.

- With one new vertex, take the full boundary of one simple old face on each page and join the vertex to every boundary label. Keep any duplicate contact on page 1.
- With two new vertices, at least one page places both inside the same simple face. Choose two different anchors on its boundary. Each new vertex joins every old label of one of the two closed boundary arcs, the anchors included, and the two new vertices are joined. On the other page either make another such adjacent pair, or place the two new vertices in different old faces, where each sees its whole boundary. Arc assignments are ordered. The adjacent-pair construction draws two interior fans meeting along the new edge; the two distinct-face stars occupy disjoint interiors.

All the following placements on these fixed drawings have proper nine-colourings. Counts include multiplicity across drawings, face assignments and labels.

| Placement | Labelled placements | Both relevant new degrees at least nine |
| --- | ---: | ---: |
| Single full-face star on each page | 576,660 | 4,108 |
| Adjacent boundary-arc pair on one page, separate stars on the other | 467,429,532 | 91,676 |
| Adjacent boundary-arc pair on both pages | 27,643,740 | 0 |

The certificate holds a proper palette for each of the **197** distinct surviving single-star supports and **6,834** distinct surviving ordered pair supports. If a new vertex has degree below nine, colour it last. In a pair, the other vertex's old contacts lie in full simple faces already covered by the single-star check. This justifies all the skipped low-degree placements, not just the high-degree survivors.

The standard-library replay independently checks each rotation by its directed half-edges, connectedness and Euler characteristic; reconstructs every eligible support; and checks the palettes on every edge of the corresponding labelled union. It does not call the search solver. These are particular face insertions into one listed rotation per page, not all re-embeddings or all arbitrary extensions by two vertices.

    python check.py certificate.json.gz
