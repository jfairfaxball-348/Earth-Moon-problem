# Fixed obstruction across all high-vertex colourings

28 December 2026. Workstream: upper-bound 11. **Derived conditional lemma, not yet externally reviewed.** Uses Theorem 16 (no low K8), Proposition 5 (no low Catlin graph), and the repository's exhaustive order-15/16 exclusion; no dependence on BK9. Thus it does not by itself change the Earth–Moon interval.

## Setup
Use the smallest, then edge-maximal hypothetical 12-chromatic biplanar graph G of `../NEXT_TARGET.md`. Low means degree at most 12, H is the induced subgraph of high vertices, h=|H|, e=e(H). Assume χ(H)=4. Let ℱ be the family of induced, vertex-minimal non-7-colourable graphs of low vertices with maximum degree at most 8. Under the cited exclusions, each F in ℱ has at least 17 vertices, and by Brooks Δ(F)=8. A vertex-minimal graph has an edge-critical spanning subgraph, so the usual 8-critical density bound also applies to the induced graph. We will assume for contradiction that the vertex sets of ℱ are pairwise disjoint.

## Lemma (fixed saturated F)
If 6h−e ≤ 59, there is ONE F* in ℱ such that for **every** proper 4-colouring of H, every vertex of F* has a neighbour of each of the four colours in H. In particular every degree-8 vertex of F* has exactly four neighbours in H, and their colours are distinct in every 4-colouring of H.

Proof. Fix a proper 4-colouring of H with classes A1,...,A4. For each F, create a class of pairs (v,j), v∈F, such that v has no neighbour in Aj. Two pairs in different classes conflict iff their colours j coincide and their vertices are adjacent in G. Each pair conflicts with at most five other pairs, since v has at least seven neighbours inside F and G-degree ≤12 and the member vertex sets are disjoint.

An independent transversal would choose a vertex from each F and assign it a compatible colour in the four classes. Greedily extend these classes to successive maximal independent sets, retaining or deleting earlier-covered preseeded vertices. All high vertices and a vertex from each F are removed. The rest is of maximum degree ≤8 and contains no member of ℱ, hence is 7-colourable. This would 11-colour G. Thus there is no transversal.

If every class is nonempty, Graf–Haxell Theorem 2 (arXiv:1811.02687) gives m≥2 classes with a strong dominating set of at most 2(m−1) pairs in their conflict graph. In particular they contain at most 10(m−1) open pairs. The same conclusion holds with m=1 if some class is empty. For these m disjoint graphs, write N for their total order. The induced graph on their vertices together with H contains at least
```
e + (27N−20m)/7 + 4N − 10(m−1)
```
edges: apply Kostochka–Yancey to an edge-critical spanning subgraph of each, and count at least one high neighbour in each non-open colour. By biplanarity, the count is ≤6(N+h)−12. Thus
```
13N ≤ 7(6h−e−22)+90m.
131m ≤ 7(6h−e−22) ≤ 259    (N ≥17m).
```
So m=1. Its class is empty, hence there is a fully H-supported F for this colouring.

Now suppose different 4-colourings give different such F1 and F2. They are vertex-disjoint by the assumption. Regardless of which colourings exhibited them, every vertex of each has ≥4 distinct high neighbours. Applying the same edge bound to their union and H gives
```
13(|F1|+|F2|) − 40 ≤ 7(6h−e−12) ≤ 329,
```
but the left side is at least 402. Contradiction. This also rules out two fully supported members in any one colouring. Thus the F obtained for each colouring is the same F*. Finally for v of F*-degree 8, 8+4≤d_G(v)≤12; equality holds and there are no other neighbours. ∎

The numeric regime includes every 4-chromatic H with h≤10 (since e≥6), and h=11 with e≥7. More generally it is the integer threshold 6h−e≤59. It is weaker than a full exclusion but enables a test on H alone, beyond the existing Theorem 17(b) threshold e≥6h−40.

## Two corollaries (if the lemma's hypotheses hold)
Define the forced-difference graph D(H) on V(H) by xy∈E(D) iff every proper 4-colouring of H assigns x and y different colours. Note H⊆D(H), but D may contain nonedges of H. Define S={a∈H : H−a is 3-colourable}.

If either **(i) D(H) is K4-free** or **(ii) |S|≥3**, there are distinct members of ℱ sharing at least three vertices.

(i) For a degree-8 vertex v of F*, its four H-neighbours give a K4 of D(H). Such a vertex exists by Brooks, so a contradiction.
(ii) For each a∈S, a can be the sole vertex of colour 4 in a proper 4-colouring of H. Thus every vertex of F* must be adjacent to each a. With three such vertices B, the induced graph on F*∪B has ≥(27n−20)/7+3n edges, and at most 6(n+3)−12. This forces 6n≤62, so n≤10, contrary to n≥17. This argument does not require the three a to form a clique.
For the overlap-size claim, if x is common then each induced member gives x at least seven neighbours, and d_G(x)≤12, hence at least two common neighbours. ∎

A new regime example, not claimed novel in the literature: H is the disjoint union of two wheels formed by joining a single hub to C5. Then h=12,e=20, 6h−e=52, but the threshold e≥6h−40 of Theorem 17(b) fails (20<32). Within each wheel every nonadjacent pair of rim vertices can share a colour in a proper 4-colouring (colour the pair alike and the remaining cycle using the other two rim colours); between components permute the colour labels. Hence D(H)=H, which has no K4. The corollary forces an overlap. This is a statement about the hypothetical H in G; it does not assert such a G exists or rule it out.

## What to do next
1. Use the fixed-F lemma to find additional colour constraints on N_H(v) of size 4 or 5, rather than re-running unconstrained graph search. In particular detect D(H) and S on finite high graphs by enumerating proper 4-colourings; audit coverage if making a finite structural theorem.
2. If F1,F2 share exactly three vertices, then for EACH shared vertex x both internal degrees must be 7, d_G(x)=12 and its common neighbours must be exactly the other two shared vertices. The intersection is a triangle, and none of its vertices has any neighbour outside the union (so none has a high neighbour). A shared vertex of G-degree 11, F-degree 8, or with any high neighbour forces an intersection of at least four vertices. Investigate whether this saturation can give a new planar/list-colour reduction.
3. This lemma still stops at overlaps, NOT an exclusion of F or H. Audit Theorem 16 and its checker, especially the drawing rule, separately. No independent replay has yet been done this session.
4. Keep BK9-dependent deductions explicitly conditional. Aim ultimately at arbitrary H and an unconditional all-order 11-colouring theorem.

## Sources
- Repository `../high-degree/FOUR_HIGH_VERTICES.md`, Theorem 17(b), Proposition 5 and order-of-F note. The fixed-obstruction argument builds directly on its open-pairs inequality; the new quantifier is uniformity over all colourings.
- [Graf and Haxell, Finding Independent Transversals Efficiently](https://arxiv.org/abs/1811.02687), Theorem 2, verified in their manuscript.
- [Kostochka and Yancey, Ore's Conjecture on Color-critical Graphs is Almost True](https://arxiv.org/abs/1209.1050); exact general formula restated in [A Brooks-type result for sparse critical graphs](https://arxiv.org/abs/1408.0846).
- Repository `../high-degree/no-low-k8/README.md`, which remains unreviewed as of this session. No new general bound claimed.

## Sharpening: 6h−e ≤ 70 (62 even without the order-15/16 exclusion)

The initial threshold 59 can be improved by including the edges between members of ℱ in the count (as in the existing Theorem 18(4)) and using the full [Kostochka–Yancey non-Ore bound, Theorem 6](https://arxiv.org/abs/1408.0846). For every F as above, the edge-critical spanning subgraph F' is not an 8-Ore graph: all 8-Ore graphs have minimum degree at least 7 by induction on Ore compositions; in a nontrivial last composition the edge-side endpoints have at least six neighbours after the deleted edge, and one of the split parts contributes at least four more distinct neighbours to one endpoint, giving degree at least ten. Since Δ(F')≤8 it cannot be nontrivial 8-Ore; K8 was excluded. The non-Ore bound with y8=26 gives
```
e(F) ≥ e(F') ≥ (27n−13)/7.
```

Fix the H colouring. If no class is empty, take a Graf–Haxell constellation for m≥2 of the classes, whose vertices D are a total dominating set of their open-pair graph. It has exactly m−1 leaves in distinct classes, and at most m−1 centres. Let T be the distinct underlying G-vertices of its pairs (t=|T|); t≥m−1 and t≥2 because a leaf conflicts with a centre in a different class. For q∈T let c(q)≤5 be the number of its G-neighbours in other selected member graphs (whether open or not), and μ(q) the number of pairs of D using q. Let P be the total number of open pairs of the m classes, r count the G-edges between the m member graphs, and s count such edges with both endpoints in T.

Each pair in a class is dominated by some pair of D, hence P≤Σ μ(q)c(q). Intermember edges incident to T are counted once or twice in Σ c(q), so r≥Σ c(q)−s. Hence
```
P−r ≤ Σ (μ(q)−1)c(q)+s ≤ 5(2(m−1)−t)+s.
```
If m=2 then t=2, s≤1 and P−r≤1. If m≥3, s≤5t/2 and P−r≤(15/2)(m−1). Applying the non-Ore edge bound, and counting r edges too, gives
```
e + (27N−13m)/7 + 4N − P + r ≤ 6(N+h)−12,
13N − 13m − 7(P−r) ≤ 7(6h−e−12).
```
With N≥17m, the left side is at least 409 when m=2, and at least (311m+105)/2 ≥519 when m≥3. (The expression is 208m−52.5(m−1).) If 6h−e≤70 the right side is ≤406, impossible. Thus there is an empty class. Two distinct fully supported F graphs would give 13(34)−26=416≤7(6h−e−12), also impossible. The same fixed F and corollaries therefore hold under the strengthened threshold **6h−e≤70**.

For a version not depending on the finite order-15/16 exclusion, use the elementary Gallai join theorem/proof in the order-of-F note to obtain N≥15m, requiring only no low K8 (Catlin may be included). Now m=2 gives 390−26−7=357 and m≥3 gives (259m+105)/2≥441. With 6h−e≤62, the right side is at most 350. Two fully supported F yield 390−26=364>350. Thus the fixed F and the two overlap corollaries hold with **6h−e≤62** using only Theorem 16 and imported published results (the F graphs in this version are not necessarily unknown unless Proposition 5 and order exclusions are also applied). The elementary lower bound 15 suffices for the singleton contradiction.

## Executable H controls
`python3 forced_rainbow.py` enumerates canonical colour partitions of two odd wheels (600 partitions, D=H, no forced rainbow 4-set or singleton) and K4 plus five isolates (1024 partitions, every K4 vertex can be a singleton). Both controls passed in Python 3.12. For any small input H, pass a JSON file with n and edges. These are checks on the stated example and a reusable finite test, not an exhaustive search of H or a proof of the end goal.
