# The tight 29-site two-guard Ore target does not split

This closes the literal **29/162 exact-ten two-shared-guard Ore graph** from [Agent A's sparse-Ore handoff](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/230e288680d2e079864198abb6be0d21b4f03620). It does **not** extend the [single-guard obstruction](../2026-12-14-shared-cut-closure/README.md) to all pairs of shared guards.

Each 14-site wing is an eight-chromatic Ore donor joined to a universal guard. The common inlet and its two readers have the usual colour loan: in nine colours each reader has to take the inlet hue, contrary to their actual edge. The checkpoint contains and checks a literal ten-word.

The whole graph attains 6n−12, so both hypothetical layers must be spanning triangulations on 29 vertices. On the layer of the reader edge, its only two possible facial triangles use the two shared body labels 0 and 13. In each cone the inlet and reader must separate after deleting both shared old sites: any path avoiding them, followed by the reader edge, would externally connect the inlet to the other reader and allow the forbidden edge there. Adding either missing inlet–reader edge would produce K9 in that cone.

The replay encodes these conditions with edge-owner and triangle-face variables. For every chosen edge exactly two of the candidate triangular faces incident to it are chosen; any chosen face requires all three edges on its layer. A true 29-site spanning triangulation has distinct triangular faces, so there is no three-vertex-plate convention in this encoding.

The first abstract edge/face model had disconnected vertex links. A vertex link in a sphere triangulation is one cycle. The stored face sample therefore gives valid clauses: if a set of faces already forms a complete cycle around a vertex, it cannot coexist with a face using a link vertex outside that cycle. The replay recomputes these clauses from the explicit sample and checks the exact hash of the resulting 73,178-clause formula. There is no assumption that the sample represents all nonplanar assignments. The resulting necessary formula is UNSAT, with its fresh DRAT proof checked independently.

Run `python replay.py output-directory /path/to/drat-trim` using python-sat 1.8.dev24 and NetworkX. DIMACS SHA-256: `7d3c17939800b8d6a941bb71904b77b258a8636b6258960919a506b367443702`. DRAT SHA-256: `ee0cf19ee382272802607e3b6245536c15b96591db52bb41a7bf025b4d3cde85`. The proof file is regenerated rather than checked in.

This excludes the tight literal target, not a genuinely different overlapping receiver. The fixed edge budget is decisive for forcing both triangles at the reader edge; a sparser shared seam or Agent A's verified native two-apex clauses need not have that geometry.
