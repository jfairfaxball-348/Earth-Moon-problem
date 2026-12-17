# Route F, first test: what topology can certify on the repository's graphs

[Route F](../../../lower-bound/PROOF_MAP.md#route-f-the-topological-bound) asks for a biplanar graph whose chromatic number is certified by a Borsuk–Ulam argument. Sulanke's K₆ ∨ C₅ is certified that way: topology gives it exactly 9. The proof map's first step was to test the repository's 9-chromatic biplanar graphs with χ_f ≤ 8, to see whether their gap above the fractional bound is topological.

**Result (17 Dec 2026).**
- **The 61 seeds:** for all 61, every topological bound of the kind computed here stops at 8 or below. They are biplanar and need nine colours, so their ninth colour is neither fractional nor topological.
- **Route H:** the eight candidates, each proven to need ten colours, are capped at 7 or 8.
- **Hajós and Mycielski:** the Hajós construction loses a colour in classical examples, and the repository's gadgets are built that way. Mycielski-type lifts, which keep the topology, can never be biplanar over a 9-chromatic graph.
- **The other 660 seeds:** none is capped above 9. Topology reaches exactly 9 only through joins of K₄, K₅ or K₆ with a small graph. This is Sulanke's mechanism, and CLM-0139 rules it out for a ten-colour witness.

A topological proof of χ₂ ≥ 10 therefore needs a construction of a kind the repository has never built.

## The bound

For a graph G, Hom(K₂, G) is a free ℤ₂-complex X, and

  χ(G) ≥ h(X) + 2,

where h(X) is the Stiefel–Whitney height, the largest k with w₁ᵏ ≠ 0 in H*(X/ℤ₂; ℤ₂).
- **It is valid.** χ(G) ≥ ind(X) + 2 (Lovász; Babson–Kozlov). An equivariant map X → Sⁿ pulls w₁ back from ℝPⁿ, where w₁ⁿ⁺¹ = 0, so ind(X) ≥ h(X).
- **It covers the usual bounds.** It is at least Lovász's connectivity bound conn N(G) + 3 and both coindex bounds of the Matoušek–Ziegler hierarchy. The B₀ bound needs Csorba's B₀(G) ≃ susp B(G).
- **Its limit.** Only the ℤ₂-index ind(X) itself can be larger. It is not computed here.

Two facts pin h between the dimensions where the reduced ℤ₂-homology of X is nonzero. Both come from the transfer sequence of the double cover π: X → Y = X/ℤ₂:

  0 → C(Y) → C(X) → C(Y) → 0, with τ(σ̄) = σ + Tσ,

whose connecting map is cap (in cohomology, cup) with w₁.

**(a) If H̃ᵢ(X; ℤ₂) = 0 for all i < k, then h(X) ≥ k.**

*Proof.*
- Let c₀ be a vertex. While i − 1 < k, choose cᵢ with ∂cᵢ = (1 + T)cᵢ₋₁. The right-hand side is a reduced cycle, because (1 + T)² = 0 mod 2, so it is a boundary.
- Then π(c_k) is a cycle in Y, and k connecting maps send its class to the point class [π(c₀)].
- So ⟨w₁ᵏ, [π(c_k)]⟩ = 1. ∎

**(b) If h(X) = k ≥ 1, then Hᵏ(X; ℤ₂) ≠ 0.**

*Proof.* In the cohomology sequence … → Hᵏ(X) → Hᵏ(Y) → Hᵏ⁺¹(Y) → …, the second map is cup with w₁. Since w₁ᵏ⁺¹ = 0, the class w₁ᵏ is in its kernel. So w₁ᵏ is the image of a nonzero class in Hᵏ(X). ∎

So if d_lo and d_hi are the least and greatest dimensions with nonzero reduced homology,

  d_lo + 2 ≤ h(X) + 2 ≤ d_hi + 2.

**No bound of this kind can certify more than d_hi + 2 colours.** The scripts print both ends as `bound_low` and `bound_high`.

**The model.** The homology is computed exactly on Lovász's lattice of closed sets, the nonempty intersections of vertex neighbourhoods.
- S ↦ CN(CN(S)) is a closure operator on the face poset of the neighbourhood complex N(G). By Quillen's fibre lemma, the order complex of the closed sets is homotopy equivalent to N(G), and N(G) ≃ Hom(K₂, G).
- The GF(2) column reduction is in [lattice_betti.cpp](lattice_betti.cpp), with clearing.
- As a cross-check, the neighbourhood complex itself was computed directly in dimensions 0–7 for 14 of the seeds. All 14 agree.

**Controls** ([controls.jsonl](controls.jsonl)): both ends meet at the true value for C₅ (3), C₇ (3), K₄ (4), K₆ (6), K₈ (8), the Grötzsch graph (4) and K₆ ∨ C₅ (9).

## Results

### The 61 nine-chromatic biplanar seeds with χ_f ≤ 8

The seeds are the harvested graphs in [seed-fractional.json](../discovery/2026-12-16-hard-control-and-pause/seed-fractional.json) with χ_f ∈ {8, 47/6, 31/4, 159/20}. Each has two planar layers and is not 8-colourable. They have 20–36 vertices, and all are agent B's. The graphs are in [seeds-low-fractional.jsonl](seeds-low-fractional.jsonl) and the results in [low-fractional.jsonl](low-fractional.jsonl).

| Highest nonzero dimension | Cap on the bound | Seeds |
| --- | ---: | ---: |
| 6 | 8 | 54 |
| 5 | 7 | 7 |

- **No seed has homology above dimension 6**, so none is certified beyond 8 colours.
- The lowest nonzero dimension is 1, 2 or 3, so the lower end is only 3–5.
- 46 of the 54 seeds capped at 8 have no K₈, so where topology reaches 8 it sometimes goes one past the clique number, as K₆ ∨ C₅ does.

### The route H candidates

[route-h.jsonl](route-h.jsonl):

| Graph | Reduced Betti numbers | Cap |
| --- | --- | ---: |
| 0665-47-268 | 0 0 38 9 0 6 0 0 | 7 |
| 0890-91-522 | 0 0 22 9 0 4 6 0 0 | 8 |
| 0901-94-545 | 0 0 14 22 20 20 1 0 0 | 8 |
| 1455-55-305 | 0 3 13 36 0 7 0 0 | 7 |
| 1456-52-299 | 0 0 0 60 0 7 0 0 | 7 |
| 1457-55-312 | 0 0 72 0 0 7 0 0 | 7 |
| 1458-95-538 | 0 1 90 2 0 12 0 0 | 7 |
| 1459-103-591 | 0 6 72 0 0 13 0 0 | 7 |
| 1412-82-441 (not biplanar) | 0 12 16 1 0 0 8 0 | 8 |

All eight need ten colours, with verified proofs. Topology certifies at most 8 for any of them. If one of them splits, its tenth colour will still have no topological explanation.

### Classical controls: Hajós loses a colour, Mycielski keeps it

| Graph | χ | Reduced Betti numbers | Cap |
| --- | ---: | --- | ---: |
| Moser spindle = Hajós(K₄, K₄) | 4 | 0 5 0 | 3 |
| Hajós(K₅, K₅) | 5 | 0 3 2 0 | 4 |
| Hajós(K₈, K₈) | 8 | 0 3 0 0 0 2 0 | 7 |
| Grötzsch = Mycielski(C₅) | 4 | 0 0 1 | 4 |
| K₆ ∨ C₅ | 9 | 0 0 0 0 0 0 0 1 | 9 |

The forcing gadgets that recur in the corpus are built by Hajós and Ore gluing ([proof map §3.2](../../../lower-bound/PROOF_MAP.md#32-the-recurring-cores-are-forcing-gadgets-one-level-too-high)). This is the mechanism the controls show losing a colour. The data above fit that pattern.

### The rest of the harvested seeds

The same test was run on the other 660 harvested seeds with n ≤ 37, which have 11–37 vertices, in batches capped at 25 minutes. Every seed finished except S513, for which lattice_betti ran out of memory. Its lattice of closed sets is only 8 sets tall, so its homology vanishes from dimension 8 and it is capped at 9 anyway. The graphs are in [seeds-survey.jsonl](seeds-survey.jsonl) and the results in [survey.jsonl](survey.jsonl).

- **No seed is capped above 9.** So no harvested seed is certified beyond 9 colours.
- **106 are certified at exactly 9**, with both ends equal to 9. Their χ_f is 17/2 for 101 of them, and 25/3, 26/3 or 33/4 for the other five; none has χ_f ≤ 8.
  - **103 of the 106 contain K₆ ∨ C₅ as a subgraph** ([sulanke_check.py](sulanke_check.py)).
  - **The other three are also joins:** S314 and S315 are K₄ ∨ H, with H on 9 vertices and topologically 5-chromatic, and S381 is K₅ ∨ H, with H on 7 vertices and topologically 4-chromatic. All three are agent B's.
- **The other 554:** 82 are capped at 7 and 205 at 8. The remaining 267 are capped at 9 but have a lower end below 9, so for them it is undecided.

In the corpus, then, topology reaches nine colours only through a join of a clique of four or more vertices with a small topologically chromatic graph, Sulanke's mechanism. A ten-colour witness cannot work that way.
- By CLM-0139, which is conditional on Kostochka–Yancey, a 10-critical biplanar join has a clique of at most three.
- That covers every 10-chromatic biplanar K_a ∨ H. It contains K_a ∨ H′ for a (10 − a)-critical subgraph H′ of H, and a join of critical graphs is critical.

## What this means for route F

Topological lower bounds add under joins and rise by one under generalized Mycielski lifts (Stiebitz). Neither helps here.

**Lemma.** If χ(H) ≥ 9, then no generalized Mycielskian M_r(H), r ≥ 1, is biplanar.

*Proof.*
- H contains a 9-critical subgraph H′, with n ≥ 9 vertices and m ≥ (70n − 54)/16 edges by Kostochka–Yancey. M_r(H′) is a subgraph of M_r(H).
- M_r(H′) has n(r + 1) + 1 vertices and m(2r + 1) + n edges.
- Its excess over the Euler budget is m(2r + 1) + n − 6(n(r + 1) + 1) + 12 ≥ n(2.75r − 0.625) − 6.75r + 2.625 ≥ 18r − 3 > 0. ∎

**Joins.** These are limited to K_a ∨ H with a ≤ 3 and the apex budgets of CLM-0139. H would then have to be topologically (10 − a)-chromatic inside those budgets, and that is open.

**The families where topology is strong are far too dense.** Kneser, Schrijver and Borsuk graphs are examples: the Schrijver graph SG(12, 2) already has degree 37.

**A necessary screen for any future candidate.** If topology certifies χ ≥ 10, then by (b) N(G) has nonzero ℤ₂-homology in some dimension ≥ 8.
- So the lattice of closed sets needs a chain of nine sets.
- In particular, G contains complete bipartite subgraphs K_{i, 10−i} for every i = 1, …, 9, nested inside one another. A chain X₁ ⊂ … ⊂ X₉ of closed sets gives the pairs (X_i, CN(X_i)).
- [topo_bound.py](topo_bound.py) checks this in seconds, or about 30 seconds for the densest small graphs, at up to about 100 vertices.

This does not close route F, for two reasons. The ℤ₂-index can exceed the height h, and a sparse topologically 10-chromatic biplanar graph could come from a construction not considered here. It does show that none of the 730 graphs tested here, and no Mycielski lift of a 9-chromatic graph, is on that route.

## Replay

```
validation/lower-bound/route-f/build.bat
python validation/lower-bound/route-f/topo_bound.py controls
python validation/lower-bound/route-f/topo_bound.py bundle validation/lower-bound/route-f/seeds-low-fractional.jsonl
python validation/lower-bound/route-f/topo_bound.py graph validation/lower-bound/route-h/graphs/*.json
python validation/lower-bound/route-f/neighbourhood_check.py 7 validation/lower-bound/route-f/seeds-low-fractional.jsonl S354 S058
```

Each graph takes seconds, except the densest small ones, which take about 30 seconds. `build.bat` needs the Visual Studio 2022 Build Tools.
