# One-extra-edge arithmetic excludes a real sparse double-apex target

This tests the 27/106 nonclique, native rank-eight donor from the earlier sparse-donor census. Its two actual planar sheets are retained. Adjoin two adjacent universal vertices. The result is a K9-free **29/161** graph of exactly ten colours: the old private graph uses eight, and the adjacent apices each require a distinct new colour. The supplied ten-word and independent seven-colour UNSAT check verify that claim. Unlike the plain K5+C5 double apex, the target fits the Euler bound, and the two small hereditary density screens did not immediately exclude it.

## Exact geometric exclusion

If the actual graph split into two planar layers, complete each to a triangulation on the same labelled 29 vertices. Together the triangulations have 162 edge **instances**, exactly one more than the 161 actual edges. The extra may be an actual edge duplicated in the other book, or a non-input edge in either book. There is no exclusion of cross-side completions.

The CNF chooses both books, insists on covering the actual graph and on exactly one extra incidence, and bounds each book by 81 edges (so both have exactly 81). It further requires minimum degree three and two distinct literal triangles incident to every edge, both essential conditions in a simple triangulation. A triangle with two non-input edges cannot occur because there is only one extra incidence. For every remaining triangle the generator uses a witness variable implying all three edges on that book. The generator does **not** assume these local conditions are sufficient for planarity; their certified inconsistency is enough.

The generator emits 19,135 variables and 219,161 clauses. The checked trimmed DRAT uses 23 lemmas. A native 13/65 control obtained by deleting one edge from two known 13-vertex triangulations passed the encoding with the same labelled sheets supplied as completions (swapping the sheets if necessary for the symmetry pin). No planarity heuristic or search timeout enters the exclusion.

This is an exclusion of **one** rank-eight donor after adjoining two adjacent universal vertices, not a theorem about double apices in general. The native body is still available for distributed, non-universal contacts such as the Hall rims.

Reproduction:

```sh
python verify_and_encode.py
drat-trim double-apex-compact.cnf nonbiplanar.drat -I
```

The first command uses NetworkX and PySAT. Expected CNF SHA-256: 491dba879a05d2178236d2e10e4ee218993a79d7a763dbc1bd84d82fff6b0250. The second command reports VERIFIED.
