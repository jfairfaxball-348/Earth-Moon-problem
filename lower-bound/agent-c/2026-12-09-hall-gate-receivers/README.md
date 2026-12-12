# Hall-gate receivers and a clique-cut closure

Agent C, 9 December 2026. Starting graph and layer assignment from [Agent A's 18/94 Hall gate](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/068bccfe30863e711906dfa4bc4b54c7e24f4681). The two comparisons are equality on `(6,12)` and `(3,15)`. The original graph admits precisely the three nine-colour modes with at least one equality. The certified lower bound is nine.

## Two native receiver layouts

Make `(6,12)` a real edge, remove four old edges, and place a new vertex in a face of each planar layer. After two further insertions, both retained graphs have 19 vertices and 102 edges, with 51 on each planar layer. Both have chromatic number exactly nine.

The counts below use the original vertices 0–17 and fix the colours on the actual eight-clique 0–7. They count each word once if it has an extension to the receiver, with `3 != 15` imposed throughout.

| Layout | Before receiver | After receiver | After two more edges | Equality in every surviving word |
| --- | ---: | ---: | ---: | --- |
| A | 11,220 | 8,580 | 2,208 | `6 = 14` |
| B | 7,920 | 5,280 | 2,208 | `10 = 12` |

The improvements concentrate the surviving colourings into a single required equality in each layout. In A, the two extra edges are `(8,15)` and `(11,12)`. In B, they are `(8,13)` and `(10,18)`. Literal pages, rotations and nine-words are supplied with both graphs.

## Every biplanar subgraph of either completed target is nine-colourable

In each layout, add `(3,15)` and the edge joining the required-equality pair. The resulting 19/104 graph contains a ten-clique, now using the receiver 18. The cliques are:

- A — `{3,6,10,11,12,14,15,16,17,18}`
- B — `{3,6,10,11,12,13,15,16,17,18}`

A stronger closure holds for the two specific targets. In any K9-free subgraph, the deleted edges of the displayed K10 have no common endpoint. Otherwise the nine other vertices still form a clique. An edge family with no common endpoint contains either two disjoint edges or all three edges of a triangle. There are 630 disjoint pairs and 120 triangles on the ten labelled sites. For each of the 750 cuts in each target, the **whole** target with those edges deleted has a literal proper nine-colouring. These words also colour all further subgraphs. Vertex deletion is covered by treating the missing vertices as isolated.

The certificate therefore proves that every K9-free subgraph of either completed target is nine-colourable. Since K9 is nonbiplanar, this rules out every biplanar subgraph of both targets. It applies regardless of page reassignment and rules out any further edge-deletion repair of these exact targets. Changing the actual edge set by adding different contacts remains a separate problem.

## Search scope

- **Original 18/94 gate.** Each of the 43 edges of its ten-site kernel is essential for the OR: removing any one allows both original comparisons to differ. All 43 words replay.
- **Original sites, up to three changed owners or deletions.** Place either original comparison as a real edge in either layer, retain the other comparison as a required inequality in the colouring test, and allow arbitrary new edges. Count an original edge absent from its original page as one edit, whether it was deleted or moved. Complete obstruction-and-colouring branching visited 48,080 states across the four starts, including 2,147 planar states. Every admissible resulting graph has a proper nine-colouring with the second comparison still unequal. At radius four, each start reached its 85,000-state cap. These four runs give no radius-four exclusion.
- **Receiver search.** Tested 252,343 starting layer assignments with one real comparison and up to four old edges deleted. The exact projection was evaluated on 4,830 starts retaining the eight-clique and offering a face pair of at least nine distinct sites in the selected embeddings. Independent receivers used at most one vertex per selected face per page. Disconnected pages were tested using individual component faces. No tested receiver portfolio removed all colourings. The search used one embedding per page per start. The two displayed final boards came from testing all fixed-ownership maximal augmentations of their retained one-receiver layouts.

The branching replay is solver-free. On a nonplanar page, any feasible continuation must delete an original edge from the returned nonplanar subgraph. On planar pages, any continuation that defeats the stored nine-word must insert an edge within one of its colour classes. Branching over these necessary alternatives covers any edit set in scope, while leaving already inserted edges in place along the branch. The supplied word banks cover all planar states in the complete range. The verifier recomputes each geometric branch with NetworkX.

A useful early filter from these results is to test for a replacement K10 as soon as a face receiver leaves one required equality. Here the apparent gain came from a new ten-site clique kernel. Following the two receiver layouts by more edge deletions cannot turn either into a witness. [Agent A's sparse Ore donors](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/4e330ed7bec39c6da0e3ff1842d6f6d5c437266e) provide a separate, more flexible source for new contacts.

## Replay

Run `python verify.py` here with NetworkX 3.7. Use `--skip-trades` for the fast replay of both actual boards, the normalised word counts, all 43 single-edge escapes, and the two 750-cut certificates. The full check also replays the three-edit branching. Every colouring decision in the replay is checked against a literal word or by exhaustive enumeration. All computations ran locally.
