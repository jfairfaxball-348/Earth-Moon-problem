# Route C: planar plus a linear forest

Checks for route C of [PROOF_MAP.md](../../../lower-bound/PROOF_MAP.md), 17 December 2026.

The route rests on a lemma. Suppose C splits into a planar graph and a graph contained in a Hamiltonian cycle on V(C). Then C ∨ K₂ is biplanar, and χ₂ ≥ χ(C) + 2. Every linear forest lies in such a cycle, so the class is the graphs that are **planar plus a linear forest**, together with those that are planar plus a Hamiltonian cycle. Every graph in the class is 8-colourable, so the route needs a member with χ = 8. A member with χ = 7 would give a new structured proof of χ₂ ≥ 9.

[planar_plus_linear_forest.py](planar_plus_linear_forest.py) decides membership exactly. It uses lazy SAT with cycle cuts and Kuratowski cuts; the method is described in the file. It gave these results:

| Graph | n | m | χ | In the class? |
| --- | ---: | ---: | ---: | --- |
| K₆ | 6 | 15 | 6 | Yes |
| K₇ − e | 7 | 20 | 6 | Yes |
| Hajós(K₆,K₆) | 11 | 29 | 6 | Yes |
| K₇ | 7 | 21 | 7 | No, as the lemma requires: K₉ is not biplanar |
| Hajós(K₇,K₇) | 13 | 41 | 7 | No |
| K₂ ∨ Hajós(K₅,K₅) | 11 | 38 | 7 | No. It has exactly 4n − 6 edges, the most the class allows |
| K₁ ∨ Hajós(K₆,K₆) | 12 | 40 | 7 | No |
| The 2 graphs of the closed 13-vertex M1 window | 13 | 42, 43 | 7 | No |
| The 3 graphs found in the 14-vertex M1 window | 14 | 46 | 7 | No |

**Status of the answers.**
- Each "yes" comes with a split, which the script re-checks with NetworkX alone.
- Each "no" is a SAT verdict without a proof certificate.

**Why these graphs were tested.** The class is closed under induced subgraphs and has at most 4n − 6 edges. That limits the joins with seven colours:
- For K₃ ∨ D with D 4-chromatic, a 4-critical subgraph D′ of D may have at most |D′| + 3 edges. By Kostochka–Yancey only K₄ qualifies, and K₃ ∨ K₄ = K₇ is not in the class.
- For K₂ ∨ D with D 5-chromatic, a 5-critical subgraph D′ of D may have at most 2|D′| + 1 edges. By Kostochka–Yancey it then has at most nine vertices. Hajós(K₅,K₅) meets that bound exactly, and the table tests it.
- For K₁ ∨ D with D 6-chromatic, the budget allows D of any size. Hajós(K₆,K₆) has the fewest edges Kostochka–Yancey allows for a 6-critical graph on 11 vertices, and the table tests it.
- The five window graphs are the 7-critical graphs that [m1-below-19](../m1-below-19/) found on 13 and 14 vertices. They are not joins, and all are within the class's budget of 4n − 6 edges, with 3 to 4 edges to spare. Each contains two or four copies of K₆. The script reads them from that folder.

**Conclusion.** No member of the class is known to need seven colours. The first question for route C is whether one exists.

Run it with the repository venv in about two minutes:

```
.venv/Scripts/python.exe validation/lower-bound/route-c/planar_plus_linear_forest.py
```
