# Operation Sulanke III — is there an 18-vertex biplanar graph with α ≤ 2?

Lower-bound workstream ([AGENTS.md](../../../AGENTS.md)). Status labels: **proved** (complete argument here), **checked** (exact finite computation, replayable), **source-stated**, **heuristic**, **UNKNOWN**.

## 0. Answer so far

The question is **not fully decided**. What is decided:

| Statement | Status |
| --- | --- |
| Szeider leaves order 18 open: it is the only order left for α = 2 in Gethner–Sulanke Open Problem 2, and the universal-vertex case is excluded (his Lemma 3) | source-stated (§1) |
| An 18-vertex biplanar G with α(G) ≤ 2 contains a spanning subgraph G₀ that is also biplanar with α ≤ 2, whose complement H₀ is **maximal triangle-free** (MTF), with Δ(H₀) ≤ 8, α(H₀) ≤ 8 and 57 ≤ e(H₀) ≤ 72 | proved (Lemma M, §2) |
| There are exactly **7,755** such H₀ up to isomorphism | checked (§3) |
| Every one is a clique blow-up (false twins in H₀), over 79 twin-free quotients; every one passes the subset Euler bound, and none of the 200 tested fails the bipartite-join bound | checked (§4); so **edge counting over subsets does not decide the question** |
| The **4,061 tight candidates** (e(H₀) = 57, so G₀ would be the edge-disjoint union of two triangulations) all have non-biplanar complements, each with a DRAT-verified refutation | checked (§6) |
| **558** slack candidates (all 79 with s ≥ 7, and others at s = 2…6) contain a 17-vertex C₅ clique blow-up certified non-biplanar in the repository (CLM-0092/0105), so they are excluded by heredity | checked: containments verified edge by edge; all 21 certificates replayed in this session, with regenerated CNF sha256 matching and drat-trim VERIFIED (§7.2–7.3) |
| 4 further s = 1 candidates decided directly | checked (§7.4) |
| The remaining **3,132** candidates, s = 1…6 | **UNKNOWN**; estimated 31–684 CPU-hours with the present decider, which is not launched (§7.4) |

So 4,623 of the 7,755 candidates are excluded. **An 18-vertex biplanar graph with α ≤ 2 exists if and only if the complement of one of the 3,132 explicit graphs in [data/remaining18.g6](data/remaining18.g6) is biplanar.**

**Theorem 18₀ (checked).** In any 18-vertex biplanar graph with α ≤ 2, every edge-minimal spanning subgraph with α ≤ 2 has at most 95 edges (§6). Moreover its complement is isomorphic to one of the 3,132 remaining graphs; this part also uses the earlier programme's C₅ certificates (§7.2–7.3).

## 1. Literature (source-stated)

Szeider, *Biplanar graphs with independence number two are 9-colorable*, arXiv:2609.28102v1 (23 Sep 2026), read in full on 15 Dec 2026. The Zenodo record 22913639 returned HTTP 403 to this container, so its archive was not inspected.

- Theorem 1: every biplanar graph with α ≤ 2 is 9-colourable, hence has at most 18 vertices. Theorem 2: no 19-vertex biplanar graph has α ≤ 2.
- Lemma 3: no 18-vertex biplanar graph **with a universal vertex** has α ≤ 2 (4 SMS candidates, refuted with Lean-checked LRAT).
- Section 7, verbatim: *"A biplanar graph on 18 vertices with independence number 2 would have ratio 1/9 < 2/17; by Theorem 1, 18 is the only order left for an example with independence number 2, since smaller orders give ratio at least 2/17, and the conditions of Lemma 6 adapt to order 18."* This is listed among the questions that "remain open".
- Method used there (and adapted below): extend each planar layer to a sphere triangulation (X2); refute "U is a union of two sphere triangulations" by SAT with lazy link and connectivity cuts.

So the maximum order of an α ≤ 2 biplanar graph is 17 or 18. Seventeen is attained (Gethner–Sulanke's eight 17-vertex graphs; [certificates/alpha2-s0-17-88](../certificates/alpha2-s0-17-88)).

## 2. The reduction (proved)

Throughout, G is biplanar on V with |V| = 18 and α(G) ≤ 2, and complements are taken in K₁₈.

**Lemma M (minimal reduction).** There is a spanning subgraph G₀ ⊆ G such that G₀ is biplanar, α(G₀) ≤ 2 and H₀ = complement(G₀) is maximal triangle-free. Moreover Δ(H₀) ≤ 8, α(H₀) ≤ 8, 57 ≤ e(H₀) ≤ 72 and Δ(H₀) ∈ {7, 8}.

*Proof.* Delete edges of G one at a time while α stays at most 2; the result G₀ is edge-minimal with α(G₀) ≤ 2 and is biplanar by (X1). Its complement H₀ is triangle-free, and adding any non-edge of H₀ (deleting an edge of G₀) creates an independent triple of G₀, i.e. a triangle of H₀; so H₀ is maximal triangle-free. An independent set of H₀ is a clique of G₀, and K₉ is not biplanar (classical; source-stated, as in Szeider (X3)), so α(H₀) ≤ 8. Since H₀ is triangle-free, N_{H₀}(v) is independent, so Δ(H₀) ≤ 8 and e(H₀) ≤ 72. Euler gives e(G₀) ≤ 6·18 − 12 = 96, so e(H₀) ≥ 153 − 96 = 57. Then Σ deg ≥ 114 > 6·18 forces Δ(H₀) ≥ 7. ∎

**Lemma Q (structure through a maximum-degree vertex).** Let H be maximal triangle-free on n vertices, v a vertex of maximum degree d, N = N(v), R = V − N[v] and Q = H[R]. Then
1. Q is triangle-free with Δ(Q) ≤ d − 1;
2. for every x ∈ N, S_x = N(x) ∩ R is a **maximal independent set of Q** with |S_x| ≤ d − 1;
3. every w ∈ R lies in some S_x;
4. every non-adjacent pair of Q with no common neighbour in Q lies in a common S_x.

Conversely, a triangle-free Q with a multiset {S_x} satisfying 2–4 and the degree caps defines a maximal triangle-free graph with maximum degree d (vertex v joined to the d vertices x, each x joined to S_x).

*Proof.* N is independent (H is triangle-free). For w ∈ R, v and w are non-adjacent, so they have a common neighbour, which lies in N; hence w has a neighbour in N, and deg_Q(w) ≤ d − 1. For x ∈ N, S_x is independent (no triangle through x). If w ∈ R − S_x, then x and w are non-adjacent, and their common neighbour lies in N(x) = {v} ∪ S_x and not at v; so w has a neighbour in S_x, which proves maximality. Item 4 is the common-neighbour condition for non-adjacent w, w' ∈ R, because the only possible common neighbours outside R are vertices x ∈ N. For the converse, every non-adjacent pair is one of the four types above, and every triangle would need an edge inside N, an edge between v and R, or a triangle inside S_x ∪ {x} or inside Q. None of these exists. ∎

Lemmas M and Q reduce the question to Q on 9 vertices (d = 8) or 10 vertices (d = 7), with each S_x a maximal independent set.

## 3. Exhaustive candidate generation (checked)

[tools/mtfgen.c](tools/mtfgen.c) reads every triangle-free Q on r = 17 − d vertices with Δ(Q) ≤ d − 1, as produced by nauty `geng -t -D(d−1) r`. It enumerates every multiset of d maximal independent sets satisfying Lemma Q and filters by the degree caps, α(H) ≤ 8 and 57 ≤ e(H) ≤ 72. nauty 2.8.8 `labelg` then removes isomorphs. The generation takes under a second.

| d | inputs Q | multisets reaching the leaf test | labelled outputs |
| ---: | ---: | ---: | ---: |
| 8 | 1,896 | 54,622 | 14,081 |
| 7 | 12,073 | 43,130 | 14,235 |
| **non-isomorphic union** | | | **7,755** |

Distribution by e(H₀) (slack s = e(H₀) − 57):

| e(H₀) | 57 | 58 | 59 | 60 | 61 | 62 | 63 | 64 | 65 | 66 | 67 | 68 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| count | 4061 | 1649 | 925 | 437 | 446 | 97 | 61 | 24 | 18 | 15 | 19 | 3 |

**Validation of the generator.** The same program, run for every d, was compared with `geng -t | mtffilter` ([tools/mtffilter.c](tools/mtffilter.c), an independent direct check of the definitions), with identical isomorphism-class sets:
- all maximal triangle-free graphs except the star, n = 6…14: 3, 5, 9, 15, 30, 60, 146, 391, 1273, matching OEIS A216783 minus one;
- constrained runs exercising the edge, degree and α pruning (n, Δ, α, e-range): (12,5,5,20–30) 50; (13,5,5,24–32) 74; (13,6,5,26–39) 72; (14,6,6,30–42) 657; (15,6,6,38–45) 626; (16,6,6,42–48) 1831.

The candidate list is [data/candidates18.g6](data/candidates18.g6).

## 4. Structure and counting filters (checked; no exclusions)

- Every candidate has false twins: vertices with equal H₀-neighbourhoods. In G₀ these are cliques with equal closed neighbourhoods, so **every G₀ is a clique blow-up** of a twin-free quotient. 3,980 candidates have a largest twin class of size 3 and 2,670 of size 4. There are 79 quotient types on 5–17 classes. The most frequent are blow-ups of 11-, 10- and 12-vertex quotients, the 8-vertex Möbius ladder, and C₅ (10 candidates).
- **Subset Euler**: e(G₀[X]) ≤ 6|X| − 12 for all 2¹⁸ subsets X. All 7,755 pass ([tools/eulerfilter.c](tools/eulerfilter.c)).
- **Source-stated necessary conditions**: all 7,755 complements H₀ have a perfect matching (which Szeider's χ ≤ 9 forces at n = 18) and none is bipartite, so these conditions exclude nothing.
- **Bipartite joins**: for disjoint A, B, the G₀-edges between A and B form a bipartite graph, each page of which is planar bipartite, so e_{G₀}(A,B) ≤ 4(|A|+|B|) − 8. The search was exhaustive over all count vectors per twin class, which includes split classes ([tools/bipfilter.c](tools/bipfilter.c)). On the first 200 candidates tested, the best margin is −1 or −2, with no violation; the other candidates were not run through this filter.
- Every 9-vertex local test is void: K₉ − e, K₉ − 2K₂ and K₉ − P₃ are all biplanar (explicit layers found), so beyond α ≤ 8 no 9-set condition holds.

So the 18-vertex question cannot be settled by these edge-counting arguments. It needs genuine planarity reasoning.

## 5. Exact biplanarity test (proved sound)

**Slack identity (proved).** If G₀ ⊆ T₀ ∪ T₁ for sphere triangulations T_i on V (each with 3n − 6 = 48 edges), then |T₀| + |T₁| = |T₀ ∪ T₁| + |T₀ ∩ T₁|, and T₀ ∪ T₁ = E(G₀) ⊔ X with X ⊆ E(H₀). Hence **|X| + |T₀ ∩ T₁| = s := 96 − e(G₀) = e(H₀) − 57**. In particular, for s = 0 the two triangulations are edge-disjoint and partition E(G₀) exactly.

By (X2), G₀ is biplanar iff such T₀, T₁ exist. [tools/facedec3.py](tools/facedec3.py) encodes necessary conditions for them, after Szeider §4 but for "G₀ ⊆ T₀ ∪ T₁":
- (a) face → its three edges; (b) an edge lies in exactly two faces of its layer; (c) each layer has 48 edges; (d) every edge of G₀ is in a layer; (e) every vertex has an edge in each layer;
- (f) slack: at most s pairs are doubled or non-edges of G₀; pairs and triples that would exceed the slack are omitted;
- (h) at most 2n − 4 = 32 faces per layer;
- (k) no layer contains a K₅ of G₀ (every 5-subset of every maximal clique of size ≥ 5);
- (l) no layer contains K₃,₃ between three closed twins and three common neighbours;
- (g, i) symmetry breaking: lex-max over the layer swap and the transpositions of consecutive closed twins;
- (m, n) only when s ≥ 1, so the s = 0 encoding is unchanged: K₉-contraction clauses. Let Q be a K₈ of G₀, r ≠ r′ outside Q, and M = Q − N(r). Clause (m) states that layer i does not contain rr′ together with every r′q, q ∈ M; at most one of these pairs may be a non-edge of G₀. If Q ⊆ N(r) ∪ N(r′), clause (n) states that rr′ is not in both layers.

Lazy cuts are Szeider's link cuts (the link of v is one cycle) and connectivity cuts. They are added until the CNF is UNSAT or a model forms two connected closed surfaces with every link a single cycle. Such a model has Euler characteristic 18 − 48 + 32 = 2, so it is two sphere triangulations; it is re-checked with networkx planarity.

*Soundness (proved).* Let G₀ be biplanar and take triangulations T₀, T₁ ⊇ its layers. The orbit of (T₀, T₁) under the group generated by the layer swap and the automorphisms of G₀ consists of covering pairs, and we pick its lex-max member for the variable order used. Its indicator assignment, with auxiliaries set by their definitions, satisfies (a)–(l):
- (c) and (h) are Euler's formula;
- (k) and (l) are Kuratowski;
- (f) is the slack identity;
- every cut holds in every sphere triangulation;
- (m) and (n) are K₉-minor arguments, after Lemmas B and C of S025 (CLM-0090/0091; novelty not claimed). If T_i contains rr′ and every r′q with q ∈ M, contract rr′ in T_i and delete r′ from T_{1−i}. Both stay planar on Q ∪ {r}, and their union contains K₉: pairs inside Q, and pairs rq with q ∈ N(r), are G₀-edges, so they lie in T₀ ∪ T₁, and contraction and deletion keep them. The pairs rq with q ∈ M come from r′q ∈ T_i. This contradicts (X3). For (n), contract rr′ in both layers.

Every lex-leader clause is of the form "x ≥_lex g·x" for a group element g, which the lex-max member satisfies.

*Controls.*
- Positive: K₈, K₉ − e, K₉ − 2K₂, K₉ − P₃ and Sulanke's K₆ ∨ C₅ are found biplanar (exercising 6-twin symmetry breaking), as is the certified 15-vertex α ≤ 2 graph alpha2-s2-15-75. Returned layers are planar and cover G. They were rerun with (m) and (n) active: Sulanke's graph gets 30 (m) and 5 (n) clauses, alpha2-s2-15-75 gets 16 and 4, and both stay biplanar.
- Randomised ([tools/soundness_test.py](tools/soundness_test.py)): for random pairs of triangulations on 7–14 vertices, possibly minus edges, the true assignment satisfies the CNF in 25/25 trials.
- Randomised, for (m) and (n) ([tools/soundness_lc.py](tools/soundness_lc.py)): K₈ split into two triangulations, 2–6 vertices stacked into random faces of each layer, random flips off the K₈, and random deletions. The true assignment satisfies the CNF in all 14 trials in which (m)/(n) clauses are present. A deliberately unsound variant of (m) (the r′q literals dropped) is rejected in 6 of 7 such trials, so the test does detect unsound clauses.

*Certification.* Every refutation is re-solved from DIMACS (base clauses plus the recorded cuts) by CaDiCaL 1.9.5 writing a DRAT proof, which drat-trim checks ([tools/certify.py](tools/certify.py), [tools/run_batch.py](tools/run_batch.py)).

*Failed or abandoned approaches (recorded; none is used for any claim):*
- Kuratowski CEGAR on edge-layer variables ([tools/bipdec.py](tools/bipdec.py)): no verdict after 15,761 iterations (100 s) on a single tight candidate.
- Face encoding over all pairs and triples ([tools/facedec.py](tools/facedec.py)): 32 s per tight candidate, and the 17-vertex positive control did not finish in 2 minutes. The slack restriction ([tools/facedec2.py](tools/facedec2.py)) fixed this.
- Schnyder-order encoding ([tools/schnyder.py](tools/schnyder.py)): over 110 s on UNSAT candidates, and the 17-vertex control timed out.
- Within facedec3:
  - dense-subset Euler constraints slowed solving (59 s against 33 s);
  - full Aut(G₀) lex-leader clauses gave no gain;
  - an "at least 2n − 4 faces" counter blew up the CNF;
  - all three are switched off.
- Without (m) and (n), the face decider exceeded 400 s on each of the four s = 10–11 candidates tried.
- Class-level bipartite-join search in Python ([tools/twinbound.py](tools/twinbound.py)): too slow, superseded by bipfilter.c.

## 6. The tight case s = 0 (checked)

All **4,061** candidates with e(H₀) = 57 have non-biplanar complements.
- 3,731 were refuted by the base CNF alone.
- 330 needed lazy cuts first, at most 130 cuts for one candidate.
- Every refutation is a CaDiCaL UNSAT whose DRAT proof drat-trim verified.

There is no TIMEOUT, UNCHECKED or BIPLANAR line. Time per candidate, including DRAT checking, had median 2.1 s and maximum 73.3 s, about 4.5 CPU-hours in total. The run used four bounded chunks of at most 25 minutes on this 4-core container. Results, with the cuts needed to rebuild each CNF, are in [data/results_s0.jsonl.gz](data/results_s0.jsonl.gz).

**Theorem 18₀ (checked).** No 18-vertex graph with α ≤ 2 and exactly 96 edges whose complement is maximal triangle-free is biplanar. Equivalently, if G is an 18-vertex biplanar graph with α(G) ≤ 2, then every edge-minimal spanning subgraph of G with α ≤ 2 has at most 95 edges, and its complement is one of the slack candidates of §7.

*Dependencies:*
- (X1) subgraphs of biplanar graphs are biplanar;
- (X2) every planar graph on ≥ 3 vertices is a spanning subgraph of a sphere triangulation;
- (X3) K₉ is not biplanar (classical);
- Euler's formula;
- completeness of §3 (validated against direct generation);
- the soundness argument of §5;
- the DRAT checker.

## 7. The slack cases s ≥ 1 (UNKNOWN)

### 7.1 Structure (checked)

Every slack candidate is a clique blow-up. The high-slack range uses only five twin-free quotients (H₀-quotient: vertices, edges):

| s | count | quotients of H₀ (count) |
| ---: | ---: | --- |
| 1 | 1,649 | 33 types on 8–15 vertices |
| 2 | 925 | 26 types on 8–15 vertices |
| 3 | 437 | 12 types on 8–13 vertices |
| 4 | 446 | Wagner V₈ (47), (9,14) (56), (10,17) (104), (11,20) (8), (11,21) (143), (11,22) (28), (12,25) (60) |
| 5 | 97 | V₈ (26), (9,14) (17), (10,17) (10), (11,22) (44) |
| 6 | 61 | V₈ (46), (9,14) (10), (10,17) (5) |
| 7–11 | 79 | C₅ (10), V₈ (47), (9,14) (19), (10,17) (3) |

V₈ is the Wagner graph (Möbius ladder on 8 vertices), the 8-vertex cubic maximal triangle-free graph.

### 7.2 The C₅ blow-ups are not biplanar (checked, by heredity)

The 10 candidates whose quotient is C₅ (s = 7…11) are G₀ = C₅[a]: cliques of sizes a₁…a₅ around a 5-cycle, consecutive cliques completely joined. For each one, deleting a suitable vertex leaves a 17-vertex C₅ blow-up that the earlier programme certified non-biplanar (CLM-0092, CLM-0105). Biplanarity is hereditary, so G₀ is not biplanar.
- **9 candidates** use S025 certificates. This session checked the following with [tools/c5_replay.py](tools/c5_replay.py); the results in [data/c5_subcertificates.json](data/c5_subcertificates.json) came from its prototype, which made the same checks:
  - the certificate graph was checked isomorphic to G₀ − v;
  - the CNF regenerated by tools/s025_regen_cnf.py has the recorded sha256;
  - drat-trim verified the stored DRAT proof.
  The certificates used are C5[2,2,5,3,5], [3,3,3,3,5], [2,3,4,4,4] (twice), [1,4,4,3,5], [2,5,2,6,2], [1,3,5,2,6], [1,5,3,3,5] and [1,4,4,2,6].
- **C₅[3,4,4,3,4]** (s = 8) uses S027's certificate validation/S027/local/C5-24344 for C5[2,4,3,4,4]. Its graph was checked isomorphic to G₀ − v, and its proof (278 MB) was re-checked here as well (§7.3).

The proofs rest on (X3), K₉ is not biplanar, as do ours.

### 7.3 Containing a certified C₅ obstruction (checked)

The same heredity works without the quotient being C₅. G₀ is excluded as soon as G₀ − v contains, as a spanning (not necessarily induced) subgraph, one of the 21 certified 17-vertex C₅ blow-ups. [tools/c5_contain.py](tools/c5_contain.py) searches exhaustively over the closed-twin classes of G₀ and every dihedral orientation of every target. Each hit is turned into an explicit deleted vertex and five parts, then re-checked edge by edge; the hits are in [data/slack_c5_containment.jsonl.gz](data/slack_c5_containment.jsonl.gz).

Every certified target contains K₈. So the 428 slack candidates with ω(G₀) = 7 could only contain C₅[3,4,3,4,3], one of the two sum-17 classes still UNKNOWN in the repository; Patil states its exclusion (source-stated only).

The scan ran from high slack down, within the session budget:

| s | candidates | scanned | contain a certified C₅ obstruction |
| ---: | ---: | ---: | ---: |
| 1 | 1,649 | 0 | 0 |
| 2 | 925 | 828 | 144 |
| 3 | 437 | 437 | 78 |
| 4 | 446 | 446 | 151 |
| 5 | 97 | 97 | 48 |
| 6 | 61 | 61 | 58 |
| 7 | 24 | 24 | 24 |
| 8 | 18 | 18 | 18 |
| 9 | 15 | 15 | 15 |
| 10 | 19 | 19 | 19 |
| 11 | 3 | 3 | 3 |

Total: **558** slack candidates are excluded this way. This includes the 10 C₅ blow-ups of §7.2, and all 79 candidates with s ≥ 7. The obstructions used, with counts: C5[2,3,4,2,6] (82), C5[2,5,2,6,2] (57), C5[2,4,3,4,4] (50), C5[2,3,4,3,5] (48), C5[2,4,4,2,5] (46), C5[1,3,5,2,6] (39), C5[1,4,4,2,6] (37), C5[1,3,5,1,7] (34), C5[1,2,6,1,7] (33), C5[1,2,6,2,6] (29), C5[1,5,3,2,6] (20), C5[1,4,4,1,7] (16), C5[1,4,4,3,5] (14), C5[1,1,7,1,7] (12), C5[2,3,4,4,4] (10), C5[1,5,3,3,5] (8), C5[3,3,3,3,5] (7), C5[1,3,5,3,5] (6), C5[2,2,5,3,5] (6), C5[1,6,2,2,6] (3), C5[1,4,4,4,4] (1). All 21 certificates were replayed in this session with [tools/replay_c5_certs.py](tools/replay_c5_certs.py), using the earlier programme's generators read-only ([data/s025_c5_replay.json](data/s025_c5_replay.json), [data/s027_c5_replay.json](data/s027_c5_replay.json)):
- **18 S025 certificates (CLM-0092):** tools/s025_regen_cnf.py regenerates each CNF with the recorded sha256, and drat-trim verifies the stored proof.
- **3 S027 certificates (CLM-0105):** each CNF is rebuilt from the recorded lemmas with tools/s027_two_branch.py's encoder, the CNF and proof sha256 match minor.certificate.json, and drat-trim verifies the proof; C5-24344's 278 MB proof took 768 s.

So the exclusions of §7.2–7.3 depend only on (X1), (X3), the soundness of those two encoders (argued in S025/S026; Lemmas B and C are CLM-0090/0091), and DRAT checking.

### 7.4 Direct decision of a few, and the cost of the rest (heuristic estimate)

With (m) and (n), four s = 1 candidates from a random sample were decided directly, all NONBIPLANAR with DRAT VERIFIED ([data/slack_sat_decided.jsonl](data/slack_sat_decided.jsonl)):

| s | verdict | base CNF | cuts | seconds (incl. DRAT) |
| ---: | --- | --- | ---: | ---: |
| 1 | NONBIPLANAR | UNSAT | 0 | 34.52 |
| 1 | NONBIPLANAR | UNSAT | 0 | 144.53 |
| 1 | NONBIPLANAR | SAT | 20 | 491.46 |
| 1 | NONBIPLANAR | SAT | 30 | 787.75 |

These four timings are on a loaded 4-core machine. Without DRAT and without load, earlier single s = 1 runs took 6–56 s. Without (m)/(n), the face decider exceeded 400 s on all four s = 10–11 candidates tried; those are now excluded by §7.3.

**Estimate (heuristic, not launched).** 3,132 candidates remain: by slack, 1,645 / 781 / 359 / 295 / 49 / 3 at s = 1…6; by clique number, 2,707 with ω(G₀) = 8 and 425 with ω(G₀) = 7. At the observed 0.6–13 minutes per candidate with certification, the face decider alone needs roughly **31–684 CPU-hours** (8–171 hours on this container). That is far beyond the 30-minute limit, so nothing was launched.

The cost can be cut before any long run:
1. **Lemma X propagation** ([tools/xprop.py](tools/xprop.py), proved below). Every exclusion at slack ≥ s removes pairs from the possible extra set X of lower-slack candidates. Once all pairs are removed, the instance is the much smaller exact-union problem T₀ ∪ T₁ = G₀. Currently, with only the high-slack exclusions, it removes 0–7 of the 58 pairs per s = 1 candidate (checked on 137 s = 1 candidates, [data/xprop_s1_partial.jsonl.gz](data/xprop_s1_partial.jsonl.gz); no exclusion in this document uses it). It becomes stronger as the run proceeds from high slack down.
2. **Certifying C₅[3,4,3,4,3] and C₅[3,3,3,4,4]**. This would complete the C₅ classification (CLM-0093) and extend §7.3 to the ω = 7 candidates.
3. **Obstruction libraries for the other high-slack quotients**: V₈ and the (9,14), (10,17) and (11,22) quotients of §7.1, certified on 17 vertices the same way.

### 7.5 Lemma X (proved)

Let G₀ be a candidate with covering triangulations T₀, T₁, and let x ∈ E(H₀) be one of the extra pairs, x ∈ (T₀ ∪ T₁) − E(G₀). Then G₀ + x ⊆ T₀ ∪ T₁ is biplanar with α ≤ 2. So for every maximal triangle-free H′ ⊇ H₀ − x, the complement of H′ is a spanning subgraph of G₀ + x, and it is biplanar with α ≤ 2. By Lemma M and §3, H′ is isomorphic to a candidate with a biplanar complement; in particular Δ(H′) ≤ 8 and α(H′) ≤ 8.

Contrapositive: if some such H′ has Δ ≥ 9 or α ≥ 9, or is isomorphic to an excluded candidate, then x is in neither triangulation. Its two edge variables may be fixed to false, which is sound because it holds in every covering pair.

A completion that adds some y ≠ x never contains x: H₀ + y has a triangle, and that triangle uses y. So e(H′) ≥ e(H₀), and the information flows from higher slack to lower slack. No such completion can be an s = 0 candidate.

### 7.6 What remains UNKNOWN

UNKNOWN: whether any of the **3,132** remaining slack candidates ([data/remaining18.g6](data/remaining18.g6)) has a biplanar complement. Exactly these decide the question:
- if all are non-biplanar, every biplanar graph with α ≤ 2 has at most 17 vertices, which is statement (17) of §8;
- a biplanar one would be an 18-vertex biplanar graph with α = 2 and χ = 9, answering Szeider's open case positively, and would be certified with the standard bundle.

## 8. Consequences for Lemmas T3 and T4

Write **(17)** for the statement "every biplanar graph with α ≤ 2 has at most 17 vertices". It is **UNKNOWN**, and it holds if and only if the 3,132 remaining candidates of §7.6 are all non-biplanar (by Lemma M, §6 and §7). The consequences below are **proved conditionally on (17)**. None of them is claimed unconditionally.

*Lemma T4 (weights {1, 2}, capacity 4).*
- (c′) For heavy x, G[N̄(x)] = K_c ∨ G[U_x] with c = |C_x| and u = |U_x| has α ≤ 2, so (17) gives c + u ≤ 17. With Szeider's bound 2c + u ≤ 18:
  - if c = 0, then w(N̄(x)) = u ≤ 17, so **w(N(x)) ≥ 17** (was 16);
  - if c ≥ 1, the constraint c + u ≤ 17 already follows from 2c + u ≤ 18, so nothing changes.
- (c″) α(G[H]) ≤ 2 gives |H| ≤ 17. Since 2|H| + |L| = 36, this forces **L ≠ ∅ and |L| ≥ 2**, so **the pure-heavy template (|H| = 18, L = ∅) is closed**.

*Lemma T3 (weights {1, 2}, capacity 3).*
- (c′) For light z with no heavy vertex in N̄(z), G[N̄(z)] has α ≤ 2 and at most 17 vertices, so **w(N(z)) ≥ 9** (was 8).
- If N̄(z) contains h′ ≥ 1 heavy vertices, then G[N̄(z)] = K_{h′} ∨ G[L′] and 2h′ + |L′| ≤ 18 already implies h′ + |L′| ≤ 17, so again nothing changes.

*What survives even under (17).* For heavy x with C_x ≠ ∅ (T4), and for light z with a heavy vertex in N̄(z) (T3), (17) adds nothing. Templates with L ≠ ∅ are not excluded by the degree gains above: these are one-unit improvements of necessary conditions, and no argument here turns them into a contradiction. The C₅-parity branch of T3(e) is unchanged (n ≥ 21). So (17), if proved, closes exactly the pure-heavy capacity-4 template and sharpens two degree filters by one unit. It does not close either template.

## Replay

Requirements: python3 with networkx, python-sat and pynauty; a C compiler; nauty 2.8.8 (geng, labelg); the pinned CaDiCaL and drat-trim built by [scripts/cloud_setup.sh](../../../scripts/cloud_setup.sh) into artifacts/tmp/native/bin (or set EM_NATIVE).

```bash
tools/gen18.sh NAUTY_DIR /tmp/c18.g6
```
This regenerates the candidate list: 7,755 lines, sha256 f276501c…f430, identical to data/candidates18.g6.

```bash
tools/validate_gen.sh NAUTY_DIR 14 6 6 30 42
```
This is one of the generator-validation runs of §3; it prints diff=0.

```bash
python3 tools/replay18.py data/candidates18.g6 data/results_s0.jsonl.gz --slack 0
```
This checks that every s = 0 candidate has a NONBIPLANAR line, rebuilds each CNF (base + recorded cuts), re-solves it with CaDiCaL writing DRAT, and checks the proof with drat-trim. `--every 50` replays a sample. A tampering test is built in: dropping the recorded cuts makes such an instance SAT.

```bash
python3 tools/c5_replay.py data/candidates18.g6 /tmp/c5.json
```
This re-checks the C₅ blow-ups (§7.2): isomorphism to G₀ − v and the S025 sub-certificates.

```bash
python3 tools/replay_c5_certs.py /tmp/s025.json /tmp/s027.json
```
This replays all 21 C₅ certificates used in §7.2–7.3, taking about 15 minutes on 4 cores.

```bash
python3 tools/c5_contain.py data/candidates18.g6 /tmp/contain.jsonl --targets ALL
```
This recomputes the C₅-containment hits (§7.3); each hit is verified edge by edge.

```bash
python3 tools/soundness_test.py 1 25
```
```bash
python3 tools/soundness_lc.py 1 30
```
These are the randomised soundness tests of §5.
