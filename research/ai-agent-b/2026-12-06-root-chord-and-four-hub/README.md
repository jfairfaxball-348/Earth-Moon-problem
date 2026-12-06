# Two new vertices with unrestricted admissible old chords

This checkpoint verifies a finite biplanar extension statement. All **old edges keep their original page assignments**, but no embedding of a page is prescribed. A possible new edge can be assigned to either page that admits it.

- On three labelled 21-vertex roots, every extension by **up to two new vertices**, even allowing **any number of missing old-old edges** to be added, is nine-colourable. Each root has four scopes: no new vertices, one new vertex, two nonadjacent vertices and two adjacent vertices.

The certificates work by checking every individually admissible edge placement, maintaining the old page assignments, and adding necessary colour and planarity clauses. The colour clauses consider every template-compatible palette on the added vertices. A newly added edge between old vertices can invalidate such a palette too, if its endpoints have equal old colours. Literal geometry obstructions include unavoidable nonplanar subgraphs and directly checked nonplanar edge bundles. If a minimal extension fails nine-colouring, each of its new vertices has degree at least nine. Hence that degree restriction does not exclude any minimal counterexample.

**Replay:** Run **python verify.py** with NetworkX and Python-SAT. The replay re-enumerates admissible placements, checks the geometry statements and old palettes, and verifies that each necessary placement formula is unsatisfiable. It independently checks that all required template isomorphism classes occur. **python verify.py --checker /path/to/drat-trim** checks the archived external proofs as well. The archive keeps hashes for the largest checked traces instead of duplicating large proof files; in those cases the same command generates a fresh trace from the independently rebuilt formula and checks it.

These are finite named-root exclusions; the proof does not address switching the page of an old edge or adding more than two vertices.
