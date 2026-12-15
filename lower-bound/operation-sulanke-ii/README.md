# Operation Sulanke II — anatomy of the ninth colour

Lower-bound workstream ([AGENTS.md](../../AGENTS.md), [lower-bound/README.md](../README.md)). Self-contained workspace; no solver, workflow or shared infrastructure was modified, started or used. Everything here was run on the session container in bounded jobs of at most a few minutes.

**Headline: no ten-chromatic biplanar graph was found; the interval 9 ≤ χ₂ ≤ 12 is unchanged.** Partial outcomes, each labelled per the evidence standard:

| # | Result | Status | Where |
| --- | --- | --- | --- |
| 1 | All 16 certified nine-chromatic controls (Sulanke + 15) have χ_f > 8, so their ninth colour is fractional. Two mechanisms, and only two, occur: odd anti-component (17/2) and weighted capacity-3 boundary (25/3). The cores form 14 isomorphism classes. | checked, replayed | [AUTOPSY.md](AUTOPSY.md) |
| 2 | Every α ≤ 2 nine-critical biplanar graph is K_s ∨ F̄ with one factor-critical triangle-free F, hence χ_f = 17/2 exactly. | proved | [THEOREMS.md](THEOREMS.md) (Theorems A, B) |
| 3 | LP-boundary lattice certificates (Theorem P). Every known χ = 9, χ_f = 8 obstruction is a **pentagon parity**: an induced C5 that every tight independent set meets in 0 or 2 vertices. | proved + checked | Theorem P, [AUTOPSY.md](AUTOPSY.md#comparison-with-the-χ_f--8-obstructions) |
| 4 | **Two new non-isomorphic biplanar graphs on 21 vertices and 107 edges with χ = 9 and χ_f = 8**. Both are vertex-critical and K8-free, with connectivity 7 and 5 (so not Hajós joins). They were designed by a parity-boundary annealer and certified without SAT (Theorem P), then again by DRAT. | checked, replayed | [certificates/parity-21-107-a](certificates/parity-21-107-a), [-b](certificates/parity-21-107-b) |
| 5 | Exact fractional chromatic number of a Hajós join (Theorem H), with biplanarity. Sulanke stars and trees give χ_f → 15/2 at χ = 9. Hajós composition is an integer *preserver* and the strongest known gap-widener, not an amplifier. | proved + checked | Theorem H, [data/hajos.json](data/hajos.json) |
| 6 | No nine-colour rigidity. In every certified core and in the new graphs, every non-adjacent pair {u, v} is coloured equal by some 9-colouring and distinct by another (explicit colourings of G + uv and G / uv). So no one-edge completion or identification of any of them reaches ten. | checked | [data/rigidity.json](data/rigidity.json) |
| 7 | Ten-colour parity pilots (W = 9A, pentagon parity) on 22–27 vertices. Best energies were 16–250 in bounded runs, and the best states were 9-colourable. | heuristic, bounded; **not** an exclusion | [data/k9_pilots.json](data/k9_pilots.json) |
| 8 | **Order 18 at α ≤ 2 (Operation Sulanke III).** Every candidate reduces to one of 7,755 maximal-triangle-free complements. All 4,061 tight ones (96 edges) are non-biplanar by DRAT-checked refutations; 558 slack ones contain certified C₅ obstructions, and 4 more were refuted directly. **3,132 explicit graphs remain, and the question is still open.** This session used existing tools read-only (tools/s025_regen_cnf.py, the pinned CaDiCaL and drat-trim). | checked; remainder UNKNOWN | [order18/ORDER18.md](order18/ORDER18.md) |

## 1. Sulanke's graph and its successors

*Documented.*
- The repository's reference copy of Sulanke's graph ([validation/sulanke.json](../../validation/sulanke.json)) is taken from SRC-0002 (author preprint, Figure 3). It is K6 ∨ C5 on 11 vertices and 50 edges, with χ = 9.
- Boutin, Gethner and Sulanke (2008) and Gethner and Sulanke (2009) give further nine-critical thickness-two families; see [shared/LITERATURE.md](../../shared/LITERATURE.md).
- Szeider (2026) proves that biplanar graphs with α ≤ 2 are 9-colourable. This is source-stated and was not replayed here.

*Reconstruction (ours, proved here).* Why does K6 ∨ C5 need nine colours?
- A colour class has at most α = 2 vertices, and a 2-class is an edge of the complement, which is C5. So χ = 11 − ν(C5) = 11 − 2 = 9, while χ_f = 11 − ν_f(C5) = 11 − 5/2 = 17/2.
- The ninth colour is the **parity of the pentagon**: five vertices cannot be paired. The LP charges exactly half a colour for that.

Which properties are essential?
- By Theorem A, a vertex-critical α ≤ 2 graph is a join of K_s with complements of factor-critical triangle-free graphs, and χ − χ_f equals half the number of such pieces.
- By Theorem B, biplanarity permits only **one** piece. Two pieces would be completely joined, and each page restricted to that K_{a,b} is planar bipartite, which gives (a−4)(b−4) ≤ 8. Euler and Mantel kill the remaining cases.

How do the layers cooperate? Every page carries a share of the complete join between K_s and F̄. The second page is precisely what caps the defect at one half.

Why does amplification to ten fail inside this family?
- Ten colours at α ≤ 2 would need either χ_f = 19/2 with one piece, or two pieces. The first is above the conjectured F9 bound; the second is excluded by Theorem B's page argument.
- Szeider's theorem closes this family entirely.
- Outside it, the ninth colour must be produced differently, and finding out how was the purpose of the autopsy.

## 2. Autopsy of the fifteen certified graphs

Full table and method: [AUTOPSY.md](AUTOPSY.md). In short:
- Every greedy core is vertex-critical; this is proved by explicit 8-colourings of every G − v, a DRAT-verified non-8 proof and a 9-colouring.
- Eleven graphs are α = 2 joins K_s ∨ F̄ with χ_f = 17/2. They realise s = 6, 5, 4, 3, 1. s = 2 and s = 0 were later constructed and certified ([BOUNDARY.md](BOUNDARY.md)), so Theorem B is sharp in every case.
- Five are α = 3 bodies with χ_f = 25/3. The dual has weights {1,2,3}, capacity 3 and W = 25 = 8A + 1.
- Euler slack is 1–4. ω = 8 except for one class.

**Not one control is an integer-only obstruction.** The 8-colourable comparison is built into criticality, since every G − v and every critical G − e is explicitly 8-coloured.

## 3. Escaping fractional limits: the pentagon parity mechanism

**Theorem P** ([THEOREMS.md](THEOREMS.md)). Let (w, A) be a dual weighting with w(V) = kA, and let g ∈ GF(p)^V vanish on every tight independent set while g(V) ≠ 0. Then χ ≥ k+1. At the LP boundary, real-linear certificates cannot exist; only modular ones separate χ from χ_f.

All χ_f = 8 nine-chromatic biplanar graphs known to us use the same certificate, g = 1_S with S an induced pentagon ([data/pentagon_parity.json](data/pentagon_parity.json)):
- the two new 21/107 graphs;
- Agent B's 20/98 K8-free donor and 29/134 donor;
- the B lineage up to 45/204.

In each of them, every tight set meets S in exactly 0 or 2 vertices. In an 8-colouring every class is tight, because W = 8A. So the classes would pair off the five pentagon vertices, which is impossible. Fractionally, the pentagon is covered by its five non-edges with mass 1/2 each, so the LP sees nothing. **This is the same pentagon as in Sulanke's graph, with its waste hidden from the LP**: every class that could carry a lone pentagon vertex has been forced below capacity.

No GF(3), GF(5) or GF(7) certificate occurs in any of them. All observed integer obstructions at χ_f = 8 are 2-adic, and specifically pentagonal.

### The parity-boundary annealer ([tools/parity_anneal.py](tools/parity_anneal.py))

This turns Theorem P into a local objective that is cheap to evaluate.
- **Search space.** Two labelled sphere triangulations on a fixed vertex set (pages), changed by edge flips.
- **Weights.** Prescribed: heavy vertices 2, light vertices 1, capacity A, and an odd set S.
- **Energy** = (number of minimal independent sets of weight > A) + (number of tight independent sets meeting S oddly) + λ·(protected pairs that are edges).

Energy 0 is a complete proof that χ ≥ W/A + 1, with no SAT call.

*Protected skeleton.* Unprotected at k = 8, the annealer "cheats". Its first zero-energy state had core K6 ∨ C5 (χ_f = 17/2), so the parity certificate was valid but the obstruction was fractional. The fix is to protect, as non-edges, the support of a fractional 8-colouring: a half-integral one taken from the Hajós join S Δ S, relabelled ([tools/skeleton.py](tools/skeleton.py), [data/skeleton-21.json](data/skeleton-21.json)). This forces χ_f ≤ 8 for any state that respects it.

*Result at k = 8.* With n = 21 (11 heavy, 10 light), A = 4, W = 32 and 3 seeds × 180 s, two seeds reached energy 0. Both graphs were then verified independently ([tools/verify_hit.py](tools/verify_hit.py), [tools/replay.py](tools/replay.py)):

| | parity-21-107-a | parity-21-107-b |
| --- | --- | --- |
| pages | 57 + 50 | 57 + 50 |
| χ | 9: Theorem P (82 tight sets, all even on S), DRAT, 9-colouring | 9: Theorem P (89 tight sets), DRAT, 9-colouring |
| χ_f | 8 (dual {2¹¹,1¹⁰}/4; half-integral primal) | 8 |
| criticality | vertex-critical; 99 of 107 edges critical | vertex-critical; 99 of 107 edges critical |
| α, ω | 4, 7 (K8-free) | 4, 7 |
| connectivity | 7 | 5 |
| G[S] | induced C5 | induced C5 |

These are certified integer obstructions with χ_f = 8 (a §8 partial outcome). They are not Hajós joins (connectivity ≥ 5) and are not isomorphic to each other (VF2). No tracked two-layer record in the scan below is isomorphic to either: the scan contains no non-8-colourable 21/107 record, and WL hashes differ. The method differs from the existing pipelines: it designs the LP boundary and the modular certificate together, instead of seeking χ_f > k.

### Bounded scan of tracked records

[tools/scan_donors.py](tools/scan_donors.py) is our own harvest of every tracked JSON record with two layers. It found 554 distinct records (WL hash, used only for deduplication) and 329 SAT candidates for non-8-colourability. Exact χ_f was computed in order of n up to n = 91; larger records were not reached in the time box.

| χ_f | Records (exact / lower bound only) |
| --- | --- |
| 17/2 | 183 / 47 |
| 25/3 | 6 |
| 33/4 | 10 / 5 |
| 49/6 | 2 / 5 |
| 65/8 | 2 |
| 57/7, 113/14 | lower bounds only |
| 8 | 9 / 6 |

All χ_f = 8 records are Agent B's (see the table in [AUTOPSY.md](AUTOPSY.md)). The rechecked certificates are in [data/donor_recheck.json](data/donor_recheck.json).

## 4. Hajós joins: exact fractional behaviour

**Theorem H.** χ_f(G₁ Δ G₂) = min{t : τ_t(G₁, e₁) + τ_t(G₂, e₂) ≤ 1}, where τ_t is the least "togetherness" mass of the deleted edge's ends over fractional t-colourings. The join is biplanar when both deleted edges lie on a common page. Checked consequences, all certified:
- **Sulanke.** τ_t = 8.5 − t on K6 edges and 2(8.5 − t) on the others.
- **S Δ S.** All 24 labelled joins agree with the formula, giving χ_f ∈ {8, 49/6, 33/4}.
- **Stars.** χ_f = (8.5 + 7.5r)/(1 + r), certified at r = 1, 2, 3 (21/99, 31/148, 41/197; DRAT and 9-colourings).
- **Ternary trees.** χ_f → 15/2.

Hajós composition *widens* the gap χ − χ_f towards 3/2 without ever raising χ. Its fractional non-amplification is Agent C's ([Critical Bridge](../../research/ai-agent-c/2026-12-08-operation-critical-bridge/README.md)); Theorem H gives the exact value.

## 5. Exact chromatic surgery: what the boundary states say

For a boundary B and a piece P, let St_k(P, B) be the set of partitions of B induced by proper k-colourings of P. Gluing pieces along B is k-colourable if and only if their state sets intersect. That is exact and trivial. The useful observations are about what it forbids:

- **Two terminals.** For |B| = 2 there are only two states, "=" and "≠".
  - A piece forbids "≠" exactly when P + xy is not k-colourable.
  - A piece forbids "=" exactly when P / xy (the identification of x and y) is not k-colourable.
  - Let G be glued from k-colourable pieces at a non-adjacent pair {x, y}. Then G is not k-colourable only if one piece becomes non-k-colourable after adding xy and the other after identifying x and y. If xy is an edge, a 2-sum is never worse than its worst piece.
  - Hajós is the case k = 8 (G − e forces "=").
  - At k = 9 every certified piece passes both tests for every non-adjacent pair (finding 6: explicit 9-colourings of P + xy and of P / xy). **Gluing the known nine-chromatic graphs, or any subgraphs of them, at two terminals cannot reach ten.** Both tests are monotone under taking subgraphs that contain x and y.
  - In addition, biplanarity of P + xy or P / xy needs x and y to be cofacial in a page. A 2-cut of G does not guarantee this, which is why a smallest-counterexample reduction fails here.
- **Larger boundaries.** These need pieces whose state sets miss some partition of B. The new parity graphs have no separator smaller than 5 (respectively 7), so any surgery on them works on boundaries at least that large. There is a sufficient condition for a replacement P → P' to keep a Theorem P certificate valid: P' keeps every independent set within capacity and every tight set even on S, given the weights and the trace of each crossing set on B. That is a finite GF(2) check on the piece and its boundary profile.

This part is only lightly developed: the framework, the two-terminal impossibility for the known pieces, and the parity invariant. No surgery produced a new graph.

## 6. A constructive amplification principle, and why ten is hard

*Principle (parity-boundary design).* Fix a weight template with W = kA and an odd set S. Search directly for biplanar pages in which:
- (i) no independent set exceeds A, and
- (ii) every tight set meets S evenly.

This avoids clique blow-ups (no clique is inflated; the weights are 1 and 2), Hajós joins (the hits are highly connected) and universal apices (the α ≤ 2 world is closed by Theorem B and Szeider). At k = 8 the principle produces new obstructions within minutes.

*At k = 9.*
- **No skeleton is needed.** A zero-energy state proves χ ≥ 10 outright. Conjecturally (F9), every biplanar graph has χ_f ≤ 9. Then any ten-chromatic biplanar graph either sits at a χ_f = 9 boundary whose tight sets have no exact cover, with modular certificates as one sufficient form, or has χ_f < 9 and an obstruction strictly inside the boundary (Theorem P, Remark 2).
- **Pilots.** With A = 4, W = 36 and 22–25 vertices:
  - protected runs (V1–V3 skeletons, 2 × 300 s each) reached best energies 47, 52 and 96;
  - unprotected runs (240 s each) reached 16 (H = 14, L = 8), 22 (13, 10) and 40 (12, 12).
- **Energy is misleading.** The energy-16 state is 8-colourable with χ_f = 8 ([data/k9_unprotected_best.json](data/k9_unprotected_best.json)). A few violated sets (4 heavy triples, 8 heavy-pair-plus-light sets, 4 odd tight sets) cost a whole colour.
- **Unweighted capacity 3** (all weights 1, A = 3, unprotected, 240 s each):
  - At k = 8, n = 24, the run reached energy 11. Its best state has α = 3, but its χ_f is 25/3, so it is of the weighted capacity-3 type, with 11 odd triples.
  - At k = 9, n = 27, the run stalled at energy 250. Its best state (m = 149) still has α = 5 and 129 independent 4-sets. A W = 9A boundary there needs a biplanar graph of independence ratio 1/9; whether one exists on 27 vertices is UNKNOWN.
- **Next step.** Bound the energy by the LP value instead of counting violations, or use larger A so that one violation costs less.

*Why ten is hard (synthesis).*
- **(a)** Every known ninth colour is a pentagon defect worth exactly half a colour. It is paid fractionally (17/2) in Sulanke-type graphs, as a weighted unit (25/3), or hidden at the LP boundary (χ_f = 8).
- **(b)** Biplanarity allows one odd anti-component, not two (Theorem B). The fractional mechanism therefore cannot stack.
- **(c)** Hajós preserves χ and lowers χ_f (Theorem H).
- **(d)** The nine-colourings of every known obstruction are flexible (finding 6), so no single added edge or identification tips them over.
- **(e)** A ten-colour witness needs a W = 9A boundary, which requires a dense heavy core: for template (2,1), the heavy vertices span a graph with α ≤ 2. It must then carry a parity defect on top. Pilots are far from that.

So ten requires a new parity defect at the χ_f = 9 boundary, not a sharper version of the old one. Whether biplanarity permits it is UNKNOWN.

## 7. Follow-up: the nine-colour boundary question

[BOUNDARY.md](BOUNDARY.md) asks whether any biplanar graph reaches χ_f = 9 with independent sets of size ≥ 3, which is the gate for the LP-boundary route to ten.
- **Theory (proved):** Theorem D (non-neighbourhood descent) and the capacity-3 and capacity-4 template lemmas, including a pentagon parity filter.
- **Positive control:** the search rediscovered K5 ∨ C8(2,3).
- **Main search:** no α ≥ 3 boundary graph was found; every template stalls at 2–12 violations, all through heavy vertices.
- **By-products (checked):**
  - certified s = 2 (15/75) and s = 0 (17/88, K8-free, no universal vertex) nine-critical α = 2 graphs, so Theorem B is sharp;
  - heuristic evidence that α ≤ 2 biplanar graphs stop at 17 vertices.

## Replay

```
python3 tools/replay.py                    # all 21 certificate directories (needs networkx; drat-trim optional)
python3 tools/replay.py --skip-drat        # without DRAT
python3 tools/replay.py parity-21-107-a    # one directory
```

The replay shares no code with the producers. It checks:
- the layers;
- the CNF, clause by clause;
- DRAT, via drat-trim;
- every stored colouring;
- fractional certificates, with its own exact MWIS;
- parity certificates, by its own enumeration of tight sets.

Large proofs are gzipped as elsewhere in the repository.

## Files

- `tools/` — `emk.py` (kernel: loading, planarity, SAT/DRAT, exact MWIS, rational χ_f certificates), `autopsy.py`, `tight.py`, `hajos.py`, `hajos_checks.py`, `parity_anneal.py`, `skeleton.py`, `verify_hit.py`, `scan_donors.py`, `recheck_donors.py`, `rigidity.py`, `replay.py`.
- `certificates/` — per-graph cores, CNFs, DRAT proofs, colourings and fractional certificates. This includes the two new 21/107 graphs and Sulanke stars r = 1, 2, 3.
- `data/` — `autopsy.json`, `isomorphism.json`, `hajos.json`, `skeleton*.json`, `pentagon_parity.json`, `donor_recheck.json`, `donor_scan.json`, `rigidity.json`, `k9_pilots.json`, `k9_unprotected_best.json`, `boundary_runs.json`, `boundary_stalled_states.json`, `alpha2-s0-17.json`, `alpha2-s2-15.json`.

Dependencies: Python 3.12, python-sat (CaDiCaL 1.9.5), networkx 3.5, scipy/HiGHS (LP only; every reported value is re-proved by rational certificates), and the repository's native `cadical`/`drat-trim` builds.
