# C₅[K₃] with one more vertex joined to everything is not biplanar

*24 December 2026. Computer proof with a stored certificate and a separate checker. **Not independently reviewed.***

> **Theorem.** K₁ ∨ C₅[K₃] is not the union of two planar graphs. Deleting any one of its edges makes it biplanar.

C₅[K₃] is Catlin's graph: a five-cycle with each vertex replaced by a triangle. It has 15 vertices and 60 edges, every degree is 8, and it needs eight colours. It is biplanar. Joining one more vertex v to all of it gives 16 vertices and 75 edges, below the limit of 84. The larger graph has no K₉ and needs nine colours ([CLM-0033](../../../catalogue/CLAIMS.md)). None of the usual quick tests decides whether it is biplanar.

**Why it matters.** C₅[K₃] is the only 8-critical graph with maximum degree 8 that anyone knows. With this fact, the [addition to Theorem 4](../FOUR_HIGH_VERTICES.md#addition) can treat its induced copies exactly like K₈s: one independent set, containing any given high vertex, meets all of them. That is needed when there are six or more high vertices. With four or five, the main note excludes C₅[K₃] by hand.

**Earlier status.** Digvijay Patil's [repository](https://github.com/Volkopat/earth-moon-biplanar) lists the graph as probably not biplanar, unproven, and so did the lower-bound sessions here since S003. rStation papers [135](https://rstation.ai/problems/earth_moon/papers/135) and [136](https://rstation.ai/problems/earth_moon/papers/136) settle which 15-vertex graphs with independence number 2 and at most 59 edges stay biplanar when such a vertex v is added. This one has 60. rStation papers [13](https://rstation.ai/problems/earth_moon/papers/13) and [119](https://rstation.ai/problems/earth_moon/papers/119) give other non-biplanar graphs that lose this property when any edge is deleted. We found no earlier decision for this graph, but our search was short.

## The proof

Write M for C₅[K₃]. Suppose the edges are split into planar layers 1 and 2.

**68 cases.** Let S₁ be the set of vertices of M whose edge to v lies in layer 1. After swapping the layers, S₁ has at most seven vertices. Permuting the vertices of a triangle, and rotating or reflecting the five-cycle, are symmetries of M. So S₁ is determined by how many vertices it has in each triangle, up to rotation and reflection. That leaves 68 vectors.

**One formula for each case.** There is one variable for each of the 60 edges of M: which layer it is in. The clauses express conditions that every split must satisfy.

| Clauses | Reason |
| --- | --- |
| Number of edges | Euler's formula, for each layer with and without v |
| Order around v | The edges from v to S₁ leave v in some cyclic order. If a, c, b, d follow each other in it, layer 1 has no two disjoint paths a–b and c–d avoiding v. This is used for paths with one or two edges, and the same for layer 2 |
| First in its class | Among splits that are equivalent under the symmetries preserving S₁, we look for the first one |
| R cuts | Certain edges in layer 1 and certain edges in layer 2 allow the seven vertices outside a set A of eight to be contracted into A, separately in each layer, so that A becomes a K₈. Together with v that is a K₉, which is not biplanar |
| S cuts | Certain edges of one layer form a nonplanar graph with the edges from v in that layer |

The R and S cuts are stored in [cuts.txt.gz](cuts.txt.gz), one from each symmetry class. An R cut holds in every case, an S cut only in the case where it is listed. In each of the 68 cases the clauses are contradictory.

**Deleting an edge.** Up to symmetry there are three kinds of edges: inside a triangle, between two triangles, and at v. For each kind the checker contains a split of the remaining 74 edges into two planar graphs. ∎

## Check it

```
python3 check_catlin_cone.py cuts            # every stored cut, from its definition: 8 seconds
python3 check_catlin_cone.py control         # splits of the graph with one or more edges deleted: a few minutes
python3 check_catlin_cone.py 3,3,1,0,0       # one case: 1 to 25 minutes
python3 check_catlin_cone.py all 4           # everything, four cases at a time: a few hours
```

It needs numpy, networkx and python-sat. The whole check takes longer than the usual minute, so it is split by case.

- The checker does not trust the program that found the cuts. It rebuilds the formula itself, tests every cut from its definition, and uses another SAT solver (CaDiCaL 1.5.3 through python-sat).
- If the stored cuts were not enough, it would print a split of M that violates none of them and report failure.
- As a control, the same clauses and cuts are applied to real splits of the graph with one, two or four edges deleted. They must allow them, and they do. We ran the same test on 22 such splits.
- **Status on 24 December 2026, 15:30 UTC.** The search program has refuted all 68 cases. The replay with this checker is still running. It has confirmed 15 of the 68 cases, and nothing has failed.

The solver's word is taken for the contradiction in each case; no DRAT proofs are stored. For one case, 3,3,1,0,0, the complete formula was also refuted by a third solver, Kissat.

## What was tried first

- The repository's exact solver ran on this graph for 2 hours 10 minutes without an answer. By then it had added 195,764 cuts.
- We hoped to prove more: that every split of C₅[K₃] can be contracted to K₈ in the way of the R cuts. That is false. We found a split of C₅[K₃] with no such contraction, so the edges at v are needed.
