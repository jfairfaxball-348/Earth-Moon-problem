# Δ = 12: two K₈s never share seven vertices

*22 December 2026. Upper-bound note. The proofs are by hand. A second session [rechecked them](#review-22-december-2026) and found no error; they have had no outside review. One small fact is computer-checked, by three independent methods. The Δ = 12 case is not closed, and the bounds do not change: 9 ≤ χ₂ ≤ 12 stands.*

## Summary

Take a smallest biplanar graph G that is not 11-colourable, and suppose Δ(G) = 12. Earlier work proved the following.
- G contains a K₈. This is Cranston–Rabern's Theorem 3, below.
- Any two of its K₈s are disjoint or share exactly 3 or exactly 7 vertices, and each K₈ meets at most one other ([Agent 4](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md)).
- Each K₈ has at most one vertex of degree 11 ([CLM-0152](../low-k8/README.md)).

This note proves the following.
1. **Theorem 1.** Two K₈s never share seven vertices: G has no K₉ − e. The proof holds for every k from 8 to 11, provided the nine vertices have degree at most k + 1.
2. **Lemma 2.** In a K₈ that contains a degree-11 vertex q₀, no outside neighbour of q₀ is adjacent to another vertex of the K₈.
3. **Lemma 3.** In a pair of K₈s sharing three vertices, three kinds of identification are impossible.
4. **Merge rules** (last section): conditions on a few vertex identifications that would rule out a lone K₈. They are sufficient conditions only.

What is still open: lone K₈s, and pairs of K₈s that share three vertices.

The tool throughout is the same. Delete a set R, identify an outside vertex with a vertex of R that it cannot reach in either layer, and colour the smaller graph. Szeider used this for a K₈ (property (iv) of [SRC-0074](../../catalogue/SOURCES.md)). The [low-K₈ note](../low-k8/README.md#the-identification-step) repeats his proof. The new point is to apply it to R = K₉ − e, where every outside colouring is rigid.

## Setting

Fix k ≥ 8. Let G be a biplanar graph that is not k-colourable, of minimum order. Fix two planar layers L₁, L₂ with L₁ ∪ L₂ = G. Then:
- every biplanar graph with fewer vertices is k-colourable;
- every vertex has degree at least k.

For R ⊆ V(G), put J = G − R. For a colouring φ of J and v ∈ R, let P(v) = φ(N(v) − R) be the *palette* of v, and L(v) = [k] − P(v) its *list*. G is not k-colourable, so **no** k-colouring of J extends to R.

For the Δ = 12 programme, take k = 11:
- G is 12-critical with Δ = 12, so every degree is 11 or 12.
- Cranston–Rabern, *Graphs with χ = Δ have big cliques* (arXiv:1305.3526v3, Theorem 3), prove for every graph with χ ≥ Δ that ω ≥ Δ − 3 if Δ ≡ 1 (mod 3), and ω ≥ Δ − 4 otherwise. The statement has no lower limit on Δ. Here χ = Δ = 12, so ω ≥ 8. K₉ is not biplanar, so ω = 8.

## 1. The identification step

**Lemma 1.** Let R ⊆ V(G) and s ∉ R. In layer i, let Kᵢ(s) be the component of Lᵢ − R that contains s. Let Bᵢ(s) ⊆ R be the set of vertices of R that are adjacent in Lᵢ to Kᵢ(s).

(a) Add a vertex z to G[R] and join it to B₁(s) ∪ B₂(s). The result is biplanar.

(b) Call x ∈ R *free* for s if x ∉ B₁(s) ∪ B₂(s). If x is free for s, then x is not adjacent to s. Identifying x with s in G − (R − x) gives a biplanar graph with |V(G)| − |R| vertices.

(c) So, in that case, J has a k-colouring φ with φ(s) ∉ P(x).

*Proof.*
- (a) In layer i, contract the connected subgraph Kᵢ(s) of Lᵢ[R ∪ Kᵢ(s)] to the single vertex z. Contraction keeps a graph planar. The result contains Lᵢ[R], and z is adjacent to exactly Bᵢ(s). Put each edge from z to B₁(s) ∩ B₂(s) in layer 1 only. The two layers then partition the edges.
- (b) The vertex x is not adjacent to Kᵢ(s) in Lᵢ, so Kᵢ(s) is still a whole component of Lᵢ − (R − x), and it does not contain x. Identifying two vertices in different components keeps a planar graph planar. That holds in both layers, and s and x are not adjacent, so no loop appears.
- (c) By minimality the graph in (b) has a k-colouring ψ. Give each vertex of J its colour under ψ, and give s the colour of the merged vertex. This colours J properly. The merged vertex is adjacent to every vertex of N(x) − R, so φ(s) ∉ P(x). ∎

With R a K₈, part (a) together with the fact that K₉ is not biplanar gives Szeider's property (iv): every outside vertex has a free vertex in the K₈.

## 2. Theorem 1: no K₉ − e

**Theorem 1.** Let 8 ≤ k ≤ 11, and let G be as in the setting. Then G has no subgraph K₉ − e whose nine vertices all have degree at most k + 1 in G.

For k = 11 and Δ = 12, this means no two K₈s of G share seven vertices. The *seven-overlap pairs* of [Agent 4, §4](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md) do not occur.

*Proof.* Let R be such a subgraph, with core C (seven vertices joined to all of R) and tips t₁, t₂. The tips are not adjacent, because K₉ is not biplanar. Put J = G − R.

**Step 1: every colouring of J is rigid.** Let φ be any k-colouring of J. A core vertex has 8 neighbours in R and degree at most k + 1, so |L(c)| ≥ 7. A tip has 7 neighbours in R, so |L(t)| ≥ 6.
- Since 6 + 6 > k, the tips have a common colour γ ∈ L(t₁) ∩ L(t₂). Give both tips γ.
- The seven lists L(c) − γ each have at least six colours. If Hall's condition held for them, R would be coloured. So their union has only six colours, and all seven are the same 6-set. Hence all seven core lists equal one 7-set S, and γ ∈ S.
- So every core vertex has the same palette U = [k] − S, with |U| = k − 7 ≥ 1. Each core vertex then has exactly k − 7 outside neighbours, and they have distinct colours.
- Agent 4 §4 found this for k = 11. The list step is checked numerically in [check_delta12.py](check_delta12.py).

**Step 2: some core vertex is free.** Fix a core vertex c₀ and an outside neighbour s of c₀. It exists because k − 7 ≥ 1. Suppose every core vertex were in B₁(s) ∪ B₂(s). Delete the edges from z to t₁ and t₂, if there are any. Lemma 1(a) would then give a biplanar graph containing K₇ joined to three independent vertices (t₁, t₂, z), that is, K₁₀ minus a triangle. That graph is not biplanar (see *The small fact* below). So some core vertex x is free for s, and x ≠ c₀ because c₀ ∈ N(s).

**Step 3: contradiction.** Lemma 1(c) gives a colouring φ of J with φ(s) ∉ P(x). But s is a neighbour of c₀, so φ(s) ∈ P(c₀), and P(c₀) = U = P(x) by Step 1. ∎

**Remarks.**
- Only minimum order is used, not minimum size.
- The theorem is not vacuous: K₉ − e is biplanar, and the repo solver finds a split at once.
- What makes it work is that the core palettes agree in *every* colouring of J. That is why an outside vertex cannot have a free core vertex.
- The geometric part of Step 2 holds in every biplanar graph, in a more general form. Take a K₇ C and three outside vertices that lie in pairwise different components of Lᵢ − C, in each layer. Then at least one of the three does not reach all of C, through its components in the two layers. Otherwise contracting those components gives K₁₀ minus a triangle. It is now a solver cut, slightly generalised ([route H](../../validation/lower-bound/route-h/README.md#three-branch-sets)). It decided none of the K₈-free candidates; other rules did.

**The small fact: K₁₀ minus a triangle is not biplanar.** The graph is K₇ joined to three independent vertices, with 10 vertices and 42 edges. Counting edges does not exclude it, since the bound is 48. Two independent checks:
1. Agent 4's enumeration, [check_small_biplanar_obstructions.py](../agent-4/check_small_biplanar_obstructions.py). It lists all 233 triangulations on 10 vertices and tests every placement of the triangle, 27,960 planarity tests in all. Replayed here with the same result.
2. The repo's exact solver, a different method:
   - `tools/earth_moon_solver.py check GRAPH --split-first` exports a CNF and a DRAT refutation. The CNF puts each edge in one of two layers. It requires that no Kuratowski subgraph found during the search lies in a single layer, and that each layer obeys Euler's edge bound. Twin-order rows break the symmetry. The run recorded here used 28,374 Kuratowski subgraphs; the count varies from run to run.
   - `earth_moon_solver.py verify … --drat-trim artifacts/tmp/native/bin/drat-trim` rebuilds the formula from the graph, re-checks every row, checks the proof with drat-trim, and reports NOT_BIPLANAR.

   The evidence is about 21 MB, so it is not committed. `python check_delta12.py --solver` rebuilds the graph and runs both solver steps in about four minutes.

## 3. A K₈ with a degree-11 vertex (k = 11, Δ = 12)

Let Q be a K₈, J = G − Q, and P, L be as above. A degree-12 vertex of Q has |L| ≥ 6 and a degree-11 vertex has |L| ≥ 7. By Hall's theorem, a colouring φ of J fails to extend to Q in exactly two ways:
- **(a, q′):** the seven vertices of Q − q′ all have degree 12, and all have the same palette U, a set of 5 colours. So each has 5 outside neighbours with distinct colours.
- **(b):** the eight palettes have at least four colours in common.

By CLM-0152, Q has at most one degree-11 vertex.

**Lemma 2.** Suppose q₀ ∈ Q has degree 11. Then each of its four outside neighbours is adjacent to no other vertex of Q.

Moreover, for each such neighbour s, J has a colouring of type (a, q₀) in which φ(s) is not in the common palette U.

*Proof.*
- By Lemma 1 and Szeider's property (iv), s has a free vertex x ∈ Q, and x ≠ q₀. Take the colouring φ of Lemma 1(c), so φ(s) ∉ P(x).
- **Type (b) is impossible.** |P(q₀)| ≤ 4, so a common set of four colours would be all of P(q₀). It would then contain φ(s), and P(x) does not.
- **Type (a, q′) needs q′ = q₀.** The seven vertices other than q′ must all have degree 12, and q₀ has degree 11.
- So every q ∈ Q − q₀ has palette U, and φ(s) ∉ P(x) = U. If s had a neighbour q ∈ Q − q₀, then φ(s) ∈ P(q) = U, which is false. ∎

**Corollary.** Let s′ be an outside neighbour of a degree-12 vertex q of Q. Suppose s′ has a free vertex x′ ≠ q₀.
- Lemma 1(c) gives a colouring with φ(s′) ∈ P(q) − P(x′).
- That rules out (a, q₀), so the colouring has type (b). The common set is all of P(q₀): four colours on the four outside neighbours of q₀, seen by every vertex of Q.

So if such an s′ exists, both failure types occur. A single biplanar graph in which both identifications, s ~ x and s′ ~ x′, are made would give a colouring of neither type, and so a contradiction. That is the first merge rule below.

## 4. Pairs of K₈s that share three vertices

Agent 4 (§2–§3) proved the following for a pair of K₈s A ∪ C and B ∪ C with |C| = 3. Here R = A ∪ B ∪ C has 13 vertices, and there are no edges between A and B. In every colouring of J = G − R:
- every a ∈ A has the palette U_A, and every b ∈ B has the palette U_B;
- U_A and U_B are disjoint sets of 5 colours, each seen with no repeats;
- C has no outside neighbours, and no outside vertex meets both A and B.

Call an outside neighbour of A an *A-site*, and similarly for B.

**Lemma 3.**
1. For every A-site s, every vertex of A is in B₁(s) ∪ B₂(s), and similarly for B-sites.
2. If s is an A-site and t is a B-site, and they are not adjacent, then J/{s = t} is not biplanar.
3. If s and s′ are non-adjacent outside neighbours of the same vertex of A, then J/{s = s′} is not biplanar.

*Proof.*
1. If x ∈ A were free for s, Lemma 1(c) would give φ(s) ∉ P(x) = U_A. But φ(s) ∈ U_A.
2. Identifying s and t would give a smaller biplanar graph, hence a colouring of J with φ(s) = φ(t). But φ(s) ∈ U_A, φ(t) ∈ U_B, and the two sets are disjoint. Agent 4 already proves this (§6).
3. Identifying s and s′ would repeat a colour among the five outside neighbours of that vertex. ∎

Two vertices in different components of Lᵢ − R, or on a common face of it, can be identified within layer i. So each pair in items 2 and 3 lies, in at least one layer, in a single component of Lᵢ − R and on no common face of it. Two vertices joined in Lᵢ to the same component of Lᵢ[R] do share a face of Lᵢ − R, the one that contains that component. So such a pair must fail in the other layer.

**These conditions do not finish the case.** Item 1 alone gives no contradiction: the 13-vertex pair with an extra vertex joined to all of A is biplanar, and the solver finds a split. Combining items 1–3 over all sites seems to need a description of the faces of Lᵢ[R]. That has not been done.

## 5. Merge rules for a lone K₈ (k = 11)

Below, a *link* s → x means an outside vertex s and a vertex x ∈ Q that is free for s. It yields a colouring with φ(s) ∉ P(x). Several identifications can be made at once if each layer stays planar. One sufficient test, in each layer:
1. delete Q except the vertices x used;
2. delete the edges among those x;
3. form the multigraph whose vertices are the components left and whose edges are the identified pairs;
4. if it is a forest, the identifications are planar.

The following list facts are checked in [check_delta12.py](check_delta12.py). In each rule the colouring fails both types, so it extends to Q and gives a contradiction.

- **Two links, when Q has a degree-11 vertex q₀.** A link s → x with s an outside neighbour of q₀, and a link s′ → x′ with s′ an outside neighbour of some q ≠ q₀ and x′ ≠ q₀, made at once. Lemma 2 and its corollary show that this colouring has neither type.
- **Three links, when all of Q has degree 12.** Links s₁ → x₁ and s₂ → x₂ at the same vertex q₀ with x₁ ≠ x₂, and a link s₃ → x₃ at some q₁ ≠ q₀ with x₃ ≠ q₀, made at once.
  - If s₁ and s₂ get different colours, two colours of P(q₀) each miss some palette. If they get the same colour, P(q₀) has at most four colours and one of them misses a palette. Either way at most three colours are common to all palettes, so (b) fails.
  - Link j rules out (a, q′) for every q′ other than its own two vertices. The three links between them rule out every q′.
- **One colour seen twice, when all of Q has degree 12.** Some vertex q₁ sees a colour γ on two outside neighbours, so |P(q₁)| ≤ 4. Another vertex q₂ also sees γ, and a third vertex z does not. To produce this, take two non-adjacent outside neighbours of q₁, one of them also adjacent to q₂, and a vertex z free for both. Identify all three in G − (Q − z).
- **A shared colour, when Q has a degree-11 vertex q₀.** The colour γ is in P(q₀) and in P(q) for some q ≠ q₀, and some z ≠ q₀ misses it. To produce this, identify an outside neighbour of q₀, a non-adjacent outside neighbour of q, and a vertex z free for both, in G − (Q − z).

In every rule, the vertices identified with one another must be pairwise non-adjacent, and each layer must stay planar.

None of these rules has been shown to apply in every lone K₈. This is where the Δ = 12 case stands.

## Files

- [review_clm0157.py](review_clm0157.py) holds the checks described in the review below. It takes about a minute.
- [check_delta12.py](check_delta12.py) runs randomised exact checks of the list-colouring steps: Theorem 1 Step 1, the two failure types, Lemma 2, and the merge rules. Run it with `.venv/bin/python upper-bound/delta-twelve/check_delta12.py [SECONDS]`. The option `--solver` also rebuilds K₁₀ minus a triangle and runs the exact solver and drat-trim on it.
- Claim: [CLM-0157](../../catalogue/CLAIMS.md).

## Review, 22 December 2026

A second session of the same kind of agent checked every step and found no error. This is a recheck, not an outside review.

**By hand.**
- *Lemma 1.* The component Kᵢ(s) is unchanged when x is put back, because x has no layer-i neighbour in it. So s and x lie in different components in both layers, and one identification works for both. It lowers the order by |R|, so minimality applies.
- *Theorem 1, Step 1.* Both tip lists have at least 6 of at most 11 colours, so they meet. Hall's condition can fail only for all seven core vertices together, because each reduced list has at least six colours. That forces one common reduced list with six colours, and γ in every core list.
- *Step 2.* If every core vertex is reached, the graph on C, t₁, t₂ and z contains K₇ joined to three independent vertices. The tips are not adjacent, because K₉ is not biplanar.
- *Step 3.* The colouring from Lemma 1(c) is a colouring of J, so Step 1 applies to it, and the palettes of c₀ and x are equal.
- *Lemma 2, its corollary and Lemma 3.* Each case was traced through the two failure types. Lemma 3 needs only the palettes that Agent 4 derives for the 13-vertex pair.
- *The merge rules* in Section 5 were also traced, and each colouring they describe has neither failure type.

**By computer.**
- [review_clm0157.py](review_clm0157.py) tests the geometric steps on random biplanar graphs built around random splits of K₉ − e and of K₈. In a 30-second run it looked at 922 and 1,339 outside vertices. Each had a free vertex in the core, and all 6,536 identifications left both layers planar.
- The same script checks Agent 4's description of the K₈ pair sharing three vertices with a direct colouring search: 36,342 palette families, of which 6,871 fail, each exactly as described.
- `check_delta12.py --solver` was replayed: NOT_BIPLANAR for K₁₀ minus a triangle, confirmed by drat-trim.
- K₁₀ minus a triangle was also tested with a third method. [review_clm0155.py](../../validation/lower-bound/route-h/review_clm0155.py) generates the 233 triangulations by edge flips, where Agent 4 used vertex splits. None of the 27,960 placements gives a planar second layer.
