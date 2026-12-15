# Operation Sulanke II — theorems and proofs

Status labels follow [AGENTS.md](../../AGENTS.md): **proved** (complete argument here), **checked** (finite exact computation with replay), **heuristic**, **UNKNOWN**. Novelty is not claimed for elementary statements. Theorem A is a direct consequence of the Gallai–Edmonds decomposition and is probably folklore.

Notation. For a graph G, a *dual weighting* is w: V → ℤ≥0 together with a *capacity* A such that every independent set I has w(I) ≤ A. LP duality gives χ_f(G) ≥ w(V)/A. An independent set is *tight* if w(I) = A. Weight-0 vertices are allowed and belong to tight sets freely.

## Theorem P — LP-boundary lattice certificates (proved)

Let (w, A) be a dual weighting with w(V) = kA. Suppose there is a prime p and g: V → GF(p) such that g(I) = 0 for every tight independent set I, while g(V) ≠ 0. Then χ(G) ≥ k+1 and χ_f(G) ≥ k.

*Proof.* A proper k-colouring partitions V into independent sets I_1,…,I_k with Σ w(I_j) = kA and w(I_j) ≤ A. Hence every w(I_j) = A, so every class is tight and g(V) = Σ g(I_j) = 0, a contradiction. The fractional bound is weak LP duality. ∎

*Remarks.*
1. Equivalently, 1_V lies outside the GF(p)-span of the tight sets. No real-linear certificate exists when the tight sets carry a fractional exact cover. With a fractional cover x by tight sets, every real g with g(I) = c on tight sets gives g(V) = Σ x_I g(I) = kc. So **only modular certificates can separate χ from χ_f at the LP boundary**.
2. If w(V) = kA − r with slack r > 0, the same argument applies with "tight" replaced by "weight at least A − r". This version covers obstructions strictly inside the boundary.
3. The certificate is local and countable. With |S| odd and g = 1_S, it says that no tight independent set meets S in an odd number of vertices. Zero such sets, plus zero minimal sets of weight above A, certifies χ ≥ k+1 **without any SAT call**. That is the objective of [the parity annealer](tools/parity_anneal.py).

## Theorem A — vertex-critical graphs with α ≤ 2 (proved, elementary)

Let G be vertex-critical with α(G) ≤ 2. Then the complement Ḡ is a disjoint union of connected factor-critical graphs F_1,…,F_t,K_1,…,K_1, so G is the join K_s ∨ F̄_1 ∨ … ∨ F̄_t. Each F_i is triangle-free with |F_i| ≥ 5 odd. Moreover
χ(G) = s + Σ (|F_i|+1)/2 and χ_f(G) = s + Σ |F_i|/2, so χ − χ_f = t/2.

*Proof.* Colour classes have at most two vertices, and a class of size two is an edge of Ḡ. Hence χ(G) = n − ν(Ḡ). Fractionally, the classes are singletons and edges of Ḡ, so χ_f(G) = n − ν_f(Ḡ), with ν_f the fractional matching number. Vertex-criticality gives χ(G − v) = χ(G) − 1, that is ν(Ḡ − v) = ν(Ḡ) for every v: every vertex is missed by some maximum matching. In the Gallai–Edmonds decomposition, then D(Ḡ) = V, so every component of Ḡ is factor-critical (Gallai's lemma). Vertices in different components are adjacent in G. A factor-critical graph is odd, so ν = (|F|−1)/2. For |F| ≥ 3 it has a fractional perfect matching: for U ≠ ∅ pick v ∈ U; Tutte's condition in F − v gives i(F−U) ≤ odd(F−U) ≤ |U|−1. Triangle-freeness is α(G) ≤ 2, and a triangle-free factor-critical graph on three vertices does not exist. ∎

## Theorem B — every α ≤ 2 nine-critical biplanar graph is K_s ∨ F̄ with χ_f = 17/2 (proved)

Let G be biplanar, 9-vertex-critical, with α(G) ≤ 2. Then G = K_s ∨ F̄ for one connected triangle-free factor-critical F on 17 − 2s vertices, 0 ≤ s ≤ 6, and χ_f(G) = 17/2.

*Proof.* By Theorem A, G = K_s ∨ F̄_1 ∨ … ∨ F̄_t with s + Σ k_i = 9, where |F_i| = 2k_i − 1 ≥ 5. Suppose t ≥ 2. Pieces are completely joined, so G ⊇ K_{a,b} with a = |F_1| and b = |F_2|. Each page restricted to K_{a,b} is planar bipartite, so ab ≤ 2(2(a+b) − 4), that is (a−4)(b−4) ≤ 8. This excludes every pair with both sizes at least 7. The remaining cases have a = 5. A triangle-free factor-critical graph on five vertices is C5 (any non-bipartite triangle-free graph on five vertices is C5, and a chord makes a triangle). Using Euler's bound e(G) ≤ 6n − 12 and Mantel's bound e(F) ≤ ⌊|F|²/4⌋:

| pieces | s | n | e(G) ≥ | 6n−12 |
| --- | ---: | ---: | ---: | ---: |
| 5, 5 | 3 | 13 | 78 − 10 = 68 | 66 |
| 5, 7 | 2 | 14 | 91 − 5 − 12 = 74 | 72 |
| 5, 9 | 1 | 15 | 105 − 5 − 20 = 80 | 78 |
| 5, 11 | 0 | 16 | 120 − 5 − 30 = 85 | 84 |
| 5, 5, 5 | 0 | 15 | 105 − 15 = 90 | 78 |

All are impossible, so t = 1 and χ_f = s + (17−2s)/2 = 17/2. ∎

*Consequences.*
- In the α = 2 world the ninth colour is always one odd anti-component, always exactly half a colour above χ_f.
- Euler gives ranges for e(F): s=6: e(F)=5 (Sulanke); s=5: 6–12; s=4: 12–20; s=3: 19–30; s=2: 27–42; s=1: 36–56; s=0: 46–72. The upper ends use Mantel.
- The discovery engine's α=2 cores realise s = 6, 5, 4, 3, 1 (table in [AUTOPSY.md](AUTOPSY.md)). **s = 2 and s = 0 are realised too (checked)**: [certificates/alpha2-s2-15-75](certificates/alpha2-s2-15-75) is K2 ∨ F̄ with F on 13 vertices and 30 edges. [certificates/alpha2-s0-17-88](certificates/alpha2-s0-17-88) has no universal vertex, F on 17 vertices with 48 edges, and is K8-free (ω = 7). Both are vertex-critical, DRAT-verified, have χ_f = 17/2 and pass the independent replay. So every case of Theorem B occurs, and the theorem is sharp.
- Any χ_f ≤ 8 obstruction must have α ≥ 3, or else a non-critical α ≤ 2 graph whose cores are all K_s ∨ F̄. The latter is impossible because χ_f is monotone.

## Theorem H — the exact fractional number of a Hajós join (proved)

Let H = G_1 Δ G_2 be obtained from G_1 − xy_1 and G_2 − xy_2 by identifying the two copies of x and adding y_1y_2. For t ≥ 3 define τ_t(G_i, xy_i) as the least total weight of sets containing both x and y_i, over fractional colourings of G_i − xy_i of total weight t that cover every vertex exactly once. (Shrinking sets makes exact coverage free.) Then

**χ_f(H) = min { t ≥ 3 : τ_t(G_1, xy_1) + τ_t(G_2, xy_2) ≤ 1 }.**

*Proof.* (≤) Take optimal colourings μ_1, μ_2. The x-containing sets have weight 1 on each side. Split them as A_i (containing y_i, weight τ_i) and B_i (the rest). Since τ_1 ≤ 1 − τ_2, the x-sets can be coupled measure-preservingly with A_1 opposite B_2 and A_2 opposite B_1. The x-free sets have weight t − 1 on each side. Their y_i-containing parts have weights 1 − τ_i, and since 2 − τ_1 − τ_2 ≤ t − 1 for t ≥ 3 they can be coupled disjointly. Unions of coupled sets are independent in H and cover each vertex once, with total weight t. (≥) Restricting a fractional t-colouring of H gives colourings of G_i − xy_i. The x-sets of H have weight 1, and those containing y_1 and those containing y_2 are disjoint because y_1y_2 ∈ E(H). So τ_1 + τ_2 ≤ 1. ∎

*Biplanarity (proved).* If G_1 and G_2 are biplanar and the deleted edges lie on the same page (swap the pages of G_2 if needed), H is biplanar. On that page, x and y_i are cofacial after the deletion. Take both drawings with that face outermost, glue at x, and add y_1y_2 in the outer face. The other page is a 1-sum. Every graph built here is also re-checked by NetworkX planarity of both layers.

*Checked consequences* ([data/hajos.json](data/hajos.json)):
- For Sulanke's graph S, τ_t is 8.5 − t for a K6 edge and 2(8.5 − t) for a K6–C5 or C5 edge.
- All 24 labelled joins S Δ S are biplanar. They give χ_f = 8, 49/6 or 33/4 exactly as the formula predicts; only clique–clique joins reach the boundary 8.
- A Sulanke centre with r clique-edge leaves (a K6 matching) has χ_f = (8.5 + 7.5r)/(1 + r): 8, 47/6, 31/4 for r = 1, 2, 3. These are certified directly at r ≤ 3.
- A complete ternary tree of depth D has χ_f = (22.5·2^D − 7)/(3·2^D − 1). This follows from the recursion τ_d = 6.5 − t + 2τ_{d−1} and tends to 15/2. All of these are 9-chromatic and biplanar.
- So **ordinary Hajós composition of biplanar nine-chromatic graphs gives integer obstructions at least 1 + 1/2 colours above their fractional number**. The composition never raises χ, so it is an integer *preserver*, not an amplifier. Fractional nonamplification was proved earlier ([Critical Bridge](../../research/ai-agent-c/2026-12-08-operation-critical-bridge/README.md)); Theorem H gives the exact value.

## Theorem N — what a ten-colour witness must look like (proved, given the cited facts)

Suppose G is biplanar with χ(G) ≥ 10. Then:
1. α(G) ≥ 3 (Szeider, source-stated).
2. If χ_f(G) ≤ 9, the conjectured F9 regime, then every 10-chromatic subgraph has integer excess at least 1. If moreover χ_f = 9 with an optimal dual weighting (w, A), the obstruction is exactly the absence of an exact cover of V by tight sets. Its linear relaxations are the modular certificates of Theorem P; real ones cannot exist (Remark 1).
3. Hajós joins cannot supply this excess from nine-chromatic parts (they preserve χ). Ordinary Hajós joins of non-biplanar ten-chromatic parts are non-biplanar ([Critical Bridge](../../research/ai-agent-c/2026-12-08-operation-critical-bridge/README.md)).

This motivates the search objective of the parity annealer: build the LP boundary W = 9A and a modular certificate simultaneously, rather than seeking χ_f > 9.

## Theorem D — non-neighbourhood descent at the nine-colour boundary (proved)

Let (w, A) be a dual weighting of G, and write N̄(v) = V \ N[v].
1. For every vertex v, (w restricted to N̄(v), A − w(v)) is a dual weighting of G[N̄(v)]. Hence w(N̄(v)) ≤ (A − w(v))·χ_f(G[N̄(v)]) ≤ (A − w(v))·χ(G[N̄(v)]).
2. Suppose w(V) = 9A. Then either every vertex lies in a tight set, or χ_f(G) > 9.
3. Suppose w(V) = 9A and χ_f(H) ≤ 9 for every induced subgraph H of G (conjecture F9). Then **w(N(v)) ≥ 8·w(v) for every vertex v**.

*Proof.*
1. If I is independent in G[N̄(v)], then I ∪ {v} is independent in G, so w(I) ≤ A − w(v). The bound follows from weak duality applied to any fractional colouring of G[N̄(v)].
2. If v lies in no tight set, every independent set containing v has weight at most A − 1. Raising w(v) by one keeps the weighting valid, and the new total 9A + 1 gives χ_f > 9.
3. Write W = w(v) + w(N(v)) + w(N̄(v)). By part 1 and the hypothesis, w(N̄(v)) ≤ 9(A − w(v)). Substituting into W = 9A gives the bound. ∎

So a nine-colour boundary is self-similar: every non-neighbourhood is itself a near-boundary instance at capacity A − w(v). Where that smaller instance has α ≤ 2, Szeider's theorem replaces F9, and the bound becomes unconditional (Lemmas T3 and T4).

## Lemma T4 — the template with weights {1, 2} and capacity 4 (proved; (c) uses Szeider)

Let G be biplanar with a dual weighting w: V → {1, 2}, A = 4 and W = 36. Weight-0 vertices may be deleted, which keeps the dual valid on the support. Let H and L be the vertices of weight 2 and 1 respectively.
- (a) α(G[H]) ≤ 2, so the complement F of G[H] is triangle-free.
- (b) For heavy x, C_x = H ∩ N̄(x) = N_F(x) is a clique, complete to U_x = L ∩ N̄(x), and α(G[U_x]) ≤ 2. So G[N̄(x)] = K_{|C_x|} ∨ G[U_x] has α ≤ 2.
- (c) By Szeider's theorem G[N̄(x)] is 9-colourable, and each class weighs at most 2. So w(N̄(x)) = 2|C_x| + |U_x| ≤ 18 and **w(N(x)) ≥ 16 for every heavy x**. Likewise |H| ≤ 18, with equality only if L = ∅.
- (d) Every independent heavy pair dominates G − {x, y}.
- (e) If |C_x| ≥ 5 then |U_x| ≤ 4 + 8/(|C_x| − 4). This is the page bound (a−4)(b−4) ≤ 8 for the complete bipartite graph between C_x and U_x.
- (f) *Parity filter.* Let S ⊆ L be odd and met evenly by every tight set. Then, for each heavy x, S ∩ U_x is complete to U_x \ S in G.

*Proof.* Each statement compares an independent set with capacity 4:
- three heavy vertices weigh 6;
- x, together with a heavy vertex and any other vertex of N̄(x), weighs at least 5;
- x with three independent lights weighs 5;
- a heavy pair with a light weighs 5;
- for (f), x with an independent light pair {a, b} is tight and must meet S evenly. ∎

## Lemma T3 — the template with weights {1, 2} and capacity 3 (proved; (c) uses Szeider)

Let G be biplanar with w: V → {1, 2}, A = 3 and W = 27.
- (a) H is a clique, so |H| ≤ 8.
- (b) For heavy x, N̄(x) is a clique of lights.
- (c) For light z, every heavy vertex of N̄(z) is adjacent to all other vertices of N̄(z), and the lights of N̄(z) have α ≤ 2. So α(G[N̄(z)]) ≤ 2, and by Szeider w(N̄(z)) ≤ 18, that is **w(N(z)) ≥ 8**.
- (d) α(G[L]) ≤ 3.
- (e) *Parity filter.* If S ⊆ L is odd and met evenly by every tight set, then every heavy vertex is adjacent to all of S. The reason is that {x, z} with z ∈ S is tight whenever x and z are non-adjacent. If moreover G[S] = C5, then G ⊇ K_{|H|} ∨ C5, and Euler's bound C(h,2) + 5h + 5 ≤ 6(h+5) − 12 forces **|H| ≤ 6**, hence |L| ≥ 15 and n ≥ 21. ∎

These lemmas are used below as structural filters. They do not by themselves exclude either template: the edge counts they give are satisfiable. See [BOUNDARY.md](BOUNDARY.md).
