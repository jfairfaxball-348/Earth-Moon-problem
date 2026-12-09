# A minimum counterexample with a three-cut needs at least 198 vertices

Assume G is a minimum-order biplanar graph not eleven-colourable (and minimum size at that order). Conditional on the [published Latin three-cut classification, Theorem 1 and Proposition 2](https://rstation.ai/problems/earth_moon/papers/77), a three-vertex separator forces at least **76 and 119 private vertices on its two sides**, hence |V(G)|≥198. This is an all-order conditional restriction on three-cuts, not a proof of four-connectivity or eleven-colourability. The finite classification is imported, not re-enumerated here. The new density step uses **12-critical forbidden-pattern closures**, not the smaller private chromatic extensions used for [nine-colour bounds](https://rstation.ai/problems/earth_moon/papers/78).

## Setup and inherited density

The classification says the separator S={x,y,z} is independent and there are two sides A and B. The proper eleven-colourings of A realise exactly all-equal and all-distinct on S; those of B realise exactly the three patterns with one equal pair and a distinct singleton. On either side, in each inherited page one root lies in a component separate from both other roots. Therefore restricting a side to S and any p private vertices gives at most 6p edges: each page has p+3 vertices and at least two components, hence at most 3(p+3)−9 edges. Only p≥9 is used below, so small disconnected cases are irrelevant.

We use the [audited Kostochka–Yancey non-Ore bound](../2026-12-09-two-page-low-reduction/): a non-12-Ore 12-critical graph on h vertices has at least (130h−86)/22 edges. An 11-clique is necessary in any 12-Ore graph. The closures below need not be biplanar; their old edges, prior to the closure, still satisfy the inherited side cap.

## Closing the E/rainbow side

Identify x,y in A and add an edge from the merged vertex to z. The quotient before the new edge admits an eleven-colouring by the all-equal pattern. After adding the edge, no eleven-colouring remains: it would induce exactly the x=y≠z pattern in A. Thus the closure is twelve-chromatic. Choose a 12-critical subgraph F. It contains both retained roots and the added edge, since deleting that edge leaves an eleven-colourable graph. If F had K11, removing the merged root from that clique when present would leave an old K10 (otherwise the whole clique is old), contrary to the biplanar exclusion of K9. So F is non-Ore.

Let p be the number of private vertices of F, d=6p−e(A[S∪V_private(F)])≥0, and c the number of retained private vertices adjacent to both x and y in A. The identification coalesces c pairs of edges. With h=p+2,

```
e(F) ≤ 6p − d − c + 1 = 6h − 11 − d − c,
h ≥ 78 + 11(d+c).
```

Hence A has at least 76 private vertices. The same proof works for any pair identified.

## Closing the exactly-two-equal side

Add the triangle on S to B. It excludes all its permitted patterns. Twelve colours suffice by recolouring one root of the equal pair with a fresh colour. Every one of the three new edges belongs to every 12-critical subgraph F of this closure: omitting a given edge allows the pattern in which just its endpoints are equal. In particular F contains all three roots. A K11 in F would leave an old K9 after discarding at most two of the roots, impossible. Thus F is non-Ore.

With p private vertices in F, let d=6p−e(B[S∪V_private(F)])≥0 and h=p+3. Then

```
e(F) ≤ 6p − d + 3 = 6h − 15 − d,
h ≥ 122 + 11d.
```

So B has at least 119 private vertices; combining gives 198 in G.

## Further necessary conditions

- Each full root has degree at least 10 on each side by the Latin relation, hence at least 20 in G. The two side caps give D=6|V(G)|−12−|E(G)|≥6, so the global degree identity gives at least 60 low sites.
- If one side uses the **same paired roots in both pages**, one can strengthen its private-order threshold by **33**. For A choose to leave the third root unmerged; it has at least ten old contacts retained because its only added edge is the closure edge. For B the third root has at least nine original retained contacts, since exactly two closure edges meet it. In either case, in at least one inherited page the component of that third root has at least three vertices and omits the two other roots. This page has at most 3(p+3)−12 old edges: if only two vertices lie outside that component, they are the two independent roots, and otherwise the planar component bounds give the same inequality. Hence d≥3 for the chosen witness and the threshold increases by 33. These gains apply independently to the two sides.
- By edge-criticality, any chosen three A closure witnesses (one for each possible equal pair) together use every old A-edge, with both preimages counted at a coalesced edge. Otherwise deleting an unused edge would leave all three pair patterns forbidden while B still forbids the other patterns. On B, take a witness from the triangle closure and a witness from the closure identifying all three roots; the latter also has chromatic number exactly twelve and forbids the all-equal pattern. Together they use every old B-edge by the same argument. No single witness is assumed to span its side.
