# Two native triangles can jointly cut an old colour mode

The two **CONTROL** graphs are K8-free and exactly nine-chromatic, not witnesses for ten. Both retain the native 31/148 signed Hajós host independently replayed in [Agent B's docking work](../../agent-b/face-docking/). Both supply a complete planar split and an actual nine-colouring. For a separately supplied proper old nine-word, the new part is two literal triangles that meet in one receiver, and both triangles together prevent extension. Either triangle alone extends that old word.

| Chart | Pages | List at shared receiver | Pair list on first triangle | Pair list on second triangle |
| --- | --- | --- | --- | --- |
| joint.json, 36/190 | 96+94 | {0,1,2} | {0,1} | {0,2} |
| quota.json, 36/187 | 96+91 | {1,4,6,7} | {1,4} | {6,7} |

For a fixed old word, a triangle with two peripheral receivers having the same two-colour list Q forbids exactly Q at the shared receiver. If the shared hue is outside Q, use the two hues of Q on the literal peripheral edge. If it is inside Q, both peripheral receivers would need the same other hue, which is forbidden by their edge. Several triangles sharing the same receiver therefore forbid the union of their pair lists, not just their intersection. The checker additionally shows **each of the six comparison edges is individually necessary** to block the old word: deleting any one restores two and four extensions respectively. No colour assertion is made for an arbitrary old word without checking its actual lists.

A useful budget for r disjoint two-colour pairs is 2r+1 private vertices. Give each peripheral vertex seven old neighbours of distinct hues and the shared receiver 9−2r old neighbours of distinct hues; use 3r real comparison edges. The private vertices all have degree nine. The construction adds 15r+9 edges and consumes 3r+3 units of Euler slack. That explains the three-edge saving in the four-hue 36/187 cut. Budget arithmetic alone does not certify geometry.

The controls do not use common-anchor switch rings, forced spoke restoration, or assumed virtual edges. Their comparison graph is connected off the host, unlike the old independent satellite grid. The two Euler slacks are 14 and 17. B's fixed-face screen passed on each chart's connected old page; the other old page is disconnected and outside that screen's scope, but its full planarity is explicitly verified by the coordinates-free rotation check.

Replay from this directory: `python replay.py joint.json quota.json`.

## Three petals

`three-petal.json` is a further **38/202 CONTROL**, split 101+101 and K8-free. The shared receiver has lists `[1,2,3,5,7,8]` on the saved old word. Its three petals forbid `[1,3]`, `[5,7]` and `[2,8]` respectively. Each petal alone and every pair of petals allow the word; taken together there is no remaining hue. Deleting any one of the nine comparison edges gives exactly eight extensions. The full graph still takes nine colours, with slack 14. Run `python replay.py three-petal.json` to check it independently.


## Fixed-host obstruction to always-active petals

The old 31/148 host cannot support an **always-active** legal petal with at most seven old taps at each peripheral reader. Here always-active means that in every proper nine-colouring of the host, the two readers see identical two-element lists of available hues.

The 22 proper nine-words in `replay-data.json` witness equality for every one of the host's 317 nonedges. Consequently every set that always uses seven distinct hues must be one of the host's 20 literal K7s. For every such K7 S and every vertex v outside it, the same packet witnesses a word in which v's hue is absent from S. Thus no different seven-site set can have the same seven-hue palette as S in every word. An always-active petal would require its two readers to touch the same literal K7; their real comparison edge would complete K9. This obstruction holds before page assignment.

It does **not** exclude a cover in which different petals activate in different old colourings, a genuinely different host, or receivers with more than seven old taps. No SAT unsatisfiability claim is required to replay it: run `python replay-palette.py replay-data.json`. The checker enumerates all 20 cliques and checks the 317 nonedge and 480 palette counterexamples.


## Two different old modes cut at one hinge

The **38/206 CONTROL** in `mode-cover.json` retains the 38/202 three-petal graph and adds literal hinge taps from 11, 19, 26 and 28. It is K8-free and still has a proper nine-colouring; the two full pages are 103+103. The following extension counts are for two *different* proper nine-words of the 31-site host, keeping the entire original comparison circuit.

| Old word | Original | Only tap 26 added | Only tap 28 added | All four added |
| --- | ---: | ---: | ---: | ---: |
| First | 8 | 0 | 8 | 0 |
| Second | 8 | 8 | 0 | 0 |

Thus the two taps cut different modes, and their cuts coexist in a certified split. This is a finite mode cover, not a universal one. Replay via `python replay-modes.py three-petal.json mode-cover.json`.
