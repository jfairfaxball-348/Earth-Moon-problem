# What a proof that ten colours are needed must contain

*Written 17 December 2026 from the repository's evidence. **This note does not raise the lower bound: 9 ≤ χ₂ ≤ 12 still stands.***

It sets out three things:
- the form any proof of χ₂ ≥ 10 has to take;
- what the 1,459 ten-colour candidates and the 1,294 nine-chromatic biplanar graphs collected in December 2026 have in common;
- which routes are left.

Four computations are new here, and all can be replayed:
- [nine-flexibility](../validation/lower-bound/nine-flexibility/) shows that no known biplanar graph is one edge short of needing ten colours;
- [corpus-profile](../validation/lower-bound/corpus-profile/) tabulates every candidate;
- [route-c](../validation/lower-bound/route-c/) tests small graphs against the new reduction of §5;
- [m1-below-19](../validation/lower-bound/m1-below-19/) settles milestone M1 on at most 18 vertices (§5): since 22 December it shows that no ten-chromatic graph there is within one edge of biplanar.

## 1. The form of any proof

χ₂ ≥ 10 says that some graph whose edges split into two planar graphs needs ten colours. If an infinite example existed, the de Bruijn–Erdős theorem would give a finite one. So every proof, however conceptual, ends with a finite biplanar graph G with χ(G) ≥ 10. A proof that is "mathematical rather than brute force" is one where:
- G comes from a family with structure;
- the two planar layers are given by a rule;
- the failure of nine colours follows from a theorem, not from a SAT search.

Sulanke's K₆ ∨ C₅ is the model. Its layers can be drawn by hand, and χ = 6 + 3 because chromatic number adds under joins.

Three statements are equivalent to χ₂ ≥ 10:

1. Some 10-critical graph is biplanar.
2. Some biplanar graph H has nonadjacent vertices u, v that lie on a common face of one layer, and every 9-colouring of H gives u and v the same colour.
   - For (1) ⇒ (2), take H = G − uv for an edge uv of G, with u and v cofacial in the layer that held uv.
   - For (2) ⇒ (1), note that H + uv is biplanar and needs ten colours.
3. Some 10-chromatic graph G has β(G) = 0. Here β(G) is the least number of edges whose deletion leaves a biplanar graph.

Dropping "on a common face" from (2) gives a weaker statement that every proof must still pass through:

> **Milestone M1 (necessary).** A biplanar graph H with a *9-forced pair*: nonadjacent u, v that get the same colour in every 9-colouring of H. Equivalently, a 10-chromatic graph G with β(G) ≤ 1.
>
> M1 follows from χ₂ ≥ 10: delete any edge of a biplanar 10-critical graph.

**The frontier in these terms.** K₁₀ minus two disjoint edges is biplanar ([split](../validation/lower-bound/nine-flexibility/k10-minus-two-disjoint-edges.json), layers of 24 and 19 edges). K₁₀ minus one edge contains K₉, which is not biplanar, so β(K₁₀) = 2. The least β over 10-chromatic graphs is therefore 0, 1 or 2.
- β = 2 is attained, by K₁₀.
- No graph is known to have β = 1. Finding one is M1, and it needs at least 19 vertices (§5). The corpus candidates were never tested for β = 1 edge by edge, but the solver's best partial splits always left at least two edges unplaced (§3.3).
- Reaching β = 0 is the theorem.

Milestone M1 has a planar analogue that holds at the top colour count. The two hubs of a pentagonal bipyramid get the same colour in every 4-colouring, and the graph is planar. By the Four Colour Theorem the hubs can never be cofacial. The analogue one level down also holds for biplanar graphs. Agent B's 11/49 gadget, two vertices joined to all of K₄ ∨ C₅, is biplanar and forces its two probes to share a colour in every 8-colouring ([source](../research/ai-agent-b/2026-12-07-draw-a-k8-free-quiet-equality-donor/README.md)).

## 2. Conditions every witness must meet

| Condition on a 10-critical biplanar witness G (n vertices, e edges) | Status | Source |
| --- | --- | --- |
| Minimum degree at least 9 and e ≤ 6n − 12 | Classical | — |
| e ≥ (44n − 35)/9 | Kostochka–Yancey | [literature](../shared/LITERATURE.md) |
| Clique number at most 8 | K₉ has thickness three | [master findings](../shared/MASTER_FINDINGS.md) |
| Independence number at least 3 | Szeider 2026, source-stated | [master findings](../shared/MASTER_FINDINGS.md) |
| At least 19 vertices | Hand proof with computer checks (CLM-0165), unreviewed, conditional on Kostochka–Yancey; 17 was source-stated (CLM-0024). Unrefereed sources claim 21 (SRC-0047) | [m1-below-19](../validation/lower-bound/m1-below-19/CLOSED_WINDOWS.md) |
| A join K_a ∨ H only for a ≤ 3. For a = 3 the order h is at most 16. Apex budgets: e(H) ≤ 5h − 6, 4h − 1 and 3h + 3 for a = 1, 2, 3 | CLM-0139, conditional on Kostochka–Yancey | [claims](../catalogue/CLAIMS.md) |
| Any Hajós construction from K₁₀ uses at least eleven binary joins and 26 identifications | Computer-assisted, Agent C | [master findings](../shared/MASTER_FINDINGS.md) |
| For every K₈ Q, no vertex set outside Q that is connected in one layer may reach all of Q, in the sense of the K₉-contraction lemma | Proved; built into the solver | [solver guide](../tools/EARTH_MOON_SOLVER.md#how-the-checks-work) |
| G − e contains a 9-forced pair for every edge e (milestone M1) | Proved above | This note |
| At least 19 vertices even for β(G) = 1 | Hand proof with large computer-checked steps (CLM-0167), unreviewed, conditional on Kostochka–Yancey | [m1-below-19](../validation/lower-bound/m1-below-19/ONE_MISSING_EDGE.md) |
| If F9 holds (χ_f ≤ 9 for every biplanar graph), then χ(G) − χ_f(G) ≥ 1 | Conjecture F9 | [discovery report](../validation/lower-bound/discovery/2026-12-16-hard-control-and-pause/README.md) |
| χ_f(G) ≤ 11 | Szeider, 16 Dec 2026; the sparse-graph step is checked in Lean | [Zenodo 25297393](https://zenodo.org/records/25297393) |
| χ_f(G) ≤ 53/5 = 10.6, superseding the row above | Szeider, version 3 of 21 Dec 2026, formalised in Lean; statement inspected, not replayed (SRC-0074) | [Zenodo 25481162](https://zenodo.org/records/25481162) |
| A witness of minimum order has no K₈ of degree-9 vertices; if its maximum degree is at most 10, each K₈ has at most one | Proved by hand (CLM-0152); rechecked step by step in a second session on 21 Dec, no outside review | [low-k8](../upper-bound/low-k8/README.md) |
| A witness of minimum order has no K₉ − e whose vertices all have degree at most 10 | Proved by hand (CLM-0157); rechecked in a second session on 22 Dec, no outside review; uses the computer-checked fact that K₁₀ minus a triangle is not biplanar | [delta-twelve](../upper-bound/delta-twelve/README.md) |
| Maximum degree at least 11 | Conditional on an unrefereed preprint of 20 Dec 2026 that claims the Borodin–Kostochka conjecture (CLM-0163) | [BK_PREPRINT](../upper-bound/delta-twelve/BK_PREPRINT.md) |

**Literature check, 17 Dec 2026.** No source reports a 10-chromatic biplanar graph, and the bounds 9 ≤ χ₂ ≤ 12 still stand. Two items were new to this map.

- **Szeider's χ_f ≤ 11.** It holds for every K₉-free graph in which each set S of at least three vertices spans at most 6|S| − 12 edges. The eight route H candidates are in that class: none contains K₉, and the exact scan found no set over budget ([route-h](../validation/lower-bound/route-h/)). They also need ten colours, so the class contains 10-chromatic graphs. Counting edges, together with excluding K₉, therefore cannot prove χ₂ = 9. Any proof in either direction must use planarity itself.
- **A 19-vertex survivor.** J. N. Beasley's manuscript ([github](https://github.com/dicipler-pixel/earth-moon-kakeya-certificates)) reports a 100-edge, 10-chromatic graph whose thickness is unknown, with no edge list. It has 19 vertices and no independent triple, so Szeider's independence-two theorem in the row above already rules out its biplanarity.

**Literature check, 21 Dec 2026.** Szeider's version 3 improves the fractional bound to χ_f ≤ 53/5. Its proof uses two more properties of biplanar graphs:
- (iii) at most two vertices outside a K₇ are complete to it, because K₁₀ minus a triangle is not biplanar;
- (iv) a K₈ identification lemma.

These need actual biplanarity, not edge counts. So the remark above about the route H class concerns the 16 December version only. No K₇ in the route H graphs has even one common neighbour, so (iii) does not exclude any of them. Their best partial splits were improved ([flip-annealing](../validation/lower-bound/flip-annealing/README.md)), but by 22 December every one of them was shown not to be biplanar ([route-h](../validation/lower-bound/route-h/)).

## 3. What the data says

The corpus is the solver queue: 1,459 labelled graphs posted by agents A–D, each meant to need ten colours. Their verdicts are in the [ledger](../validation/lower-bound/solver-verdicts/README.md):
- 1,094 not biplanar;
- 22 nine-colourable after all;
- 311 unresolved by the solver but closed by a repository proof;
- 32 genuinely open.

No candidate was split. The per-graph table is [profile.jsonl](../validation/lower-bound/corpus-profile/profile.jsonl), and [summarize.py](../validation/lower-bound/corpus-profile/summarize.py) prints every figure below.

### 3.1 Nearly every design is built on K₈

- 1,440 of the 1,459 candidates contain K₈. Only 19 have clique number 7: 3 refuted, 1 nine-colourable, 6 closed by repository proofs and 9 open on 17 December. All nine have since been shown not to be biplanar (route H).
- 1,091 of the 1,094 refutation cores contain K₈. This partly reflects the solver, whose strongest cuts are K₉ contractions through a K₈, but the K₈ was in the design to begin with.

The K₈-free class holds 1.3% of the corpus, yet it contained 9 of the 32 graphs that were open on 17 December.

### 3.2 The recurring cores are forcing gadgets one level too high

The [common-cores table](../validation/lower-bound/solver-verdicts/common-cores.json) lists 105 small refutation cores, with 279 graph entries between them. 67 of the 105, covering 230 of the entries, are joins: their complements are disconnected. The commonest is K₅ ∨ C₅ ∨ 2K₁ (12 vertices, 60 edges, 54 graphs). That graph is the natural **9-colour probe gadget**: two nonadjacent probes joined to an 8-chromatic core, so the probes share the ninth colour in every 9-colouring.

Here is how the gadget behaves at each colour count:

| Colours forced | Gadget: two probes joined to a core | Biplanar? |
| --- | --- | --- |
| 4 (planar analogue) | C₅ ∨ 2K₁, the pentagonal bipyramid | Planar |
| 8 | K₄ ∨ C₅ ∨ 2K₁ (11/49) | Yes, used in Agent B's K₈-free 9-chromatic donor |
| 9 | K₅ ∨ C₅ ∨ 2K₁ (12/60) | **No**: the commonest refutation core |
| 9 | Hajós(K₈,K₈) ∨ 2K₁ (17/85), whose core has the fewest edges Kostochka–Yancey allows for an 8-critical graph | **No**: [new DRAT-verified refutation](../validation/lower-bound/nine-flexibility/probe-hajos-k8-k8/) |

The second commonest core, K₄ ∨ C₅ ∨ (K₂ ∪ K₁) (36 graphs), is the same gadget with three probes, two of them adjacent.

The Hajós row extends CLM-0140. That claim covers (K₄−e) ∨ Hajós(K₆,K₆) and (K₃−e) ∨ Hajós(K₇,K₇), and the new row is the member (K₂−e) ∨ Hajós(K₈,K₈). The core contains K₈ − e, but that is not enough to exclude it. K₈ − e with one probe is K₉ − e, and with both probes it is K₁₀ minus two disjoint edges. Both are biplanar ([split](../validation/lower-bound/nine-flexibility/k9-minus-one-edge.json), [split](../validation/lower-bound/nine-flexibility/k10-minus-two-disjoint-edges.json)). Its refutation uses 91 K₉-contraction cuts, 8 merge cuts and 4 Kuratowski cuts. Hajós(K₈,K₈) is one of three 8-Ore graphs on 15 vertices, the sparsest 8-critical graphs of that order. The other two fail the same way ([m1-below-19](../validation/lower-bound/m1-below-19/)).

### 3.3 The designs were saturated and still never came within one edge

- 1,447 of 1,459 candidates have at least 90% of the Euler maximum 6n − 12 edges; the median is 98.6%.
- The solver's best partial splits never placed all but one edge of any certified ten-colour graph. The closest left 2 edges unplaced, and both of those graphs were then refuted.
- The 32 genuinely open graphs are further from a split: their best partial splits leave at least 11 edges unplaced.

### 3.4 Fractional profile

Exact χ_f, with rational certificates on both sides, was computed for 656 candidates: every one with at most 34 vertices and 42 larger ones. 651 of them are certified to need ten colours, and the table counts those.

| χ_f | Candidates | Verdicts |
| --- | ---: | --- |
| > 9 (19/2, 28/3, 37/4, 46/5, 55/6, 10) | 396 | All not biplanar or closed |
| = 9 | 174 | All not biplanar or closed |
| < 9 (from 35/4 to 143/16) | 81 | All not biplanar or closed |

- **Consistent with F9.** 61% of the measured designs needed ten colours for fractional reasons, and none of them was biplanar.
- **The gap mechanism is not missing.** 81 candidates have χ_f < 9, so their integrality gap exceeds one. They still failed on geometry.
- **Search can now find a gap one level down.** On 22 Dec, a flip search with χ_f ≤ 8 imposed found a biplanar graph with χ = 9 and χ_f = 8 from random starts (CLM-0158). Its 9-critical core is K₂ ∨ R on 16 vertices. A search restricted to K₂ ∨ R reached such a graph in 62 of 80 restarts and gave 17 more (CLM-0166); at ten colours, with one edge allowed outside both layers, it found none. The engines of 16 Dec found only fractionally forced graphs at eight colours ([discovery report](../validation/lower-bound/discovery/2026-12-16-hard-control-and-pause/README.md)).

### 3.5 The biplanar side is 9-flexible

The 1,294 harvested biplanar graphs that are not 8-colourable all have verified planar layers and range from 11 to 160 vertices. For each graph a short list of proper 9-colourings was found that gives every nonadjacent pair two different colours: 1,280,844 pairs in all, at most 29 colourings per graph.

- So **no known biplanar graph has a 9-forced pair**, and milestone M1 has no instance in the repository.
- The certificate is [certificates.json.gz](../validation/lower-bound/nine-flexibility/certificates.json.gz). The [checker](../validation/lower-bound/nine-flexibility/check.py) uses only the stored colourings.
- A positive control, K₅ ∨ C₅ ∨ 2K₁, is correctly reported as forced.

## 4. Why the designs failed

The designs reached ten colours in two ways, and each ran into a known wall:

1. **Fractionally (61% of those measured).** If F9 is true these could never be biplanar. All of them fell, mostly to K₉-contraction cuts.
2. **By forcing gadgets.** Probes joined to an 8-chromatic core manufacture the 9-forced pair that M1 asks for. The 8-chromatic cores actually used were joins with C₅ and their variants, or Ore-type graphs built from K₈. Joins with C₅ exceed the edge budget, or contain a K₈ whose contraction gives K₉. The Ore-type cores, Hajós(K₈,K₈) and the other two 8-Ore graphs on 15 vertices, fall to the same contraction (§3.2). The docking and satellite-capacity barriers in [BARRIERS.md](BARRIERS.md) then close the variants that spread the gadget out.

Put briefly, the corpus tried to build the bipyramid analogue of §1 out of K₈. Every K₈-based attempt failed, and no other kind has been tried at scale.

## 5. Routes that remain

| Route | What it needs | Status |
| --- | --- | --- |
| **A. Probe gadget over a K₈-light core** (gives M1) | An 8-chromatic C with C ∨ 2K₁ biplanar | Open. See below. |
| **B. Rigidity without full probes** (gives M1) | A 9-forced pair whose Kempe linkages are spread over the graph | Open; see the Kempe lemma below |
| **C. Two adjacent apices over a planar graph plus a linear forest** (new reduction, below) | P ∪ L with χ = 8, where P is planar and L a linear forest or a Hamiltonian cycle | Open. Needs at least 22 vertices; such graphs never contain K₇. No member with χ = 7 is known |
| **D. Two apices over a doubly outerplanar graph** | A union of two outerplanar graphs with χ = 8 | CLM-0018. The largest known value is only 6; Gethner–Sulanke place the maximum in {6, 7, 8} |
| **E. One apex over planar ∪ outerplanar** | χ = 9 | CLM-0018 |
| **F. Topological bound** | A biplanar graph whose box complex B(G) has ℤ₂-coindex at least 8, or more generally whose Hom(K₂, G) has Stiefel–Whitney height at least 8 | First test done ([route-f](../validation/lower-bound/route-f/)): no graph in the repository qualifies. All 61 non-fractional seeds are capped at 8, and every route H candidate at 7 or 8. Mycielski lifts of 9-chromatic graphs are never biplanar. See below |
| **G. Fractional** | χ_f > 9, or independence ratio below 1/9 | Contradicts F9. 396 such designs failed. Gethner and Sulanke's open problem asks only for a ratio below 2/17 |
| **H. The nine K₈-free candidates** | Splits, or refutations | **Closed: none of the nine is biplanar** ([route-h](../validation/lower-bound/route-h/)). All had verified proofs that they need ten colours. 1412-82-441 breaks Euler's bound: 42 of its vertices induce 241 > 240 edges. 0890-91-522 has a tight 28-vertex subgraph with a four-vertex cut (CLM-0155, CLM-0156). 0665-47-268, 1455-55-305, 1456-52-299, 1457-55-312, 1458-95-538 and 1459-103-591 have too many copies of K₄ ∨ K₂,₂,₂ on overlapping hub triangles (CLM-0159, DRAT proofs). 0901-94-545 contains K₃ ∨ C₄ ∨ C₅, which is not biplanar (CLM-0160, enumeration). Counting could not refute the last seven, and general search, with K₇ two-branch and three-branch cuts, did not decide them |

### Route A: the shape of a probe gadget

Let C ∨ 2K₁ be biplanar, with probes p and q, and let c = |C|.

- **Hereditary budget.** For every S ⊆ V(C), S ∪ {p, q} is biplanar, so e(S) + 2|S| ≤ 6(|S| + 2) − 12. That is, **e(S) ≤ 4|S|**. Hence C has maximum average degree at most 8. An 8-critical subgraph needs average degree at least 54/7 − o(1) by Kostochka–Yancey, so the window is narrow but nonempty.
- **Clique number at most 7.** K₈ in C would give K₉ with one probe.
- **Two holes per layer.** In layer j, the layer-j neighbours P_j of p lie on one face of C's layer-j drawing, and likewise Q_j for q. Each face of length ℓ costs ℓ − 3 edges against a triangulation, and P₁ ∪ P₂ = Q₁ ∪ Q₂ = V(C). Near the budget, then, each layer of C is a triangulated disc with at most two holes. The holes carry the probe neighbourhoods, and every vertex of C lies on a p-hole in some layer and a q-hole in some layer.
  - Doubly outerplanar graphs (route D) are the special case where each layer has one hole holding all the vertices.
  - Planar ∪ linear forest (route C) is the special case where one layer has two holes, each holding all the vertices.
- **What fails.** K₅ ∨ C₅ fails, and so do all three 8-Ore cores on 15 vertices, Hajós(K₈,K₈) among them (§3.2). Any useful core must avoid the K₉-contraction configurations: few or no K₈s once a probe is added, and preferably K₇-free.

**The tight case is exact.** Suppose e(C) = 4c, so that C ∨ 2K₁ has exactly 6(c + 2) − 12 edges. Then each layer T_j of C ∨ 2K₁ is a triangulation.
- The probes are not adjacent, so deleting them from T_j leaves C's layer j with exactly two non-triangular faces. They are bounded by the link cycles of p and q, which pass through exactly P_j and Q_j.
- Since P₁ ⊔ P₂ = Q₁ ⊔ Q₂ = V(C), the two holes of layer 2 span the complements of the two holes of layer 1. In particular C[P₁], C[P₂], C[Q₁] and C[Q₂] each contain a Hamiltonian cycle.
- Euler's formula gives e(C₁) = 3c − |P₁| − |Q₁| and e(C₂) = c + |P₁| + |Q₁|.

**This is where the small M1 windows lead.** At a = 3, deleting an edge of the K₃ from K₃ ∨ F leaves exactly this gadget, with probes the edge's two ends and C = K₁ ∨ F (8-chromatic). At |F| = 14 and |F| = 15 the deletion is Euler-tight (§5, M1 on at most 18 vertices), so C = K₁ ∨ F meets e(C) = 4c exactly: 60 = 4·15 and 64 = 4·16. For deletions in the K₃, then, these a = 3 windows are tight route A gadgets. Both windows have since been closed (CLM-0167), so no such gadget exists with |C| ≤ 16.

The question for route A is whether an 8-chromatic graph can have this two-hole shape. If its probes can also be put on one face, route A proves χ₂ ≥ 10 outright.

### Milestone M1 on at most 18 vertices

Gallai's theorem says that a 10-critical graph on at most 18 vertices is a join. This makes the small cases of M1 a finite question, and [m1-below-19](../validation/lower-bound/m1-below-19/) answers it.

**Closed on 22 December.** A ten-chromatic graph on at most 18 vertices has β(G) ≥ 2, so M1 needs at least 19 vertices ([ONE_MISSING_EDGE.md](../validation/lower-bound/m1-below-19/ONE_MISSING_EDGE.md), CLM-0167). It is a hand proof with large computer-checked steps, unreviewed. The rest of this section is the earlier analysis, which led to that proof.

**Theorem.** Let G be 10-critical on at most 18 vertices with β(G) ≤ 1. Then G = K_a ∨ F, where F is (10 − a)-critical, has a connected complement and is not an Ore graph. It also lies in one of these windows:
- a = 3: 13 ≤ |F| ≤ 15 and e(F) ≤ 3|F| + 4;
- a = 2: |F| ∈ {15, 16} and e(F) ≤ 4|F|;
- a = 1: |F| = 17 and e(F) ≤ 5|F| − 5.

The theorem assumes Kostochka–Yancey and its non-Ore refinement, as CLM-0142 does.

The proof runs as follows:
- An enumeration shows that only 12 join types fit the budget of 6n − 11 edges.
- In each Ore type, two K₉s share only the K_a, so the deleted edge must lie in K_a.
- The edge-deleted graphs that result are certified not biplanar. Most were already certified (CLM-0140 and CLM-0143). The probe gadgets over the three 8-Ore graphs on 15 vertices are new: one is in [nine-flexibility](../validation/lower-bound/nine-flexibility/probe-hajos-k8-k8/), and two are new here.

These are the windows CLM-0142 already lists as unresolved for biplanar joins, with one more edge allowed. **So a biplanar graph on at most 18 vertices with a 9-forced pair contains such a K_a ∨ F, with at most one edge removed.** Here F is a near-extremal critical graph that is not Ore, of the same kind a full witness would need.

**First windows searched, 17 December** ([m1-below-19](../validation/lower-bound/m1-below-19/#the-windows), exact SAT enumeration without proof logging):
- **7-critical graphs on 13 vertices with 42–43 edges.** The search is complete. There are exactly 2 up to isomorphism, and for both K₃ ∨ F with one edge deleted is not biplanar. **This window is closed.**
- **7-critical graphs on 14 vertices with 46 edges.** The search is partial; it found 3 classes. **8-critical graphs on 15 vertices with 56–60 edges.** Also partial; it found 46 classes.
- For all 49 graphs from the partial searches, every one-edge deletion of the join was tested: 173 graphs, none biplanar. drat-trim verified every proof.
- **The closest to the edge budget** are five deletions with 89 edges, one below the maximum. Natively each falls in under 14 seconds. The 11–23 minutes first measured came from the NetworkX fallback, used because the native planarity library was not built.

What remained was the rest of those two partial windows and three windows not searched at all: 7-critical on 15 vertices, 8-critical on 16 and 9-critical on 17.

**No witness lies in these windows** ([CLOSED_WINDOWS.md](../validation/lower-bound/m1-below-19/CLOSED_WINDOWS.md), 22 December, unreviewed). If β(G) = 0 then G has no K₉, so F has no K_{9−a}. Counting edges around an independent triple of F then leaves two shapes, and both can be coloured. If F has no independent triple, only four graphs are left, and none of their joins is biplanar. So the windows mattered only for β(G) = 1.

**Two facts for finishing the windows.**
- **In both of the a = 3 windows left then, a deletion would be Euler-tight.** At |F| = 14 the only edge count is 46, and K₃ ∨ F has 91 = 6·17 − 11 edges. At |F| = 15 the only count is 49, and it has 97 = 6·18 − 11. So any M1 example there is the union of two triangulations, one per layer. The same holds at the top edge count of every other window: e(F) = 60 at a = 2, |F| = 15; 64 at a = 2, |F| = 16; 80 at a = 1. The geometric test is then the easy part, since the solver's full-layers rule applies to tight graphs. What is left is enumerating F.
- **Independence number.** A k-critical F on n ≥ 2k vertices has α(F) ≥ 3.
  - *Proof.* If α(F) = 2, then for an edge uv every independent set of F − uv has at most 3 vertices, and any 3-set contains both u and v. A (k − 1)-colouring of F − uv therefore has at most one class of size 3, so it covers at most 3 + 2(k − 2) = 2k − 1 vertices. ∎
  - So F has α ≥ 3 in the a = 3 windows (k = 7, |F| ∈ {14, 15}) and at a = 2, |F| = 16 (k = 8, n = 2k). Only the windows with n = 2k − 1 (a = 2, |F| = 15 and a = 1, |F| = 17) allow α = 2. The three hard 59-edge graphs found at a = 2, |F| = 15 have α = 2, as this allows.

### Route B: the Kempe lemma for forced pairs

If (u, v) is a 9-forced pair in H, then in every 9-colouring φ of H:
- N(u) and N(v) each contain all eight colours other than φ(u). Otherwise recolour u.
- For each colour c ≠ φ(u), the (φ(u), c)-Kempe component of u contains v. Otherwise swap colours on it.

So u and v are joined by eight Kempe paths. Their vertices of colour c are disjoint for different c, and they may share only vertices of colour φ(u). This is the fingerprint any rigid configuration must show. A design can be tested for it before any geometry is attempted.

**Forced pairs cannot come from global rigidity.** No biplanar graph is uniquely 9-colourable.

*Proof.*
- In a uniquely k-colourable graph, any two colour classes induce a connected subgraph; otherwise swapping the colours on one component gives a second colouring. So the graph has at least (k − 1)n − k(k − 1)/2 edges. For k = 9 this is 8n − 36 ≤ 6n − 12, so n ≤ 12.
- The same connectivity makes every singleton class adjacent to every other vertex. With 9 classes on at most 12 vertices there are at least 6 singletons.
- With 7 or more singletons, they form K₇ and the rest contains an edge, which gives K₉.
- Otherwise the graph is K₆ ∨ H, where H is uniquely 3-colourable with three classes of size 2. Adding the edge inside one class makes H 4-chromatic, so it contains a 4-critical graph on at most six vertices. By Gallai's theorem the only ones are K₄ and the 5-wheel. An exhaustive check of all 117 such H agrees. So (K₆ ∨ H) + e contains K₁₀ or K₇ ∨ C₅, and both have β ≥ 2 (§5, M1 on at most 18 vertices). Hence K₆ ∨ H is not biplanar. ∎

So a biplanar 9-forced pair, if one exists, sits in a graph with many 9-colourings. The Kempe linkages must hold the pair together without fixing the rest of the colouring.

### Route C: two apices over a planar graph plus a linear forest

**Lemma.** Let C = P ∪ H on one vertex set, where P is planar and H is contained in some cycle through every vertex of C (the cycle's other edges need not be in C). Then C ∨ K₂ is biplanar. Hence χ₂ ≥ χ(C) + 2.

*Proof.* Put H and both apices u, v in layer 1. Draw the Hamiltonian cycle as a circle, with u inside and v outside, both joined to every cycle vertex. This is a double wheel, which is planar. Put P and the edge uv in layer 2: u and v have no other layer-2 edges, so layer 2 stays planar. Every edge of C ∨ K₂ is in one of the two layers. ∎

Every linear forest lies in a Hamiltonian cycle on the same vertices, so the class is exactly the graphs that are **planar plus a linear forest**, together with those that are planar plus a Hamiltonian cycle.

Consequences:
- Every subgraph of such a C is again of this form, so it has at most 4n − 6 edges. Hence C is 7-degenerate and 8-colourable.
- Such graphs are K₇-free, since K₇ ∨ K₂ = K₉.
- An 8-critical example needs n ≥ 22 by Kostochka–Yancey.

This class is not among the reductions recorded in [CLAIMS](../catalogue/CLAIMS.md). Those are CLM-0015 for one apex and CLM-0018 for planar ∪ outerplanar and doubly outerplanar. It sits inside planar ∪ outerplanar but asks for eight colours instead of nine. A web search found no study of the chromatic number of planar graphs plus a matching or a linear forest.

**Small cases** ([route-c](../validation/lower-bound/route-c/), exact membership by lazy SAT):
- K₆, K₇ − e and Hajós(K₆,K₆) are in the class, so χ = 6 is attained.
- K₇ is not, as the lemma requires.
- The 7-chromatic graphs Hajós(K₇,K₇), K₂ ∨ Hajós(K₅,K₅) and K₁ ∨ Hajós(K₆,K₆) are not in the class.
- Nor are the five 7-critical non-join graphs found in the M1 windows on 13 and 14 vertices, though each is 3 or 4 edges inside the class's budget.

**Shape of a route C witness.** Let C = P ∪ L be 8-critical on n vertices, with P planar, L a linear forest, and no edge in both.
- Every vertex has degree at least 7 in C and at most 2 in L, so its degree in P is at least 5.
- P has at most 3n − 6 edges, so Σ (deg_P(v) − 6) ≤ −12. Every term is at least −1, so at least 12 vertices have P-degree exactly 5. Each of them is an inner vertex of a path of L and has degree exactly 7 in C.
- A matching is not enough. A planar graph plus a matching has at most 3n − 6 + n/2 edges, as does each of its subgraphs, so it is 6-degenerate and hence 7-colourable. The same count gives 8 for planar plus a linear forest, which is why route C needs the extreme case.

A literature search on 17 Dec 2026, for planar graphs plus a matching, a path or a linear forest, found no study of their chromatic number.

The first question for route C is therefore whether any member needs seven colours. That would give a new structured proof of χ₂ ≥ 9 one level below the target. If the class turns out to be 7-colourable, route C is closed.

### Route F: the topological bound

χ(G) ≥ coind(B₀(G)) + 1, where B₀ is the box complex (Matoušek–Ziegler). B₀ of a graph join is the join of the complexes, so the bound is at least additive under joins. It equals n for Kₙ and 3 for odd cycles. So **Sulanke's graph is topologically 9-chromatic** (6 + 3). The known lower bound is already a Borsuk–Ulam proof in disguise.

Topological bounds are the classical tool for χ well above χ_f, as Kneser and Schrijver graphs show, so F9 does not block this route. A biplanar graph of topological bound 10 would prove χ₂ ≥ 10 without any SAT certificate.

The Simonyi–Tardos zig-zag theorem gives a necessary condition: every proper colouring of such a graph contains a K₅,₅ whose ten vertices all have different colours, alternating between the two sides. K₅,₅ itself has thickness two, so this does not rule the route out.

**First test, 17 Dec 2026** ([route-f](../validation/lower-bound/route-f/)). The proof map asked whether the 61 harvested nine-chromatic biplanar graphs with χ_f ≤ 8 owe their gap to topology. They do not.
- **The bound tested.** It is χ ≥ h + 2, where h is the Stiefel–Whitney height of Hom(K₂, G). It covers Lovász's connectivity bound and both coindex bounds, and it is exactly what gives Sulanke's graph its 9.
- **What caps it.** h can only sit in a dimension where Hom(K₂, G) has nonzero ℤ₂-homology. The homology was computed exactly on Lovász's lattice of closed sets.
- **The 61 seeds.** None has homology above dimension 6, so topology certifies at most 8 colours for any of them. Their ninth colour is neither fractional nor topological.
- **Route H.** The eight candidates are capped at 7 or 8, although each needs ten colours.
- **The other seeds.** All of the other 660 seeds were tested. None is capped above 9. The 106 certified at exactly 9 are all joins of K₄, K₅ or K₆ with a small graph; 103 of them contain K₆ ∨ C₅ itself. A witness that is a join has a clique of at most three (CLM-0139), so this mechanism cannot reach ten.
- **Classical controls.** Hajós sums lose a colour: the Moser spindle is capped at 3, and Hajós(K₈, K₈) at 7. The Grötzsch graph and K₆ ∨ C₅ keep theirs. The repository's forcing gadgets are Hajós-type (§3.2).
- **Lemma.** No generalized Mycielskian of a 9-chromatic graph is biplanar, by Kostochka–Yancey and Euler. So the standard way of adding a topological colour is unavailable, and joins are limited by CLM-0139.

A topological witness would need nonzero ℤ₂-homology of N(G) in some dimension ≥ 8, a cheap screen that [topo_bound.py](../validation/lower-bound/route-f/topo_bound.py) runs in seconds. The ℤ₂-index itself, which can exceed h, was not computed.

## 6. Suggested order of work

1. **Aim at M1 first, not at full witnesses.** A forcing design can only work if some biplanar subgraph of it already has a 9-forced pair. Test that first, using the Kempe fingerprint or the 9-colourability of H + uv, before any geometry.
2. **Within M1, try route A with K₈-light cores.** Then route C, whose class is small and concrete; settle first whether it reaches seven colours. Route F's first test is done and found nothing to build on (§5); any new design should pass its homology screen before geometry is tried.
3. **The small windows are finished** (§5, M1 on at most 18 vertices): M1 needs at least 19 vertices (CLM-0167). From 19 vertices on, a 10-critical graph need not be a join. The same method would then have to list the 10-critical graphs on 19 vertices with 89 to 103 edges, a much larger search.
4. **Find a new K₈-free design.** Route H is closed: all nine of its graphs failed, each on an induced piece of at most 43 vertices. So test small induced pieces first, before any long split search. The rules for K₄ ∨ K₂,₂,₂ gadgets ([route-h](../validation/lower-bound/route-h/README.md#hub-triangles)) reject any design with three of them on one hub triangle, and many with overlapping triangles.
5. **Stop generating K₈-based or fractionally certified designs** (χ_f > 9). Together they are 99% of the corpus, and the walls in §4 explain their failure.

## 7. Assessment

The data cannot show that χ₂ = 9.
- Every quantitative signal in the corpus points the same way: no split, no 9-forced pair, and no partial split within one edge.
- But the corpus is not a sample of biplanar graphs. It is 99% K₈-based or fractionally certified, which are exactly the two mechanisms with known walls.
- The planar analogue of M1 holds at the top colour count. So the absence of 9-forced pairs is a gap in what has been built, not evidence of impossibility.

The cleanest next result would be either of two things:
- a biplanar 9-forced pair, which would put a graph at β = 1;
- a proof that biplanar graphs are 9-flexible, which would settle the problem the other way.

## Replay

```
python validation/lower-bound/nine-flexibility/check.py
python validation/lower-bound/corpus-profile/summarize.py
python validation/lower-bound/route-c/planar_plus_linear_forest.py
python validation/lower-bound/m1-below-19/join_types.py
python tools/earth_moon_solver.py verify --help
```

[nine-flexibility/README.md](../validation/lower-bound/nine-flexibility/README.md) explains how to replay the Hajós probe refutation and check the two small splits.
