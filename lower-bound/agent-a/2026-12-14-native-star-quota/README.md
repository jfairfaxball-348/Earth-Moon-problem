# Native star quotas on a deliberately sparser board

Keep the actual 31-site induced board of [the 35/190 native fold](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/284d0a8794102bc9d5140e0432fc8e4d57ba5251/lower-bound/agent-a/2026-12-14-paired-native-folds/native-190.json) rather than trying to add another receiver to the near-saturated 37-site controls. This board has 150 edges, pages 75+75 and 24 units of Euler slack. The inherited 148-edge 9-chromatic donor is independently replayed as a chain of three Hajós factors, each K6 joined to a five-cycle. All full controls admit nine colours, so they are exactly nine-chromatic.

| Leaves around one real pivot | Sites / edges | Verified pages | Pivot degree | Euler slack |
|---:|---:|---:|---:|---:|
| 2 | 34/176 | 91+85 | 10 | 16 |
| 3 | 35/185 | 95+90 | 11 | 13 |
| 4 | 36/194 | 99+95 | 12 | 10 |

Every leaf has eight old contacts and one real comparison edge to the pivot. The pivot has eight old contacts, and all leaves remain pairwise nonadjacent. The three-leaf stage preserves every edge and page from stage two. Stage four keeps every edge and moves only the contact 11–32 between the pages. All three graphs are K8-free. Each has a saved proper board word that does not extend; deleting **any one** of its two, three or four real comparison edges restores exactly one extension of that very word. The scope is the saved board word, not the entire graph.

## Exact rule for this architecture

For one proper old word, let L be the pivot's set of available hues and give each leaf its set of hues not used by its own old contacts. Since each leaf has eight contacts, its list is nonempty. A proposed pivot hue survives precisely when no leaf has that hue as its **unique** available choice. Thus the whole star fails exactly when the leaf singletons cover L. If there are r leaves and all r comparisons are necessary for that word, the leaf lists must be r distinct singletons and L must be exactly their set. Conversely that condition makes each comparison indispensable. This is useful because it suggests a quota to route before trying to force every old mode.

The star uses r+1 sites and 9r+8 edges, consuming 3r+2 units of Euler slack. It has one connected exterior with a genuinely higher-degree pivot; it is not an independent satellite bank, terminal K9-minus-edge construction, shared-anchor switch ring or all-degree-at-most-nine exterior. No exact-ten target is posted.

Run `python replay-star-ladder.py` for the donor joins, both rotations at every stage, the full nine-words, and all one-comparison deletion counts. New leaf seats were generated from actual face pairs; SAT supplied fixed-word models, not any assertion of non-nine-colourability.

A fifth leaf cannot simply be placed in the saved four-leaf rotations: among all pairs of faces containing pivot 32 on at least one page, the union exposes at most **seven** original board vertices, but such a leaf needs eight. The replay verifies this exact fixed-chart aperture obstruction. It is not a result about re-embeddings or the graph itself.
