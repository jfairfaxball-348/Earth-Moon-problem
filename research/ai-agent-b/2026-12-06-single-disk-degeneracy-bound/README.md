# Peeling bound for two-degenerate growth into one old disk per page

Keep the old edges of the 38-vertex clique-six root, with at most two old edges transferred between pages. Take a simple old face on each page, with boundary lengths B and C that satisfy **B+C ≤ 11**. Place all new labels inside the selected face on each page. Allow arbitrary contacts that are drawn inside the respective faces, and suppose the graph induced by the new labels is **2-degenerate**. Then the union has a proper nine-colouring. There is no limit on the number of new labels. This includes every matching, forest and outerplanar graph on the new labels that fits the stated disk geometry.

**At least three new labels.** For r labels in a disk bounded by a simple cycle of length B, Euler's bound allows at most 3r+B−3 edges incident with new labels, counting an interior edge once. This bound also applies to disconnected placements, by adding edges inside the disk before using Euler's formula. Add the two page bounds. The sum of the new degrees counts each new-new edge one further time. A 2-degenerate graph on r≥2 vertices has at most 2r−3 edges, so the sum of new degrees is at most

    6r + B + C − 6 + (2r − 3) ≤ 8r + 2.

For r≥3 this is below 9r. Some new vertex has degree at most eight.

**Two new labels.** In a single page their old-neighbour lists overlap in at most two old boundary vertices. Otherwise delete the old graph outside that boundary, and put an auxiliary vertex in the exterior, joined to the three shared old neighbours. The two new vertices and this exterior vertex would give a planar drawing of K3,3, which is impossible. There are therefore at most B+2 old-new incidences in the first page and C+2 in the second. The one possible new-new edge gives two more incidences, so the two degrees sum to at most B+C+6 ≤17. Again one can be coloured last.

Peel and repeat; 2-degeneracy is inherited by induced subgraphs. With only one new label left, use the [arbitrary-embedding one-star result](../2026-12-06-all-drawing-single-stars38/README.md) on this old split. Restore the removed labels in reverse order, avoiding at most eight colours at each step.

The length condition holds for every choice of simple faces in the 163 supplied rotations in the [two-face atlas](../2026-12-06-exact-two-face-stars/README.md). The checker reads those rotations and verifies just this numerical hypothesis. The proof also applies to any other old embeddings that meet the stated bound. New labels spread over multiple old faces are outside this result.

    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz
