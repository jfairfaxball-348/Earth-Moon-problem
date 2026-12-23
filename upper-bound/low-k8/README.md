# A K₈ of low vertices is reducible

*21 December 2026. Upper-bound note, proved here by hand. A second session [rechecked it](#review-21-december-2026) and found no error; it has had no outside review. It does not change the bounds: 9 ≤ χ₂ ≤ 12 stands.*

## Setting

Fix k ≥ 8. Let G be a non-k-colourable biplanar graph of minimum order, and of minimum size among those. Then:
- G is (k+1)-critical, so every vertex has degree at least k;
- every biplanar graph with fewer vertices is k-colourable.

For a vertex v, call e(v) = d(v) − k its *excess*, and call v *low* when e(v) = 0.

## Result

**Theorem.** Let Q be a K₈ in G, and list the excesses of its vertices as e₁ ≤ e₂ ≤ … ≤ e₈. Then e_j ≥ j − 1 for some j ∈ {2, …, 8}.

**Corollaries.**
1. No K₈ of G consists of low vertices.
2. If seven vertices of a K₈ are low, the eighth has degree at least k + 7.
3. If Δ(G) ≤ k + 1, every K₈ of G contains at most one low vertex.

**What this means for k = 11 and k = 9.**
- For k = 11, a minimum counterexample to 11-colourability has no K₈ made of degree-11 vertices.
- In the regime Δ = 12 studied in [K8_OVERLAP_EXTERIOR_RIGIDITY](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md), each of its K₈s has at most one degree-11 vertex.
- [CLM-0044](../../catalogue/CLAIMS.md) treats "every low component is a single K₈" as a case to bound. For a minimum counterexample, Corollary 1 excludes it.
- For k = 9, a smallest ten-chromatic biplanar graph, if one exists, has no K₈ of degree-9 vertices.

## The identification step

This is property (iv) of Szeider's note on χ_f ≤ 53/5 ([Zenodo 25481162](https://zenodo.org/records/25481162), Lemma 1). The short proof is repeated here so that it can be checked.

Let G = L₁ ∪ L₂ with each L_i planar, let Q be a K₈ and let s ∉ Q.

1. **Some x ∈ Q is in a different component from s in both L_i − (Q ∖ {x}).**
   - Otherwise, for every x ∈ Q, some layer L_i has a path from s to x that avoids Q ∖ {x}. That is, x has an L_i-neighbour in the component C_i of s in L_i − Q.
   - In each L_i, contract C_i into s and delete the other vertices outside Q ∪ {s}. Both results are planar, and their union contains K₉ on Q ∪ {s}.
   - This is impossible, because K₉ is not biplanar.
2. **In particular x is not adjacent to s:** an edge xs would lie in some layer.
3. **The identified graph F.**
   - Since x and s are in different components of L_i − (Q ∖ {x}), adding the edge xs keeps each L_i − (Q ∖ {x}) planar. Contracting xs then identifies x with s.
   - The result is a biplanar graph F on V ∖ Q that contains G − Q. In F, s is adjacent to every neighbour of x outside Q.

## Proof of the theorem

1. **Set-up.** Suppose instead that e_j ≤ j − 2 for every j = 2, …, 8.
   - Then e₁ = e₂ = 0. Let q₀ be a low vertex of Q.
   - q₀ has k − 7 ≥ 1 neighbours outside Q. Let s be one, and take x and F as above.
2. **Colour G − Q.**
   - F is biplanar on n − 8 vertices, so it has a k-colouring φ. Since G − Q ⊆ F, φ is proper on G − Q.
   - For q ∈ Q let L(q) = [k] ∖ φ(N(q) ∖ Q). A vertex q has d(q) − 7 = k − 7 + e(q) neighbours outside Q, so |L(q)| ≥ 7 − e(q).
   - Q is a clique whose vertices have no other uncoloured neighbours. So φ extends to G exactly when the lists L(q) have distinct representatives.
3. **Hall's condition for |S| = t ≤ 7.**
   - Among the eight excesses, the t-th largest is e₉₋ₜ, so every t-subset S of Q contains a vertex with excess at most e₉₋ₜ.
   - That vertex's list gives |⋃_{q∈S} L(q)| ≥ 7 − e₉₋ₜ ≥ 7 − (7 − t) = t.
4. **Hall's condition for S = Q.**
   - In F, s is adjacent to every vertex of N(x) ∖ Q, so φ(s) ∉ φ(N(x) ∖ Q). That is, φ(s) ∈ L(x).
   - Since s is a neighbour of q₀ outside Q, φ(s) ∉ L(q₀).
   - So |⋃_{q∈Q} L(q)| ≥ |L(q₀)| + 1 ≥ 8.
5. **Conclusion.** Hall's theorem gives distinct representatives, so G is k-colourable, a contradiction. ∎

**The corollaries.**
1. If all eight vertices are low, every e_j = 0 ≤ j − 2.
2. If e₁ = … = e₇ = 0 and e₈ ≤ 6, again every e_j ≤ j − 2.
3. Two low vertices give e₁ = e₂ = 0, and Δ ≤ k + 1 gives e_j ≤ 1 ≤ j − 2 for j ≥ 3.

## Scope and relation to earlier work

- **Minimum-order counterexamples only.** The argument uses the fact that the smaller biplanar graph F is k-colourable. It says nothing about (k+1)-critical biplanar graphs in general, which is the setting of CLM-0044.
- **Related arguments.**
  - The pattern is the delete-and-identify list argument of Agent 1's [two-page low reduction](../agent-1/2026-12-09-two-page-low-reduction/README.md). Szeider's K₉ contraction supplies the identification.
  - The same contraction is built into the lower-bound solver ([PROOF_MAP §2](../../lower-bound/PROOF_MAP.md)).
- **The argument does not extend to K₇.** Contracting there produces K₈, which is biplanar, so step 1 of the identification fails.
- **What a reviewer should check:** the contraction in step 1 of the identification, and the Hall count in step 3 of the proof when excesses are tied.

## Review, 21 December 2026

A second session of the same kind of agent checked every step by hand and found no error. This is a recheck, not an outside review.

- **The contraction.** A path from s to x in L_i − (Q ∖ {x}) enters x from a vertex outside Q, and that vertex is in C_i. So contracting C_i into s joins s to x in layer i. Deleting everything else outside Q ∪ {s} leaves two planar graphs on Q ∪ {s} whose union contains K₈ on Q and every edge sx, which is K₉.
- **The identification.** The same x works for both layers, because step 1 asks for one x that is cut off from s in both. Joining two components at one vertex keeps a graph planar.
- **x ≠ q₀.** Step 4 of the proof gives it: φ(s) is in L(x) and not in L(q₀).
- **Ties.** The t-th largest excess is e₉₋ₜ as an order statistic. If every vertex of a t-set S had excess above e₉₋ₜ, there would be t excesses larger than the t-th largest. So ties do no harm.
- **By computer.** [check_low_k8.py](check_low_k8.py) runs in about 45 seconds.
  - It built 2,086 random biplanar graphs with a K₈, on 9 to 16 vertices, some with the full 6n − 12 edges. For each of 9,264 outside vertices it found a valid x, and both identified layers were planar.
  - It tried all 429 sorted excess vectors that satisfy e_j ≤ j − 2, with 400 random list families each. All had distinct representatives.
  - For every other excess vector with entries 0 to 7 there is a list family without representatives. So the count cannot be improved from list sizes and one extra colour alone.
