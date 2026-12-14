# Any one connected degree-nine exterior on two fixed boards

This strengthens Agent A's [rooted extension and single-cycle gates](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/b5aca02d1c7da38664941b446a1a5f3f73b0cc74/lower-bound/agent-a/2026-12-14-native-correlated-bridges). It excludes **all** connected low-degree exteriors on the same two labelled boards, not only a pair, tree or unicyclic exterior.

## Theorem

Let H be K8-free. Suppose:

1. For every nonadjacent pair of H, some proper nine-colouring of H makes that pair equal.
2. For every maximal clique S of H and v outside S, some proper nine-colouring assigns v a hue absent from S.

Let G contain H as an induced subgraph, and let the exterior J=G−H be nonempty and connected. If every vertex of J has degree at most nine **in G**, then G has a proper nine-colouring or contains K9.

## Proof

For any proper nine-word of H, give a vertex of J the hues not used by its old neighbours. The list size is at least its degree in J. If any vertex has total degree below nine, or has two nonadjacent old neighbours, some old word gives that vertex strict surplus (by hypothesis 1 in the latter case). Root a spanning tree of J at this vertex and colour children before parents. The nonroots always have an uncoloured parent; the root has surplus. Thus suppose every exterior vertex has total degree nine and its old neighbours form a clique. In particular J has minimum degree at least two, because an old clique has size at most seven.

By the classical Borodin/Erdős–Rubin–Taylor [degree-choosability theorem](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i3p29), J is colourable from these lists unless every block is a clique or an odd cycle. In that case select an endblock (or the only block). It is not a bridge, because a bridge endblock would supply a vertex of degree one. Its noncut vertices are connected within the block, so if two of their old supports differ there is an adjacent pair of noncut vertices x,y with different supports. Their internal degrees agree, since their degrees are those in the same clique or cycle. Their old supports thus have equal size. Take v in the support of y but not x. Hypothesis 2 separates v from a maximal clique containing x's support when that maximal clique excludes v; if it contains v, v is adjacent to the entire support and every old word separates it. Either way we can choose an old word making the equal-size lists at x and y different.

Precolour x with a hue unavailable to y. Since x is not a cut vertex, J−x is connected. After removing x and forbidding its hue at its neighbours, the remaining lists still meet their new degrees and y has strict surplus. Apply the rooted greedy argument again.

It remains that all noncut vertices of the endblock have identical old support. In a clique K_s endblock choose s−1 noncut vertices. Their common old clique has size 10−s, giving K9 together. For an odd cycle, choose two adjacent noncut vertices; their common old support has size seven, again giving K9. This is exhaustive.

## Verified board instances and static colour gate

A's saved proper words already certify both hypotheses on the **35/188** packed fold and the **35/183** quota fold. The stronger palette check uses all maximal cliques, not just the twenty seven-cliques per board:

| Board | Proper words in combined packet | Maximal cliques | Clique/outside-site tests |
|---|---:|---:|---:|
| 35/188 | 64 | 64 | 1865 |
| 35/183 | 59 | 62 | 1828 |

The packet and standard-library checker are under [the static solver tools](../validation/lower-bound/solver-verdicts/). Run `python degree_nine_gate.py` there to replay the board certificates and fixtures. Run `python prescreen.py degree-nine TARGET.json` for a labelled graph with its first 35 vertices equal to one of these boards. Results are `NINE_COLOURABLE_THEOREM`, a literal `CONTAINS_K9` certificate, or `OUT-OF-SCOPE`. No geometry verdict or archived ledger entry is changed. This argument gives no extension guarantee for disconnected exteriors (different components can require different old words), different boards, or a vertex of total degree at least ten.
