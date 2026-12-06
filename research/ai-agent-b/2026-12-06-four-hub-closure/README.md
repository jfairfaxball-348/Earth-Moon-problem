# Four added vertices on a fixed 21-vertex root

Every extension of this labelled 21-vertex, 99-edge root by at most four new vertices has a proper nine-colouring, provided the old page edge sets are unchanged and there are no newly added edges between old vertices. Either embedding of a fixed page may vary. Added edges may meet old vertices and one another and use either admissible page.

This archive covers all 11 isomorphism classes of the graph on four added vertices. The [smaller-extension certificates](../2026-12-06-hub-extension-master/README.md) for the same root cover zero to three. A minimal failure of nine-colouring must have degree at least nine at each added vertex, because a smaller extension can be coloured and a lower-degree extra vertex then coloured greedily.

The proof enumerates all individually possible placements and adds necessary degree, density, palette and geometry clauses. Each recorded nine-colouring of the old graph gives a clause for each proper assignment to the new vertices: a non-nine-colourable union would have to include an edge that makes that assignment improper. Geometry clauses exclude cited literal nonplanar subgraphs, including contracted-hub cuts that were checked again as literal nonplanar edge bundles on the inherited page. All 11 ordinary placement formulas were independently rebuilt and externally refuted. The complete K4 template required the longest proof check and is included, rather than treated as a timeout.

**Replay:** Run **python verify.py** with NetworkX and Python-SAT. It reconstructs and verifies the placement clauses, checks coverage of all 11 templates by testing edge sets up to all permutations of four vertices, and verifies unsatisfiability. **python verify.py --checker /path/to/drat-trim** additionally checks the available DRAT traces or regenerates large traces from the independent formulas. Hashes identify the original independently accepted traces, including the largest one.

This is a finite result for the supplied page pair. It does not address moving old edges, adding old-old edges, or arbitrary roots of the same order.
