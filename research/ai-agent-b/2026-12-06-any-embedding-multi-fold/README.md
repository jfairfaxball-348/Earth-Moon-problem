# Up to six simultaneous identifications with unchanged old pages

Fix either the labelled 38-vertex two-page root used here,
or one of the eight displayed 41-vertex balanced-join roots.
Choose a nonempty matching of at most six **nonedges** and
add each selected pair as a temporary edge on **both** pages.
Allow arbitrary re-embeddings of those augmented pages. If
both remain planar, contract all the temporary edges, drop
loops and duplicate copies, and take the union. **Every such
quotient of these nine labelled inputs is nine-colourable.**
This scope does not include arbitrary old-edge transfers or
identifications that are not realizable simultaneously by both
augmented pages.

The evidence uses a necessary exact geometry filter. A
single nonedge excluded from the matching has a literal
Kuratowski subdivision in one augmented page. A group
conflict has a literal subdivision using a subset of the
selected temporary edges. Both survive any alternative
drawing of that page. The independent verifier suppresses
degree-two vertices and checks each obstruction is a
subdivision of K₅ or K₃,₃.

A proper nine-colouring of the original union lifts to a
proper colouring of a quotient whenever both endpoints of
each contracted pair share a colour. Therefore any putative
non-nine quotient must choose a differing pair for **every**
literal palette in the archive. The small independent branch
replay tests this condition while honoring vertex-disjointness,
the pair cap and the literal geometry conflicts. All nine
scopes close, including the 38-label one with 31 individually
eligible pairs and 471 simultaneous placement conflicts.

```sh
python3 verify.py evidence.json.gz
```

This verifies bounded matching contractions, not arbitrary
vertex identification or a new Earth–Moon bound.
