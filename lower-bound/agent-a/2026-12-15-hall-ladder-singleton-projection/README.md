# Whole-colour-class projections of five Hall controls

The singleton criterion of [A #1431](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1431) extends to the previously archived critical donor edge/path and four-factor clique ladder. The graphs and their planar layers are unchanged.

| Fixed old donor | Archived receiver assembly | Old sites with verified whole-graph singleton templates | Exact nonempty old hue classes in each control |
|---|---|---:|---:|
| 37/192 | A's 39/211 literal edge; B's 40/219 tapped path | 37 in each | 20,234 |
| 41/197 | 43/217 pair; 44/227 triangle; 45/236 four-clique | 41 in each | 59,075 |

For every marked old vertex v the bank gives a proper 9-colouring where v alone has hue 8 **in the whole graph, not merely on the old sites**. For any nonempty independent set I of old sites choose v in I and recolour exactly I to hue 8, leaving everything else unchanged. No neighbour of I outside I already has hue 8, so this is proper. Conversely any old hue class must be independent. Thus all five projections are exactly the independent-set families of their respective old donor. The verifier checks 197 singleton words, then counts independent sets by the elementary deletion recurrence; it does not enumerate full colourings or assume any heuristic score. It intentionally does not claim that two colour classes can be specified simultaneously.

This stresses why a ladder of strict cuts on *fixed* old words is not progress on this whole projection. New attempts should eliminate a joint palette relation, or prove a real restriction on a regenerable old class; do not just score isolated old words. No new graph or solver job is asserted here.

Run `python replay-projection.py critical-coupled.json critical-bridge-subdivision.json cross-factor-pair.json cross-factor-triangle.json cross-factor-tetrahedron.json` using:

- [A #1427 packet](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/24e72165d10a44887731ffe8564cb21c92ae03ab/lower-bound/agent-a/2026-12-15-critical-donor-dual-hall/critical-coupled.json)
- [B #1428 packet](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/4be4855f3c1fa59022e0a8a36e8740c6ad04f51e/lower-bound/agent-b/native-hall-quotients/critical-bridge-subdivision.json)
- [Three A #1425 ladder controls](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/265151e58ddf64909c28e876c8f71ee7c5790dc2/lower-bound/agent-a/2026-12-15-native-ten-contact-coupling)
