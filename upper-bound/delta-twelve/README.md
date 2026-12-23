# Δ = 12: two K₈s never meet

*22 December 2026. Upper-bound note. The proofs are by hand, with two computer-checked facts: K₁₀ minus a triangle is not biplanar (three independent methods), and a table of word crossings (two programs). A second session [rechecked](#review-22-december-2026) Theorem 1 and Lemmas 1–3 and found no error. **Theorem 2 is newer and nobody has rechecked it.** Nothing here has had outside review. The Δ = 12 case is not closed, and the bounds do not change: 9 ≤ χ₂ ≤ 12 stands.*

## Summary

Take a smallest biplanar graph G that is not 11-colourable, and suppose Δ(G) = 12. Earlier work proved the following.
- G contains a K₈. This is Cranston–Rabern's Theorem 3, below.
- Any two of its K₈s are disjoint or share exactly 3 or exactly 7 vertices, and each K₈ meets at most one other ([Agent 4](../agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md)).
- Each K₈ has at most one vertex of degree 11 ([CLM-0152](../low-k8/README.md)).

This note proves the following.
1. **Theorem 1.** Two K₈s never share seven vertices: G has no K₉ − e. The proof holds for every k from 8 to 11, provided the nine vertices have degree at most k + 1.
2. **Theorem 2.** Two K₈s never share three vertices. So the K₈s of G are pairwise disjoint.
3. **Lemma 2.** In a K₈ that contains a degree-11 vertex q₀, no outside neighbour of q₀ is adjacent to another vertex of the K₈.
4. **Merge rules** (Section 5): conditions on a few vertex identifications that would rule out a lone K₈. They are sufficient conditions only. They cannot close the case by themselves: Section 5 gives a biplanar graph, with a split, where none of them applies to its K₈.

What is still open: lone K₈s. A preprint of 20 December 2026 claims the Borodin–Kostochka conjecture, which would settle them and all of Δ = 12. It has not been refereed. [BK_PREPRINT.md](BK_PREPRINT.md) says what it would give and what we checked. Nothing in this note depends on it.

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

<a id="theorem-2"></a>
## 4. Theorem 2: no two K₈s share three vertices

Take a pair of K₈s A ∪ C and B ∪ C with |C| = 3. Here R = A ∪ B ∪ C has 13 vertices and 53 edges, and there are no edges between A and B. Put J = G − R. Agent 4 (§2, §3 and §5) proved the following for every colouring of J:
- every a ∈ A has the palette U_A, and every b ∈ B has the palette U_B;
- U_A and U_B are disjoint sets of 5 colours, each seen with no repeats. Call the eleventh colour e;
- C has no outside neighbours, and no outside vertex meets both A and B;
- an outside neighbour of R has at most two neighbours in R. If it has two, it has exactly ten neighbours in J, one in each other colour;
- an outside neighbour of A and an outside neighbour of B are not adjacent if both have two neighbours in R. (Otherwise swapping their two colours changes the palettes of two vertices of A but not of the other three.)

Call an outside neighbour of A an *A-site*, and similarly for B.

**Lemma 3.**
1. For every A-site s, every vertex of A is in B₁(s) ∪ B₂(s), and similarly for B-sites.
2. If s is an A-site and t is a B-site, and they are not adjacent, then J/{s = t} is not biplanar.
3. If s and s′ are non-adjacent outside neighbours of the same vertex of A, then J/{s = s′} is not biplanar.

*Proof.*
1. If x ∈ A were free for s, Lemma 1(c) would give φ(s) ∉ P(x) = U_A. But φ(s) ∈ U_A.
2. Identifying s and t would give a smaller biplanar graph, hence a colouring of J with φ(s) = φ(t). But φ(s) ∈ U_A, φ(t) ∈ U_B, and the two sets are disjoint. Agent 4 already proves this (§6).
3. Identifying s and s′ would repeat a colour among the five outside neighbours of that vertex. ∎

Two vertices in different components of Lᵢ − R, or on a common face of it, can be identified within layer i. Two outside vertices that both have layer-i neighbours in one component of Lᵢ[R] do share such a face, the one that contains that component.

**Lemma 4.** Let s be an A-site, and let a ∈ A be not adjacent to s. Then there is a layer i in which a has a neighbour in Kᵢ(s), and s has no neighbour in the component of Lᵢ[R] that contains a. The same holds for B.

*Proof.* Otherwise a and s can be identified in both layers of G − (R − a):
- in a layer where a has no neighbour in Kᵢ(s), they lie in different components;
- in a layer where s has a neighbour in the component P of Lᵢ[R] that contains a, contract P and one edge from s to it. The new vertex has all the neighbours of a and of s outside R.

So the identified graph is biplanar, and it is smaller than G. As in Lemma 1(c), J gets a colouring with φ(s) ∉ P(a) = U_A. But φ(s) ∈ U_A. ∎

**Lemma 5.** No layer contains all ten edges between two vertices of C and A. The same holds for B.

*Proof.* Suppose c, c′ ∈ C are joined to all of A in layer 1. This K₂,₅ has five faces. Each has two vertices of A on its boundary, and these are neighbours in the cyclic order round c.
- So every K₁(s) has neighbours at no more than two vertices of A.
- A layer-1 edge inside A also joins two such neighbours. So L₂[A] contains a K₅ minus a five-cycle, which is connected.

Let s be an A-site. At least three vertices of A are not adjacent to s, and K₁(s) misses one of them, a. By Lemma 4, a has a layer-2 neighbour outside R, and s has no layer-2 neighbour in A. The second statement holds for every A-site. So no vertex of A has an outside neighbour in layer 2, against the first statement. ∎

**Theorem 2.** Let G be as in the setting, with k = 11 and Δ(G) = 12. Then no two K₈s of G share three vertices.

With Theorem 1 and Agent 4's classification, all K₈s of G are pairwise disjoint.

*Proof.* Suppose A ∪ C and B ∪ C are such a pair. Put each edge of G in exactly one layer.

**Step 1: every pairing is blocked.** A *pairing* {a b | a′ b′} takes two different vertices a, a′ of A and two different vertices b, b′ of B. There are 10 · 20 = 200 of them. In each layer:
- delete R except these four vertices, and delete the edges among the four;
- identify a with b, and call the result x; identify a′ with b′, and call the result x′;
- add the edge xx′.

If both results were planar, they would give a biplanar graph with |J| + 2 vertices. It is smaller than G, so it has an 11-colouring, and that colours J. The vertex x sees all of U_A ∪ U_B, so it has colour e. So does x′, but x and x′ are adjacent. So for every pairing the result is nonplanar in some layer. Say that the pairing is *blocked* in that layer.

**Step 2: only a crossing word blocks.** Let P be a component of Lᵢ[R] that contains a, a′, b, b′, and let K be a component of Lᵢ − R. Since P is connected and disjoint from K, it lies in one face of K. So the edges from K to P have a cyclic order round K. Write down their ends in P in this order, and merge equal neighbours. This is the *word* of K.
- Its letters are in A ∪ B, because C has no outside neighbours.
- It has no pattern r s r s. The closed curve through K and r would separate the two places where s occurs.

A word *crosses* the pairing if {a, b} and {a′, b′} alternate in it: a letter of the first set, one of the second, one of the first, one of the second. If the word of K does not cross, then x and x′, with their edges to K and the edge xx′, can be drawn in that face of K. The graphs obtained in this way for the various K share only the edge xx′, so together they are planar. So a pairing inside P that is blocked in layer i is crossed by some word in layer i.

**Step 3: what a word costs.** Put slack(P) = 3|P| − 6 − |E(Lᵢ[P])|. Let K₁, …, K_m be the components of Lᵢ − R whose words cross some pairing, and let n₁, …, n_m be the lengths of those words. Then:
- Σ (nⱼ − 2) ≤ slack(P);
- if m = 1, then n₁ − 1 ≤ slack(P).

To see this, contract each Kⱼ to a vertex zⱼ, and keep one edge for each letter of its word. With Lᵢ[P] this is a connected plane multigraph M. It has no face of length below 3, since a face of length 2 would be two equal neighbours in a word. Euler's formula gives

  Σⱼ (nⱼ − 3) + Σ (|g| − 3) = slack(P),

where g runs over the faces of M. A crossing word has letters from both A and B, so at least twice an A-letter stands next to a B-letter. Call the corner of M at zⱼ between those two edges a *switch*. The face at a switch is not a triangle, because A and B are not joined.
- If m = 1, no face has two switches, because M − z₁ = Lᵢ[P] is connected. So Σ (|g| − 3) ≥ 2, which gives the second claim.
- In general, a face g with t switches has |g| − 3 ≥ t/2. For t ≤ 2 this is |g| ≥ 4. For t ≥ 3, no two of the zⱼ are adjacent, so |g| ≥ 2t, and 2t − 3 ≥ t/2. There are at least 2m switches, so Σ (|g| − 3) ≥ m. This gives the first claim.

**Step 4: layers that are not connected.** Suppose L₂[R] is not connected, and let X be a union of some of its components, with |X| ≤ 6. All edges between X and R − X lie in layer 1, so they form a planar graph. `check_pair.py layers` finds nine possible types (|X ∩ A|, |X ∩ B|, |X ∩ C|), up to exchanging A and B:
- (0,0,2), (4,0,2) and (5,0,1). Here layer 1 contains all edges between two vertices of C and all of A, or all of B. Lemma 5 excludes this.
- (0,0,1), (1,0,0), (1,0,1), (1,1,0), (1,1,1) and (2,0,0).

So no union of components has between 4 and 9 vertices. Adding the components one at a time then shows that one of them, P₂, has at least ten vertices. The rest, X₂ = R − P₂, is empty or has one of the last six types. The same holds in layer 1, with P₁ and X₁.

Suppose X₁ and X₂ are both non-empty. An edge from X₁ to its complement is in layer 2, and an edge from X₂ to its complement is in layer 1. So a vertex in both sets has all its neighbours in X₁ ∪ X₂. That is impossible, since it has at least seven neighbours in R. So the sets are disjoint, and for the same reason no edge joins them. Every vertex of C is joined to all of R, and A and B are cliques. So one of X₁, X₂ consists of one or two vertices of A, and the other of one or two vertices of B.

**Step 5: counting.** Let S be the sum of slack(P₁) in layer 1 and slack(P₂) in layer 2. Since R has 53 edges,

  S = 13 − 3(|X₁| + |X₂|) + (layer-1 edges inside X₁) + (layer-2 edges inside X₂).

Consider the pairings with no vertex in X₁ ∪ X₂. By Steps 1 and 2 each is crossed by some word. By Step 3 the lengths of these words satisfy n − 1 ≤ S if there is one word, and Σ (nⱼ − 2) ≤ S if there are more. (Dropping the letters in X₁ ∪ X₂ only shortens a word.)

`check_pair.py table` lists all words of length up to 14 and counts how many pairings each one crosses. [pair_words.cpp](pair_words.cpp) computes the same table with a different generator. The result:

| Outside the main components | S | Pairings to cross | If one word crosses all: S must be at least | If there are more words: they cross at most |
| --- | --- | --- | --- | --- |
| nothing | 13 | 200 | **13** | 194 |
| c | 10 | 200 | 13 | 104 |
| a | 10 | 120 | 11 | 94 |
| a, c | 8 | 120 | 11 | 49 |
| a, b in one layer | 7 | 72 | 10 | 24 |
| a, b, c | 6 | 72 | 10 | 16 |
| a, a′ | 8 | 60 | 9 | 42 |
| a in one layer, b in the other | 7 | 72 | 10 | 24 |
| a, a′ in one layer, b in the other | 5 | 36 | 8 | 9 |
| a, a′ in one layer, b, b′ in the other | 3 | 18 | 7 | 0 |

The column S gives the largest possible value. Only the first line survives. There both layers of R are connected, and a single word of length 14, in layer 2 say, crosses all 200 pairings. It uses all 13 units of slack. So L₁[R] has none: it is a triangulation.

**Step 6: the last word.**
- *Each A-site has all its neighbours in R in one layer.* Otherwise Lemma 4 makes it adjacent to all of A, but it has at most two neighbours in R. Lemma 4 also shows that, in the other layer, its component has a neighbour at every vertex of A that is not adjacent to it.
- *Some A-site s has its neighbours in R in layer 2.* Otherwise no vertex of A has an outside neighbour in layer 2, but the previous point needs one. In the same way, some B-site t has its neighbours in R in layer 2.
- K₁(s) lies in a triangular face of L₁[R], and it has neighbours at three or more vertices of A. So it has neighbours at exactly three vertices of R, all in A, and s is adjacent to the other two vertices of A. In the same way K₁(t) has neighbours at three vertices of B only, and t is adjacent to two vertices of B.
- So K₁(s) ≠ K₁(t), and in layer 2 both s and t have neighbours in the connected graph L₂[R]. If they were not adjacent, they could be identified in both layers, against Lemma 3(2). So they are adjacent. But both have two neighbours in R, which Agent 4's last fact excludes. ∎

**Remarks.**
- *A second way to do Step 6.* The only words of length 14 that cross all 200 pairings are a₁a₂a₁a₃a₄a₅b₁b₂b₃b₄b₅a₅a₄a₃ and the same word with A and B exchanged. The repeated letters close nested curves, so in layer 2 they separate most of R. All separated pairs that are adjacent in G are then joined in layer 1. `check_pair.py last` tries every placement of C, and layer 1 is never planar.
- *Controls.* `check_pair.py random` builds random plane layers with the pair inside them. In a one-minute run it had 613 layers and 680 words. All 29,815 pairings that no word crosses gave a planar result in Step 2, and the inequalities of Step 3 held every time.
- *Where the proof is tight.* One word of length 14 costs exactly 13. A pair with one more unit of slack would need another argument.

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

### Links to vertices that are not free

A link does not need x to be free for s.

**Lemma 6.** Let s be an outside vertex and let x ∈ Q be not adjacent to s. Suppose that in each layer i
- x ∉ Bᵢ(s), or
- s has a layer-i neighbour in the component of Lᵢ[Q] that contains x.

Then s and x can be identified as in Lemma 1(b), so J has a colouring with φ(s) ∉ P(x).

*Proof.* As for Lemma 4. In a layer of the first kind, s and x lie in different components. In a layer of the second kind, contract the component of Lᵢ[Q] that contains x, together with one edge from s to it. ∎

For example, suppose L₁[Q] is connected and s has a neighbour in Q in layer 1. Then only layer 2 matters: s can be linked to every x ∉ B₂(s) that it is not adjacent to. The rules above hold for these links too, because they use only the colourings.

### The smallest configuration the rules cannot handle

**It has three outside components.** Call the components of L₁ − Q and of L₂ − Q *outside components*. There are always at least three of them. If L₁ − Q and L₂ − Q were both connected, any outside vertex would reach every vertex of Q through its two components, because every vertex of Q has an outside neighbour. That is impossible, since K₉ is not biplanar. Three are enough to block all the rules, as follows.

**It is biplanar.** [lone-k8-example.json](lone-k8-example.json) is a biplanar graph with 60 vertices, 334 edges and maximum degree 12. It contains a K₈ whose vertices all have degree 12.
- In layer 1 the 52 outside vertices form one component, which reaches six vertices of the K₈. In layer 2 they form two components, with 47 and 5 vertices, which reach four vertices each.
- No two identifications can be made at one vertex of the K₈. `check_lone_k8.py example` tries every such pair on its own, 7,520 in total, and tests whether both layers stay planar.
- Each rule above for a K₈ without a degree-11 vertex contains such a pair. There is a reason. The rule has to exclude type (b), and in a colouring of that type the five outside neighbours of each vertex of Q show at least four colours. At most one of the five has a colour that is missing from another palette, and none has if a colour is repeated. To contradict this at one vertex takes two identifications there.

So these rules cannot close the lone K₈ case by themselves, even with Lemma 6. A proof has to use something else, such as the low vertices, a second K₈ or the exchange arguments of Cranston and Rabern.

*Limits of the example.*
- It is 8-colourable, and some of its vertices have degree 8 to 10. So it is not a counterexample to anything. It only shows what the rules can and cannot do.
- Only its two given layers were used. Another split of the same graph might allow more.
- Pairs were tested, not larger sets. A larger set can keep a layer planar when the pair inside it does not. That cannot happen if the merging follows the faces of a drawing, meaning that the vertices are joined by new edges that cross nothing and the new edges are then contracted. Leaving out some of the new edges is always allowed, so such a set contains a possible pair. The merges in Lemmas 1, 4 and 6 can all be done this way.
- The rules look at one vertex of Q at a time. A rule that combines several vertices of Q through the outside neighbours they share was not looked for.
- The rules for a K₈ with a degree-11 vertex were not tested on an example.

**A fact about K₈ found on the way.** Split K₈ into two planar layers. Then no face of a layer has seven of the eight vertices on it. So in one layer an outside component reaches at most six vertices of a K₈. An outside vertex reaches at most six in one layer and five in the other. This rules out the first configuration we expected to be a problem, one large component in each layer with both reaching the same seven vertices. `check_lone_k8.py face` proves the first statement by listing all 330 triangulated heptagons with one inner vertex, the number that Brown's formula gives. `check_lone_k8.py splits` checks all three statements on the 1,104 splits of K₈.

## Files

- [review_clm0157.py](review_clm0157.py) holds the checks described in the review below. It takes about a minute.
- [check_pair.py](check_pair.py) holds the checks for Theorem 2: `table` (about a minute), `layers`, `last` and `random [SECONDS]`. [pair_words.cpp](pair_words.cpp) is the second program for the table (6 seconds).
- [check_lone_k8.py](check_lone_k8.py) holds the checks for Section 5: `face`, `splits` (seven minutes) and `example` (20 seconds), which reads [lone-k8-example.json](lone-k8-example.json).
- [check_delta12.py](check_delta12.py) runs randomised exact checks of the list-colouring steps: Theorem 1 Step 1, the two failure types, Lemma 2, and the merge rules. Run it with `.venv/bin/python upper-bound/delta-twelve/check_delta12.py [SECONDS]`. The option `--solver` also rebuilds K₁₀ minus a triangle and runs the exact solver and drat-trim on it.
- [BK_PREPRINT.md](BK_PREPRINT.md), with [check_bk.py](check_bk.py) and [bk_critical5.cpp](bk_critical5.cpp), covers the Borodin–Kostochka preprint.
- Claims: [CLM-0157](../../catalogue/CLAIMS.md) for Theorem 1, [CLM-0162](../../catalogue/CLAIMS.md) for Theorem 2, [CLM-0163](../../catalogue/CLAIMS.md) for the conditional result and [CLM-0164](../../catalogue/CLAIMS.md) for the lone K₈ example.

## Review, 22 December 2026

A second session of the same kind of agent checked every step of Theorem 1, Lemmas 1–3 and the merge rules, and found no error. This is a recheck, not an outside review. Theorem 2 with Lemmas 4 and 5 was added afterwards by that second session, so this review does not cover it.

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
