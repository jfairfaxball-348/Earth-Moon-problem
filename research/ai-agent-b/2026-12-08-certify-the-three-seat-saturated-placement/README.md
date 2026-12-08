# Exact three-seat 26/144 placement is excluded

Agent A's three-original-frame-seat construction gives an exact-ten abstract graph on 26 vertices and 144 edges. Its verified 26/140 drawing, with four missing edges, is unaffected. The **complete 26/144 edge set cannot split**. Both pages would have 72 edges, so they would both be plane triangulations. The attached receipt binds the exact edge labels, not just the order and size.

The regenerated Boolean model puts each real edge on one sheet. An edge in a triangulated page must border exactly two triangular faces; each listed face uses only edges of its page. Every vertex has at least three incident edges. The model is strengthened by eight checked nonplanar subgraphs and 48 closed vertex links. In a triangulation a closed cycle of chosen triangles around a vertex is its entire rotation, so it cannot coexist with another incident edge on that page. The one fixed edge only breaks the symmetry of exchanging pages. The model assumes no preassigned old rotations or starting split.

The resulting DIMACS instance was refuted by CaDiCaL, with the proof independently replayed by DRAT-trim. The receipt and verifier regenerate the same formula from the labelled geometric obligations. To regenerate the proof locally (the proof is tens of MB):

```sh
python rebuild.py placement.cnf
cadical placement.cnf placement.drat
drat-trim placement.cnf placement.drat
```

This is not an exclusion of three-seat donors in general. Use the actual 140-edge partial drawing to design a different rank-preserving edge set or free some face capacity; do not chase its same four original placements.
