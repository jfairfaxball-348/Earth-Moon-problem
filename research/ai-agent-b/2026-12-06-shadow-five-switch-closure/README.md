# The five-replacement shadow deck is closed

For every one of the ten labelled 21-vertex dense roots, replacing at
most five original edges and keeping a spanning 9-vertex-critical
body cannot produce a biplanar selective lift with a nonempty
independent shadow group. This is an exclusion of the specified
shadow construction, not of bare universal cones or of noncritical
repaired bodies.

The [neighbourhood bound](../2026-12-06-shadow-root-robustness/README.md)
closes up through four replacements and leaves 354 possible
four-vertex shadow profiles at five. Each one uses all five
insertions. Its nine-vertex union of old neighbours and four
distinct omitted labels determine every edit incident to the
shadow group, and all mandatory deletions are explicitly listed.

The independent replay packages the labelled roots, reconstructs
all 354 profiles, and checks exactly one of the following for each:

* **214 proper old eight-colourings.** Each colours the graph after
  all mandatory edits. Where one more original deletion is needed,
  the same colouring survives *every* such deletion.
* **140 dominated nonadjacent pairs.** These profiles use all five
  deletions as well as all five insertions, so the repaired old
  graph is completely specified. Its smaller neighbourhood is
  contained in the larger one. Deleting the smaller vertex,
  eight-colouring the remainder by criticality, and copying the
  other's colour would give a proper eight-colouring of the whole
  body. This contradicts spanning 9-vertex-criticality.

Run `python3 verify.py` using only the standard library. No solver
timeout or raw colourability claim is used.
