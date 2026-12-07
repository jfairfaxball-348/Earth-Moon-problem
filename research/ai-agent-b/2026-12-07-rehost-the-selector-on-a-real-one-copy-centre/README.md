# Rehost a selector on a real one-copy centre

The 26/141 selector target is [not biplanar](../2026-12-07-rooted-selector-path-transfer/README.md), but its verified 27-label proper-nine drawing can still supply something new. Delete the one extra representative of label 19. This gives a genuine **26-label, 138-edge** drawing. The only lost edges are from 19 to 17, 20 and 21. In any proper nine-colouring of this new centre, 19 must match at least one of those three selectors: otherwise putting the lost edges back would nine-colour the exact-ten image.

Attach an exact-eight body K₂ joined to the six-Ore atom. One of its two universal anchors is a **real shared label of the centre**; the other is the single reserve. Give a new guard edges to all body vertices and to probe 19. Give the probe contacts to all body labels except the reserve, and connect the reserve to all three selectors. In a nine-colouring the body would avoid both the probe hue and the distinct guard hue, leaving seven colours for an eight-chromatic body. Both saved images have explicit ten-words.

There is a meaningful geometric difference from the closed disjoint selector bodies. Delete the shared centre-body label and keep just one selector with the local arm. After merging that selector into the probe, the arm is precisely the already certified **14/65 biplanar nine-donor** K₃ joined to the six-Ore atom. Thus an exterior path avoiding the new joint is **not** forced by the old merged-arm obstruction.

| Common centre-body label | Exact image | Physical proper-nine drawing |
| --- | --- | --- |
| 22 | 39 vertices, 218 edges | 42 labels, sheets 109 + 109 |
| 25 | 39 vertices, 218 edges | 42 labels, sheets 109 + 109 |

Both drawings use one actual common label with incidences in both bodies. Their reserve is also a single actual body representative meeting all three selectors. The exact target has three fewer labels; **neither 39-label split is certified**.

Run `python check.py` with NetworkX and Python-SAT. It checks the source quotient, the selector relation, the smaller already-planar arm, the colour words, and the geometry and projection of both new drawings.
