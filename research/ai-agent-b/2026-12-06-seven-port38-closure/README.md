# Complete seven-port closure on the 38-vertex root

Choose at most seven labels of the fixed 38-vertex, 193-edge root.
Insert any edges wholly within those labels, then delete arbitrary
edges or vertices. **Every biplanar result is nine-colourable.**

* **12,620,243** of the **12,620,256** seven-sets admit a literal
  proper nine-colouring that is rainbow on the marked set, so even
  the complete marked clique is properly coloured.
* For the other **13** seven-sets, an explicit K9-deletion certificate
  proves every K9-free subgraph of the fully filled host
  nine-colourable. This includes partial fills.
* Eight of the 13 are precisely the seven-subsets of original labels
  **{8, 19, 20, 21, 22, 23, 24, 25}**. There are five other marked sets.
  No unclassified cases remain.

The biplanar conclusion uses the hereditary obstruction K9
([Battle–Harary–Kodama](https://doi.org/10.1090/S0002-9904-1962-10850-7)).
The verifier checks every original palette and every marked set. In
each exceptional augmented host it checks actual clique edges and
branches on an omitted edge of a surviving K9. Every branch ends in
a palette whose clashes have all been deleted; further deletions
keep that colouring proper. Any smaller marked set can be extended to
a seven-set. No search-solver status is used in this replay.

    python3 verify.py evidence.json.gz

The bound is specific to supported insertions on this labelled root.
It does not cover adding vertices or insertions spanning eight or
more original labels.
