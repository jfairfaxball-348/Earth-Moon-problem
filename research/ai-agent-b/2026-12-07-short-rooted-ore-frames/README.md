# Route contacts for the available planar slots

These 65-label exact-ten targets use a six-step Ore frame and keep a literal 17-label guarded module. Their larger two-page drawings still use separate representatives for some target labels and take nine colours.

| Target labels/edges | Actual labels | Actual page edges | Target's two-page Euler slack |
| --- | ---: | --- | ---: |
| 65/376 | 82 | 194 + 182 | 2 |
| 65/377 | 79 | 199 + 178 | 1 |

Both targets pass the induced Euler screen. Neither is a witness. Their surviving seams accommodate the small completion footprints below on every tested minimum separator and single-vertex neighbourhood cut of size at most six.

## Enforce disjoint completion footprints on a cut

Let (S) separate the target. In a triangulation with no edge between the components of (G-S), there is a cycle on (S): the boundary modulo two of the triangles touching one component is nonempty and has even degree, with all its edges on (S). A layer at its planar edge maximum therefore uses a cycle of actual separator edges.

A layer one edge short can be completed by one edge (xy). If the completion preserves the separator, the same argument requires either a cycle of actual separator edges or two consecutive actual separator edges on a cycle that needed its closing edge. If (xy) bridges components, the other vertices (s,t) of its two incident triangles both lie in (S), since all four spokes were present before adding (xy). Removing (xy) leaves a face (x,s,y,t). If (st) is absent from the layer, add it in that face instead and use the separator-preserving case. If it is present, the diagonal (st) and all four spokes must already occur in that layer. Thus one of these three footprints is necessary.

For a deficit split between the two layers, no actual edge can appear in both footprints. For a layer two or more edges short, use no footprint requirement. This gives an exact obstruction if every possible deficit split fails; it gives no positive guarantee if a pair of footprints fits.

The comparison graph **58/335** has only one unused slot between its pages. Its separator ({1,35,41,43,44}) forces the unique saturated-layer triangle ({1,43,44}). Every possible one-short footprint uses an edge of that triangle. This rules out biplanarity even though all induced Euler caps passed. The two 65-label designs avoid this bottleneck in the tested cuts while preserving the source module.

The additional separator-preserving screen asks if both completion cycles fit the slack without crossing the separator at all. That is a design preference, **not** an unrestricted exclusion.

Replay: `python check.py` (NetworkX).
