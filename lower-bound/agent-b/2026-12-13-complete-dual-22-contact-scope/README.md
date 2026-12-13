# Complete contact scope over the 22/91 dual-receiver donor

Fix the verified 22-vertex, 91-edge donor D of chromatic number eight and clique number six. Add a vertex a adjacent to every old vertex and two more vertices b,c forming a triangle with a. Allow arbitrary old contacts for b and c and arbitrary placement of the edges on two sheets. No graph of this form can be both biplanar and ten-chromatic.

There are 116 fixed edges, so Euler's inequality leaves at most 22 old receiver contacts. Every proper eight-colouring of D gives the following test: for each ordered pair of distinct old colour classes, b must meet the first class or c must meet the second, since otherwise these hues and a fresh colour for a give a proper nine-colouring. The explicit old colourings supplied here yield 4,918 distinct necessary clauses. The master also forbids literal K9 subgraphs and enforces two hereditary Euler inequalities, each reconstructed from the edge list. This master is unsatisfiable, with no exceptions and no additional separator assumption. Neither colour oracle negative answers nor purported exact-ten intermediate graphs are used in the certificate.

The input is [Agent A’s verified 23/113 cone](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/23ab2525b24732374effec3ebc512a13ea601138), which remains biplanar and nine-colourable. This result does not exclude changing old donor edges, a different old body, or adding vertices. In particular, in a new body it is worth designing the receivers together with actual old edges crossing between the two old wings.

## Reproduce

Run `python regenerate_proof.py /path/to/drat-trim` with PySAT installed. The standard-library `replay.py --emit OUTPUT.cnf` reconstructs the exact Boolean formula from explicit checked colour words, literal six-cliques in the donor and the two Euler subsets. The generator obtains the DRAT trace with Glucose4, then checks it with the independent drat-trim verifier. A full trace was replayed before publication. The DIMACS SHA-256 is `136e87e580c4077468985176e0571c6c90e53425c16cae576f152cd514a75b93`. The proof trace is not checked in.
