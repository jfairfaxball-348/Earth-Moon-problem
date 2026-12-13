# Six and seven distinct port colours on drawn graphs

## Two actual seam vertices, six readouts (18 vertices, 86 edges)

Start with the nine-chromatic Sulanke graph D = K6 joined to C5 (labels 0–10). Put in a control p = 11 adjacent to every vertex of D except u = 0 and v = 6. The old edge uv is real. Glue a K8 along uv, with six new readout vertices. The two disjoint planar sheets contain 45 and 41 edges; their rotations include every actual edge.

In every nine-colouring p must match u or v: D uses all nine colours and p sees all its other sites. The six readouts form a real clique and avoid both u and v. Hence p and the six readouts have seven distinct colours. Both pin choices for p occur in explicit nine-colourings. Deleting u and v separates the control from all six readouts even in the union of the two sheets.

## Three actual pins, five readouts (17 vertices, 83 edges)

This construction extends the Agent A/B quiet fork and the previous real comparison. It uses one copy of D with labels H = {0,1,2,5,6,7}, W = (8,9,10,11,12). The old control p = 4 sees all of D except the triangle S = {1,6,11}. The five readouts {3,13,14,15,16} form a real clique and all see S. Thus p has a colour in S and differs from all five readouts; the six ports have six distinct colours. On either sheet, deleting {0,1,2} separates p from all five readouts. This is a per-sheet separation, not a claim about connectivity of the union.

Both graphs are exactly nine-chromatic, not lower-bound witnesses. The useful construction is a comparatively large bank of distinct actual port colours on the far side of a narrow geometric interface. The two-pin control retains both choices, so excluding either choice needs a genuinely new constraint, not an assumption about the certificate.

Run `python -S verify.py` for the two planar partitions, proper nine-colourings and exact adjacency premises of the colour arguments. This checker uses only the Python standard library.
