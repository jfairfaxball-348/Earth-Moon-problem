# The nine-colour boundary question

**Question.** Is there a biplanar graph with χ_f ≥ 9 whose fractional bound needs independent sets of size at least 3? Equivalently, is there one with a dual weighting (w, A) such that w(V) = 9A and the weighting is not, in effect, an α ≤ 2 weighting?

**Why it gates the ten-colour route.**
- Assuming F9 (χ_f ≤ 9 for every biplanar graph), a ten-chromatic biplanar graph either sits at a χ_f = 9 boundary with a hidden parity defect, or carries an obstruction strictly inside the fractional bound ([Theorem N](THEOREMS.md#theorem-n--what-a-ten-colour-witness-must-look-like-proved-given-the-cited-facts), [README §6](README.md#6-a-constructive-amplification-principle-and-why-ten-is-hard)).
- The only known χ_f = 9 biplanar graph, K5 ∨ C8(2,3), has α = 2, and α ≤ 2 graphs are 9-colourable (Szeider). So it cannot carry the defect.
- The earlier ten-colour pilots never produced a valid boundary weighting, even before parity mattered.

## Theory (proved; [THEOREMS.md](THEOREMS.md))

- **Theorem D (descent).** At a boundary w(V) = 9A, the non-neighbourhood of every vertex v is itself a dual-weighting instance with capacity A − w(v). Consequences:
  - Either every vertex lies in a tight set, or χ_f > 9.
  - Under F9, every vertex has w(N(v)) ≥ 8·w(v).
- **Lemma T4: weights {1, 2}, capacity 4.**
  - The heavy vertices span a graph with α ≤ 2.
  - Each heavy x has non-neighbourhood K_c ∨ G[U_x] with α ≤ 2. So by Szeider its weight is at most 18, and **w(N(x)) ≥ 16** unconditionally.
  - Independent heavy pairs dominate the graph.
  - There is a page bound on c and |U_x|, and a parity filter.
- **Lemma T3: weights {1, 2}, capacity 3.**
  - The heavy vertices form a clique, and each heavy vertex misses only a clique of lights.
  - Light vertices have w(N(z)) ≥ 8 (Szeider).
  - **Parity filter:** a pentagon parity set must be complete to every heavy vertex, which forces at most 6 heavy vertices, hence n ≥ 21.

These are filters. They do not exclude either template; the edge counts they give are satisfiable.

## Search with the parity term switched off

Tool: [tools/parity_anneal.py](tools/parity_anneal.py) with `--S 0`, and `--spec` for general weight classes. Energy is the number of minimal independent sets above capacity. Energy 0 means the template weighting is a valid dual with W = 9A, hence χ_f ≥ 9. Every line below is a bounded pilot: one seed of 180 s unless stated, on a 4-core container. All summaries are in [data/boundary_runs.json](data/boundary_runs.json).

**Positive control.** Template weights {2 × 5, 1 × 8}, capacity 2. In 40 s, one of three seeds found a graph isomorphic to **K5 ∨ C8(2,3)**: 13 vertices, 66 edges (Euler-tight), χ_f = 9, with an exact edge-disjoint page split. So the search does find boundary graphs of this size when they exist.

| Template | Capacity | n | Best energy |
| --- | ---: | ---: | ---: |
| 18 heavy (pure α ≤ 2) | 4 | 18 | 2 (6 seeds) |
| 17 heavy + 2 light | 4 | 19 | 3 |
| 16 + 4 | 4 | 20 | 4 |
| 15 + 6 | 4 | 21 | 6 |
| 14 + 8 | 4 | 22 | 6 |
| 13 + 10 | 4 | 23 | 12 |
| 12 + 12 | 4 | 24 | 12 |
| 8 heavy + 11 light | 3 | 19 | 2 (3 seeds: 2, 2, 2) |
| 7 + 13 | 3 | 20 | 2 |
| 6 + 15 (the only parity-admissible size) | 3 | 21 | 2 (3 seeds: 2, 2, 3) |
| 5 + 17 | 3 | 22 | 3 |

What the stalled states look like ([data/boundary_stalled_states.json](data/boundary_stalled_states.json), all 20 best states):
- Every one is 9-colourable, with χ_f = 8 (16 states) or 17/2 (4 states).
- **Every residual violation contains a heavy vertex; none is all-light.**
  - At capacity 4 the types are heavy triples, heavy pair + light, and once heavy + three lights.
  - At capacity 3 they are heavy pairs and heavy + two lights.
- Every state has 1–8 spare edges below Euler, because the pages share edges. Edge count is not the binding constraint; structure is.

**No α ≥ 3 boundary graph was found. This is not an exclusion.**

## By-product 1: Theorem B is sharp in every case

Theorem B says every α ≤ 2 nine-critical biplanar graph is K_s ∨ F̄, with F connected, triangle-free and factor-critical on 17 − 2s vertices, 0 ≤ s ≤ 6. The controls realised s = 6, 5, 4, 3, 1; s = 2 and s = 0 were UNKNOWN. Both are now certified (DRAT non-8, 9-colouring, 8-colourings of every G − v, rational χ_f = 17/2, independent replay):

| Certificate | n/m | s | F (complement piece) | ω | Critical edges | Euler slack |
| --- | --- | ---: | --- | ---: | --- | ---: |
| [alpha2-s2-15-75](certificates/alpha2-s2-15-75) | 15/75 | 2 | 13 vertices, 30 edges | 8 | 69/75 | 3 |
| [alpha2-s0-17-88](certificates/alpha2-s0-17-88) | 17/88 | 0 | 17 vertices, 48 edges | 7 | 81/88 | 2 |

The s = 0 graph has **no universal vertex and is K8-free**. Its ninth colour comes entirely from a single 17-vertex odd anti-component; it is the "most spread-out" Sulanke-type obstruction possible. The s = 2 graph was found by forcing two vertices to be universal (weight 4 at capacity 4).

## By-product 2: the order of α ≤ 2 biplanar graphs

By Szeider's theorem an α ≤ 2 biplanar graph has at most 18 vertices: it is 9-colourable with classes of size ≤ 2. An 18-vertex one would itself be a χ_f = 9 boundary graph (with α = 2, so useless for parity).

Search results, with energy equal to the number of independent triples:

| Order | Result |
| --- | --- |
| 15, 16 | found at once |
| 17 | found by 1 of 4 seeds (the s = 0 graph above) |
| 18 | **never**: all six seeds stall at exactly 2 independent triples |

*Conjecture (heuristic evidence only):* every α ≤ 2 biplanar graph has at most 17 vertices. If true, this would sharpen Lemma T4(b) and Lemma T3(c), since each such non-neighbourhood would have at most 17 vertices, and it would close the pure-heavy template. An exact proof or refutation needs either an argument about triangle-free graphs on 18 vertices (complement F with ≥ 57 edges, α(F) ≤ 8, Δ(F) ≤ 8, F non-bipartite) or an exhaustive search; neither was attempted.

## What this means for ten

- The boundary searches stall at the same kind of residue as the α ≤ 2 search at 18 vertices: a handful of violations, all through heavy vertices, that no flip removes.
- Theorem D explains why the two problems are linked. At a capacity-4 boundary, every heavy vertex's non-neighbourhood is an α ≤ 2 biplanar graph of near-maximal weight. So the heavy part of any α ≥ 3 boundary is built from near-extremal α ≤ 2 pieces.
- If α ≤ 2 biplanar graphs really stop at 17 vertices, these pieces are tightly constrained, and the χ_f = 9 boundary with α ≥ 3 may not exist at all. That would close the LP-boundary route to ten (under F9), leaving only obstructions strictly inside the boundary.

**Status: UNKNOWN.** The single most useful next step is an exact decision of the 18-vertex α ≤ 2 question.

*Update (Operation Sulanke III, [order18/ORDER18.md](order18/ORDER18.md)):* the 18-vertex α ≤ 2 question is now equivalent to the biplanarity of 3,132 explicit graphs. The tight case, edge-minimal subgraphs with 96 edges, is excluded (checked, DRAT). The consequences of a full exclusion for Lemmas T3 and T4 are worked out there, conditionally. A full exclusion would close the pure-heavy capacity-4 template and sharpen two degree filters by one unit; it would not close either template.
