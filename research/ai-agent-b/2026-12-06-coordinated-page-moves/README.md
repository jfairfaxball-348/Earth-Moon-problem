# Coordinated transfers of old edges between pages

A pair of old edges can sometimes change pages together even though **neither can move alone**. We enumerated every pair of distinct old edges on four fixed labelled page pairs: 33,180 pairs in total. Of 533 legal simultaneous transfers, 68 contain one individually blocked move, and five contain two.

| Root | Vertices | Edges | Edge pairs | Legal, zero blocked | Legal, one blocked | Legal, both blocked |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 38 | 193 | 18,528 | 132 | 14 | 1 |
| 2 | 21 | 100 | 4,950 | 98 | 21 | 1 |
| 3 | 21 | 99 | 4,851 | 87 | 10 | 2 |
| 4 | 21 | 99 | 4,851 | 143 | 23 | 1 |

A transfer sends an edge to the opposite page; it changes no graph adjacency. A transfer is blocked individually if that insertion makes its receiving page nonplanar. Same-direction moves cannot remove such a blocker. In an opposite-direction pair, if inserting one edge alone gives a particular literal nonplanar subgraph, then the other transferred edge must belong to that subgraph: otherwise it would survive the swap. For a pair with two blocked moves this condition applies in both directions.

The archive records a literal subgraph for each individually blocked move. The independent verifier checks each obstruction, recomputes planarity for every allowed single move and checks the remaining pair cases exactly. For two individually allowed moves in opposite directions, legality follows directly by deleting an edge from each of the two separately planar insertions.

**Replay:** Run **python verify.py** with NetworkX. It verifies the four page pairs, every classification count and the five actual coordinated pairs in **evidence.json.gz**. The old graph is unchanged, so none of these moves alone changes the chromatic number. They open page assignments that a search restricted to individually legal moves would miss.
