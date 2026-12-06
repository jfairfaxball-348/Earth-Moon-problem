# The saturated 12-label cycle-and-bank core is not biplanar

The graph obtained by joining a 5-cycle to a seven-clique with one edge deleted has 12 vertices, 60 edges and chromatic number nine. It is **not** biplanar. This is the induced core found inside the first exact-ten right quotient and its reflected counterpart; the exclusion depends on the core alone, not on the outer seam.

The 12 labels are a cycle 0–1–2–3–4–0 and bank 5 through 11, with the sole missing bank edge 10–11. Every cross edge is present. Because the graph is saturated, a putative split would give two 30-edge planar triangulations. Every selected edge on each page must belong to two distinct triangular faces. Enforce this with one variable for each possible triangular face of each page. Further necessary conditions are degree at least three, no K5 or K3,3 on one page, and no K4 with all four triangles selected as faces. The last condition holds because the four faces of such a K4 exhaust the sphere, leaving no room for other vertices in a connected triangulation.

We restrict to a lexicographically least split under graph automorphisms and page exchange. The least split has the first edge on the second page. In particular it satisfies the lex comparisons for the dihedral cycle generators, swaps in the five equivalent bank labels, and the transposition 10–11. All of these permutations are verified to preserve the literal graph.

The resulting necessary formula is UNSAT. The independently generated proof checks with an external DRAT verifier; no learned Kuratowski cuts, rotation limitations or timeouts are used as evidence.

In the [22-label exact-ten lead](../2026-12-06-near-saturated-boundary-budget/README.md), every edit outside the induced core leaves this obstruction in place. A single edge deletion anywhere still fails geometry: even if it hits the core, that core then has deficit at most one and uses at most three boundary labels. The boundary-corner budget requires total deficit at least two.

## Replay

    python check.py /path/to/drat-trim

Install python-sat first. The optional --save flag retains the formula and external proof.
