# Eliminating families whose 8-critical overlaps are only triangles

28 December 2026. **Derived lemma (unreviewed)** building on [FIXED_OBSTRUCTION.md](FIXED_OBSTRUCTION.md) and the reduction in Theorem 17(b). As there, assume the repository's low K8 exclusion (Theorem 16); for n≥17 use its Catlin exclusion and finite order-15/16 exclusion, or use n≥15 and the weaker numerical threshold. Does not use BK9. No unrestricted upper-bound closure.

Use the same smallest, edge-maximal hypothetical non-11-colourable biplanar G, high graph H, and family ℱ of induced vertex-minimal non-7-colourable low graphs with Δ≤8. Assume H is 4-colourable.

**Claim.** If every two distinct members of ℱ have intersection of size at most 3, then every non-isolated member of their intersection graph can be hit using four independent colour classes of low vertices which have no high neighbours and no neighbours in any isolated member of ℱ. Thus only the pairwise disjoint isolated members need be considered in the independent-transversal part of FIXED_OBSTRUCTION.md.

Proof.

1. A common vertex x of F and F' has ≥7 neighbours within each, while d_G(x)≤12. Their intersection has ≥3 vertices. If it has exactly three, say {x,y,z}, then the two neighbour sets of x have size exactly seven, overlap in exactly {y,z}, and their union contains every one of the 12 G-neighbours of x. This holds for each of x,y,z, so the intersection is a triangle; all its vertices have degree 12 in G, have no high neighbours and have no neighbours outside F∪F'.
2. No vertex x of such a triangle belongs to a third distinct member F''. Indeed N_G(x)=N_F(x)∪N_F'(x). If both |F∩F''| and |F'∩F''| are at most three, N_F''(x) can contain at most two vertices from each of those two neighbour sets, hence at most four in total. This contradicts d_F''(x)≥7. In fact if a third member contains x then some pair has at least five vertices in common (if both intersections ≤4, the union of the two shared-neighbour sets has size ≤6). In our case each overlap triangle contains three vertices belonging to exactly the two members, so all the triangles representing different edges of the intersection graph are disjoint.
3. Form the intersection graph J on ℱ, with vertices adjacent if their graphs overlap. For each nontrivial component of J choose an inclusion-minimal edge cover (start with all its edges, delete an edge whenever no vertex becomes uncovered). Each chosen edge has an endpoint of degree one in the chosen edge cover; otherwise it can be deleted. Equivalently, every connected component of the selected-edge subgraph is a star, including single edges. For each chosen edge FF', its three shared vertices form a candidate class. We will choose one vertex with one of four colours from each triangle. Represent the class by the 12 pairs (v,j). Two pairs in different classes conflict iff G has the edge between their vertices and j agrees.
4. Every pair has degree at most five in this conflict graph. To see this, a candidate v of FF' has neighbours only in F∪F'. Each other chosen triangle has vertices in exactly its two underlying members and no others. Hence a neighbouring candidate from another triangle can occur only in a triangle whose corresponding chosen edge meets FF'. Since at least one endpoint of FF' has degree one in the edge cover, all such neighbouring candidates lie in the other endpoint member, say F. The vertex v has exactly seven neighbours there, of which two are in its own triangle. There are at most five remaining, and at most one same-colour candidate pair for each. This proves the degree bound, even if J itself contains cycles or large degrees.
5. Haxell's theorem gives an independent transversal of these classes: each has size 12 and maximum conflict degree ≤5, so for any m classes a candidate total dominates at most five others, whereas a witness of ≤2(m−1) candidates could dominate at most 10(m−1)<12m pairs. Equivalently apply the published 2Δ sufficient condition. The selected low vertices with their assigned colours form four independent sets and meet EVERY nonisolated member (the selected edges cover the nonisolated vertices of J). Every selected low vertex has no high neighbours. Moreover it has no neighbour in any isolated member, since its G-neighbourhood is contained in its own two underlying members, disjoint from every isolated member.
6. Thus these colour assignments can always be combined with the high-vertex four-colouring and any independent transversal chosen from open pairs of the isolated members. Enlarge all four colour classes successively to maximal independent sets in the remaining graph as in the original proof. No member of ℱ survives; all high vertices are removed; the remaining graph has maximum degree ≤8 and is 7-colourable. This yields an 11-colouring. ∎

Consequences:
- If χ(H)≤4 and no member of ℱ is isolated in J, then some pair of members must intersect in at least four vertices. This assertion has no density restriction on H.
- If χ(H)=4 and 6h−e(H)≤70 (or ≤62 with only the weaker order-15 bound), the same proof of the fixed-obstruction lemma applies to the isolated members only. If no pair overlaps in ≥4 vertices, then there is a single isolated F* whose vertices all see all four high colours in **every** proper 4-colouring of H. This is a stronger necessary condition than the previous assumption of pairwise disjointness of all ℱ.
- In that regime, if the forced-difference graph D(H) is K4-free or at least three vertices a of H have H−a 3-colourable, then the fixed F* is impossible. Therefore G contains two distinct F with intersection of **at least four vertices**, not merely three. For example, this applies to H consisting of two disjoint odd wheels W(C5), which the original Theorem 17(b) does not cover.
- This does not exclude the case of large overlaps (nor a high graph with χ≥5). A follow-on target is to handle components whose overlaps are size four: common vertices can still have at most one outside neighbour, but degrees and shared neighbours are no longer forced exactly. Seek an edge-cover construction or a local extension lemma exploiting those bounded external degrees.

Sources: original repository Theorem 17(b) and its cited [Graf–Haxell independent transversal theorem](https://arxiv.org/abs/1811.02687); proof of the new edge-cover step is elementary. Not a claim of literature novelty or a proof of 11.

## Strengthening: overlap sizes 3, 4 AND 5 if memberships are pairwise

The same reduction works whenever every pair of distinct members meets in at most five vertices and **no vertex belongs to more than two members**. Now choose the transversal of the isolated members *first*, if one exists; their coloured vertices, together with H, are treated as precoloured seeds.

Take a minimal edge cover as above. A chosen edge with intersection Q=F∩F' of size k∈{3,4,5} gives a class with one candidate per (v,j), v∈Q, j an unblocked colour with respect to the precoloured seeds. No candidate belongs to a different overlap class, by the no-third-membership assumption. For a candidate v, write d1=d_F(v), d2=d_F'(v), and s=|N_F(v)∩N_F'(v)|≤k−1. It has at most
```
b = 12−d1−d2+s ≤ k−3
```
neighbours outside F∪F'. All high vertices and the isolated member selections lie outside the union, so v has ≥4−b≥7−k available colours. Therefore the class has at least k(7−k) pairs: respectively 12,12,10 for k=3,4,5.

Again a selected edge FF' has a leaf endpoint F' in the chosen edge cover. Because no vertex belongs to three members, candidates of other chosen edges have no occurrence in F' (except within F∩F', which is not another class). A neighbour in another candidate class is either in F outside Q or outside F∪F'. Their total number is at most
```
(d1−s) + b ≤ 12−d2 ≤5.
```
Thus the maximum conflict degree on all candidate classes is ≤5, irrespective of k, and every candidate class has size ≥10. Haxell gives the independent transversal, by the same strict inequality 10(m−1)<10m. It colours a vertex in every nonisolated member. Combined with the isolated-member selection, this hits all ℱ and gives the 11-colouring contradiction.

Consequently if every pair intersection is ≤5 and memberships are pairwise, an independent transversal of the isolated members is impossible for every 4-colouring H. The fixed-obstruction lemma again applies in the specified numerical regime. Under either of its two high-graph conditions, G must have EITHER a pair of members overlapping in at least six vertices OR a vertex belonging to at least three members. No independent-transversal claim is made if this latter case occurs.

### Structure of triple membership when every overlap is at most four
Suppose x belongs to three distinct members F1,F2,F3 and every pair intersection size ≤4. Put Ai=N_Fi(x) for i=1,2,3. Each size ≥7 and each pair intersection size ≤3. All lie inside N_G(x) of size ≤12. Inclusion-exclusion gives
```
12 ≥ |A1∪A2∪A3| ≥ 21−9+|A1∩A2∩A3| ≥12.
```
Every inequality must be tight: the Ai all have size 7, every pair intersects in exactly 3, the triple intersection is empty, and x has G-degree 12 with no neighbours outside F1∪F2∪F3. In particular all three pairs of F graphs overlap on four vertices, each such four-set contains x and three of these common neighbours, and F1∩F2∩F3={x} (a further vertex of the triple intersection could not be adjacent to x, but all three vertices shared with either F in each pair are adjacent to x).

Four distinct memberships at x are impossible under the same overlap bound: for four sets Ai⊆N_G(x), total incidence ≥28 on ≤12 elements. Their total pairwise intersection sizes are at least 20, by balancing the incidence counts (at least four elements have incidence three if the other eight have incidence two; convexity of binomial(t,2)). But at most 6·3=18 is possible. Contradiction.

This identifies a specific triple-overlap pattern to attack rather than an unrestricted family. If all overlaps are ≤4, then either memberships are pairwise or there are vertices in exactly three members with this tight neighbourhood partition. Work on a covering construction for the latter using these saturated vertices.
