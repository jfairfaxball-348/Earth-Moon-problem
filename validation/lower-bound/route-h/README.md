# Route H: the nine K₈-free candidates

The proof map's route H ([PROOF_MAP.md §5](../../../lower-bound/PROOF_MAP.md#5-routes-that-remain)) lists nine graphs from the queue. Each is K₈-free and within the edge budget 6n − 12, and none had a split or a refutation in the solver ledger. All nine have verified proofs that they need ten colours, so a split of any one would have proved χ₂ ≥ 10. **None of the nine is biplanar.**

| Graph | Why it is not biplanar | Found |
| --- | --- | --- |
| 1412 | 42 of its vertices induce 241 > 240 edges ([below](#the-euler-budget-exactly)) | 17 December 2026 |
| 0890 | a four-vertex cut in its tight subgraph ([below](#0890-is-not-biplanar)) | 21 December |
| 0665, 1455, 1456, 1457, 1458, 1459 | too many octahedron gadgets on hub triangles that overlap ([below](#hub-triangles)) | 22 December |
| 0901 | it contains K₃ ∨ C₄ ∨ C₅ ([below](#0901-is-not-biplanar)) | 22 December |

None of these exclusions has had an outside review. The six in the third row have DRAT proofs, but the argument that their clauses hold for every split is a hand proof. 0901 rests on an enumeration by two programs, with no DRAT proof.

The sections dated 17 December were written when eight graphs were open, and the one on 0890 when seven were.

[graphs/](graphs/) holds the nine graphs exactly as the queue ran them. [budget_scan.py](budget_scan.py) checks each against its row in the [solver-verdict ledger](../solver-verdicts/verdicts.jsonl) by labelled SHA-256 before using it.

## The Euler budget, exactly

Every subgraph S of a biplanar graph with |S| ≥ 3 has at most 6|S| − 12 edges. [budget_scan.py](budget_scan.py) finds the exact minimum of the slack 6|S| − 12 − e(S) over all such S, by one minimum cut per pair of non-adjacent vertices. The script's docstring gives the argument.

| Graph | n | m | Slack of the whole graph | Least slack over subgraphs | Tight subgraphs (slack 0) |
| --- | --- | --- | --- | --- | --- |
| 0665-47-268 | 47 | 268 | 2 | ≥ 0 | none |
| **0890-91-522** | 91 | 522 | 12 | 0 | one maximal one, on 28 vertices with 156 edges; **it is not biplanar** |
| 0901-94-545 | 94 | 545 | 7 | ≥ 0 | none |
| **1412-82-441** | 82 | 441 | 39 | **−1** | **42 vertices induce 241 > 240 edges** |
| 1455-55-305 | 55 | 305 | 13 | ≥ 0 | none |
| 1456-52-299 | 52 | 299 | 1 | ≥ 0 | none |
| 1457-55-312 | 55 | 312 | 6 | ≥ 0 | none |
| 1458-95-538 | 95 | 538 | 20 | ≥ 0 | none |
| 1459-103-591 | 103 | 591 | 15 | ≥ 0 | none |

[budget-scan.json](budget-scan.json) holds the full output, with the vertex sets.

So:
- **1412-82-441 is not biplanar.** Its 42 listed vertices induce 241 edges, one more than Euler's formula allows. This needs no SAT solver. The ledger keeps 1412 as UNKNOWN only because the owner's rule asks for a DRAT refutation. [SOLVER_ARCHITECTURE.md](../../../tools/SOLVER_ARCHITECTURE.md) says a literal K₉ excludes it, but its clique number is 7: the edge count is the reason.
- **No other candidate can be refuted by counting edges.** The search is exact, so this is settled, not a heuristic result.
- **0890's tight subgraph** would have to split into two edge-disjoint triangulations of 28 vertices if 0890 were biplanar. The next section shows that it does not.

## 0890 is not biplanar

*21 December 2026. The lemma is a hand proof. A second session [rechecked it](#review-22-december-2026) and found no error; it has had no outside review. Everything else here is checked by computer.*

**Lemma.** Let G be a biplanar graph with 6n − 12 edges, and let S be a set of vertices with G − S disconnected. In every split of G, each layer has a cycle with all its vertices in S. So G[S] contains two edge-disjoint cycles, and S has at least five vertices.

*Proof.* Both layers are triangulations. Let T be one of them, A one component of G − S, and F the set of faces of T that meet A. The vertices of a face are pairwise adjacent, so no face meets both A and another component. Let C be the edges that lie on exactly one face of F.
- C is not empty, because F leaves out the faces at the other components.
- Every vertex is on an even number of edges of C, so C contains a cycle.
- An edge of C has no end in A, or both its faces would be in F. It has no end in another component, or neither face would be. So both ends are in S.

Two edge-disjoint cycles do not fit on four vertices: a triangle of K₄ leaves only a star, and a 4-cycle leaves two disjoint edges. ∎

**Application.** 0890's tight subgraph has exactly three cuts of at most four vertices: {2, 3, 6, 7}, {2, 6, 7, 15} and {4, 5, 6, 7} in 0890's labels. Any one of them shows that the subgraph is not biplanar, and so neither is 0890.

**Evidence.**
- [tight_separators.py](tight_separators.py) finds the cuts and tries all 32 ways to split the five edges inside each. None leaves a cycle in both layers. This check uses neither the solver, nor its certificate code, nor a SAT solver.
- [evidence/0890-tight-separator/](evidence/0890-tight-separator/) holds a 17-clause formula with a DRAT proof that drat-trim verifies, and the map of the subgraph into 0890. `earth_moon_solver.py verify` returns `NOT_BIPLANAR` for 0890.
- As a control on the lemma, 439,000 random vertex sets were drawn in random triangulations. All 104,239 that separate contain a cycle.
- The [solver-verdict ledger](../solver-verdicts/verdicts.jsonl) still says UNKNOWN for 0890, as it does for 1412. It is rebuilt from the owner's queue, which has not run this rule.

<a id="review-22-december-2026"></a>**Review, 22 December 2026.** A second session of the same kind of agent rechecked the lemma, the solver rule and the application, and found no error. This is a recheck, not an outside review.
- *The lemma, by hand.* The dual of a triangulation is connected, so some edge separates a face in F from a face outside it, and C is not empty. Going round a vertex, the faces change between F and its complement an even number of times, so every degree in C is even. An edge with an end in A has both its faces in F, and an edge with an end in another component has neither. So C lies inside S. The two layers have 3n − 6 edges each and share none, so the two cycles are edge-disjoint. Two triangles on four vertices share an edge, so S has at least five vertices.
- *The lemma, by computer.* [review_clm0155.py](review_clm0155.py) checks every vertex set of every triangulation on 4 to 11 vertices. All 789,459 that separate contain a cycle. The earlier control was a random sample.
- *The solver rule.* A layer has a cycle on S exactly when it has an edge outside every spanning forest of G[S], and that is what the clauses say. The same script compares the clauses with their meaning for all 208 graphs on at most six vertices and all 145,252 ways to split their edges. They agree. The validator also refused eleven malformed rows, including one whose set is not tight and one that does not separate.
- *0890.* Recounted from the edge list with no repository code: 28 vertices, 156 edges, and the cut {2, 3, 6, 7} leaves parts of 9 and 15 vertices with five edges inside. The certificate replays with `verify`.

**The other seven.** The same idea gives a bound for graphs with spare edges: the [per-page form](../../../lower-bound/SATELLITE_CAPACITY.md#per-page-form) of the satellite bound. (The lemma is its tight case. That note credits the inequality to a paper by lunar_structure, which could not be opened from this session to compare the wording.) It refutes none of them so far.
- *Exact.* Over all cuts of at most four vertices: 0665 and 1456–1459 have none. 1455 has 54, which need at most 4 of its 13 spare edges. 0901 has 184, which need at most 2 of its 7.
- *Heuristic.* [separator_search.cpp](separator_search.cpp) anneals over boards of up to ten vertices and over subgraphs, for two runs of 240 s per graph. A positive score would be a certificate. The best scores were −1 for 0665, 0901 and 1456, −5 for 1455, and −6 for 1457–1459. On 0890 the same search finds a certificate within 20 s.

<a id="hub-triangles"></a>
## Six candidates have too many gadgets on overlapping hub triangles

*22 December 2026. The facts and the six exclusions are checked by computer with DRAT proofs. The theorem, and the argument that every clause holds for every split, are hand proofs that nobody else has checked.*

**The gadget.** 0665 and 1455–1459 are built from copies of W = K₄ ∨ K₂,₂,₂, that is, K₄ joined to an octahedron, or K₁₀ minus three disjoint edges. The copies meet only in *hubs*. In each copy the vertices are:
- 0, 1, 2: the hubs, one face of the octahedron, which other copies may share;
- 3, 4, 5: the *privates*, the opposite face, with k + 3 opposite (not adjacent to) k;
- 6, 7, 8, 9: the *twins*, that is, the K₄.

One copy alone splits in many ways: 385,447,008 labelled splits in 169,508 classes ([gadget_catalogue.cpp](gadget_catalogue.cpp)). The rules below say what every one of those splits must do for its hubs.

**Terms.** Fix a split L₁ ∪ L₂ of a graph that contains W, and a layer c. A *part* of W is a component of L_c on the seven privates and twins.
- Two privates are *joined* if one part contains both.
- A private *reaches* a hub if its part has a layer-c neighbour there.
- W *spans* a set X of hubs if a single part has layer-c neighbours at all of X.
- The outside *touches* a set X of octahedron vertices if a single component of L_c − V(W) has layer-c neighbours at all of X.

**Thirteen facts.** The conditions in one row never all hold. The same is true after renumbering the hubs (and the privates with them) and after exchanging the layers.

| Fact | These never all hold | Kuratowski rows | DRAT proof |
| --- | --- | --- | --- |
| 0 | layer 1: 3 and 4 are not joined; 3 does not reach 2; the outside touches {2, 5} | 6,563 | 1,789 KB |
| 1 | layer 1: 3 and 4 are not joined; W does not span {0, 1, 2}; the outside touches {2, 5} | 1,689 | 180 KB |
| 2 | 3 and 4 are not joined in layer 1; 3 and 5 are not joined in layer 2 | 0 | – |
| 3 | layer 1: neither 3 nor 4 reaches 0 or 1 | 614 | 46 KB |
| 4 | 3 reaches neither 0 nor 1 in layer 1; the outside touches {1, 4} in layer 2 | 5,165 | 1,184 KB |
| 5 | layer 1: no private reaches the hub opposite it | 74 | 8 KB |
| 6 | 3 does not reach 0 and 4 does not reach 1 in layer 1; 5 does not reach 2 in layer 2 | 396 | 33 KB |
| 7 | 3 does not reach 1 in either layer | 0 | – |
| 8 | layer 1: 3 does not reach 1; the outside touches {2, 5}; layer 2: contains the edge 12 | 9,112 | 3,215 KB |
| 9 | 3 does not reach 1 in layer 1; the outside touches {0, 1, 2} in both layers | 5,104 | 989 KB |
| 10 | 3 does not reach 1 in layer 1; the outside touches {1, 2, 5} in layer 2 | 7,091 | 1,310 KB |
| 11 | W does not span {0, 1, 2} in either layer | 4,780 | 840 KB |
| 12 | the outside touches {0, 3} in layer 1 and {1, 4} in layer 2 | none | – |

*Why a check on W alone is enough.* If the outside touches X in layer c, contract that component to one new vertex y in layer c. If it does so in the other layer too, contract there as well, to a second new vertex. Delete everything else outside W. Both layers stay planar, the parts of W do not change, and y is joined to all of X. So each fact is a statement about W with at most two extra vertices, and a finite formula decides it. Fact 12 needs no formula: the two contracted vertices act as edges 03 and 14, and the two layers would cover K₁₀ minus one edge, which contains K₉.

**Theorem.** No biplanar graph contains three gadgets that have the same three hubs and are otherwise disjoint.

*Proof.* Say that a gadget spans a layer if it spans {0, 1, 2} there.
1. Three gadgets cannot span the same layer. Contracting one spanning part of each would give K₃,₃ with the three hubs, inside a planar graph.
2. By fact 11 each gadget spans at least one layer. So some layer, say layer 1, is spanned by exactly two of them, A and B, and the third, C, spans layer 2.
3. By step 1, A and B do not both span layer 2. Say A does not.
4. The outside of A touches all three hubs in both layers: through B in layer 1, and through C in layer 2.
5. By fact 9, each private of A reaches, in layer 2, the two hubs that are not opposite it.
6. By fact 5, some private of A also reaches its opposite hub in layer 2. So A spans layer 2, against step 3. ∎

1455 has three gadgets on the hubs {0, 2, 4}, and 1456 has seven on {0, 1, 2}. So neither is biplanar. The theorem is sharp: two gadgets on one hub triangle do have a split ([two-gadgets.json](evidence/hub-triangles/two-gadgets.json)).

**The other four.** In 0665, 1457, 1458 and 1459 no hub triangle carries three gadgets, but the triangles overlap. For a few gadgets of each graph, [hubs.py](hubs.py) writes a formula whose clauses hold for every split. Its variables are the layers of the edges among hubs and of the edges that join a private to something outside its own gadget, the words defined above for each gadget and layer, and what each outside component touches. The clauses, and why each holds:
1. *Definitions.* Being joined is an equivalence relation. Joined privates reach the same hubs. A private that reaches every hub in X shows that its gadget spans X.
2. *Outside components.* An edge, or a part of another gadget, joins its ends. So whatever the outside component of one end touches, the component of the other end touches too.
3. *The thirteen facts*, for every gadget, every renumbering and both orders of the layers.
4. *Cuts.* Parts of different gadgets are disjoint. So a layer still contains, as a minor, the graph on the hubs with each named part contracted to a vertex, and a nonplanar one cannot occur. Two named parts of the *same* gadget may turn out to be one part. So the clause also allows that: it lists "these two privates are joined", or "this private reaches this hub", as ways out.
5. *Symmetry.* The first of the edge variables is put in layer 2, exchanging the layers if necessary.

All these formulas are unsatisfiable:

| Graph | Hub triangles of the gadgets used | Vertices, edges | Clauses | Cuts |
| --- | --- | --- | --- | --- |
| three gadgets alone (the theorem) | 012, three times | 24, 120 | 2,004 | 1 |
| 1455 | 024, three times | 24, 127 | 2,200 | 1 |
| 1456 | 012, three times | 24, 123 | 2,088 | 1 |
| 1457 | 125, 124, 135, 134 | 33, 174 | 6,603 | 11 |
| 1458 | 018, 128, 238, 038 | 33, 174 | 6,659 | 39 |
| 0665 | {0, 45, 46} twice, {15, 45, 46} twice | 32, 171 | 5,443 | 55 |
| 1459 | 048, 059, {0, 6, 10}, 358, 369 | 43, 222 | 14,632 | 463 |

- Each graph is refuted on an induced subgraph of 24 to 43 vertices.
- `hubs.py check` rebuilds every formula from [evidence/hub-triangles/](evidence/hub-triangles/). It tests every Kuratowski row and every cut with NetworkX, lets CaDiCaL write a proof, and has drat-trim check it. It takes about 30 seconds and depends on nothing in the search ([hub_search.py](hub_search.py)) that found the rows.
- The solver-verdict ledger still says UNKNOWN for these graphs, because it is rebuilt from the owner's queue.

**Controls** ([hub_controls.py](hub_controls.py)).
- *Planted splits.* Random splits of the gadget ([gadget-splits.txt](gadget-splits.txt)) were glued along shared hubs, with random extra edges, into 267 biplanar graphs of two to five gadgets (and 507 more with earlier drafts of the code). The search refuted none of them, and every clause it used or learned held for the planted split.
- *Each condition is needed.* Dropping any one of the 35 conditions in the table leaves a set that some split of W meets. The script finds such a split and checks it.
- *Damaged cuts.* With one item deleted from a cut, the checker refused 8,224 damaged cuts and accepted 21. In those 21 the lost edge was a spare one, so what is left is still a valid cut.
- *A withdrawn version.* The first version of this search left out the ways out in clause type 4, and refuted sets of gadgets wrongly. Runs with different seeds disagreed, which showed the fault. None of its results is used here.

**What it means for new designs.** One gadget is a cheap way to force colours: in a nine-colouring some hub has the colour of the private opposite it. These results limit how many can share hubs. At most two fit on one triangle, and the four designs above show that some patterns of overlapping triangles fail as well. The facts are not complete. Most small sets of gadgets from these graphs survive them, which leaves open whether those sets are biplanar.

<a id="0901-is-not-biplanar"></a>
## 0901 is not biplanar

*22 December 2026. An exhaustive enumeration, run with two programs. There is no DRAT proof.*

Vertices 0–11 of 0901 induce K₃ ∨ C₄ ∨ C₅, which has 12 vertices and 59 edges. **K₃ ∨ C₄ ∨ C₅ is not biplanar**, so neither is 0901.

*The reduction.* Two planar layers on 12 vertices hold at most 30 edges each. So in a split one layer would be a triangulation D with 30 edges, and the other would have the remaining 29. K₃ ∨ C₄ ∨ C₅ is K₁₂ without a five-cycle and two further edges, all disjoint. So the second layer would be the complement of D without such a set of seven edges.

*The enumeration.*
- [centre_0901.cpp](centre_0901.cpp) lists the 7,595 triangulations on 12 vertices by edge flips. For each one it tries every five-cycle and pair of edges in the complement, 62,798,481 planarity tests in all. It skips only choices that leave a vertex with fewer than two edges, because no planar graph with 12 vertices and 29 edges has one. The second layer is never planar.
- [centre_0901.py](centre_0901.py) uses a different method for the second step. It checks that the list holds 7,595 pairwise non-isomorphic triangulations, which is the known number. For each one a SAT solver chooses the seven edges, and Kuratowski cuts reject the choice. NetworkX checks every cut, 1,078,167 in all. No choice survives for any triangulation.
- *Positive control.* If one more edge may be dropped, the same program finds a planar second layer for 11 of 102 sampled triangulations. So K₃ ∨ C₄ ∨ C₅ minus some edge is biplanar, and the method can find splits.
- *No DRAT proof.* Direct attempts to refute the 12-vertex graph with Kuratowski cuts alone gave no verdict (129,140 cuts in 90 minutes for the longest).

## What they have in common

All eight candidates that remained on 17 December have:
- minimum degree 9;
- clique number 7;
- a few hub vertices of very high degree.

For example, 0901 has a vertex adjacent to all 93 others, 1456 has three vertices of degree 44 out of 52, and 0665 two of degree 40 out of 47.

The bipartite budget is a second exact test. A planar bipartite graph on s ≥ 3 vertices has at most 2s − 4 edges, so in a biplanar graph the edges between disjoint sets A and B number at most 4(|A| + |B|) − 8. A local search finds nothing close for any of the eight. The best bipartite subgraphs are K₅,₅ and K₆,₆, with slack 7 and 4. The hubs do not share enough neighbours for this test to bite.

## Solver runs

**Effort so far.** The ledger's budget column lags the queue's attempt folders. The attempt folders show:
- about 11 hours each on 0665, 0890 and 0901, including one 8-hour run each;
- about 40 minutes each on 1456–1459;
- one minute on 1455.

None ended with a verdict.

**New this pass (17 Dec 2026)**, all with `tools/earth_moon_solver.py check`. The first runs below used the NetworkX fallback, because the native planarity library was not built in this checkout; see the next section.

| Run | Result |
| --- | --- |
| 1455-55-305, colouring first, then 30 minutes of split search | **Not 9-colourable: DRAT proof verified by drat-trim** and replayed from the archive [evidence/1455-55-305-non9.tar.gz](evidence/1455-55-305-non9.tar.gz). Split search UNKNOWN; the best partial split leaves 12 edges unplaced. |
| 0890's tight 28-vertex subgraph, 30 minutes | UNKNOWN; the best partial split leaves 3 edges unplaced. A refutation would have refuted 0890. |

So **all eight remaining candidates now have verified proofs that they need ten colours**, and a split of any one would prove χ₂ ≥ 10.

**Native-speed runs.** `tools/native/build.bat` had not been run since the 16 Dec clean-up, so the solver was using NetworkX for planarity. Rebuilt, all 46 solver tests pass, and the effect is large: F30-K2-minus-0-7 from [m1-below-19](../m1-below-19/) took 1,396 s on the fallback and 4.2 s natively, with a verified proof. With the library built, all eight candidates and 0890's tight subgraph each had 30 minutes ([native-runs.json](native-runs.json)):

| Graph | Kuratowski cuts | Best partial split (edges left over) | Verdict |
| --- | --- | --- | --- |
| 0665-47-268 | 198,984 | 11 | UNKNOWN |
| 0890-91-522 | 184,190 | 25 | UNKNOWN |
| 0890's tight subgraph (28 vertices) | 2,244 | 4 | UNKNOWN |
| 0901-94-545 | 190,894 | 54 | UNKNOWN |
| 1455-55-305 | 200,024 | 11 | UNKNOWN |
| 1456-52-299 | 204,410 | 16 | UNKNOWN |
| 1457-55-312 | 207,524 | 11 | UNKNOWN |
| 1458-95-538 | 168,796 | 28 | UNKNOWN |
| 1459-103-591 | 164,700 | 46 | UNKNOWN |

The resistance is real, not an artefact of the slow fallback.

## Why these resist the solver

The solver refutes K₈-based graphs quickly with its K₉-contraction and K₉-merge cuts ([SOLVER_ARCHITECTURE.md §4](../../../tools/SOLVER_ARCHITECTURE.md)). Both lemmas start from a K₈ inside the graph. For example, each of the three 14-vertex window graphs in [m1-below-19](../m1-below-19/) fell in under a second, on 72 contraction cuts and no Kuratowski cuts at all. The eight candidates are K₈-free, so the solver has only Kuratowski cuts and its static rules. The [corpus profile](../corpus-profile/profile.jsonl) shows the effect. Of its 1,094 refuted graphs, 1,091 contain K₈; only three K₈-free graphs were ever refuted. The nine K₈-free graphs still UNKNOWN are exactly this list.

The repository has a lemma of the same kind that starts from a K₇: the two-branch contraction lemma ([CLM-0097](../../../catalogue/CLAIMS.md), proof in [S026_TWO_BRANCH_LEMMA.md](../../../research/S026_TWO_BRANCH_LEMMA.md)). Take a K₇ Q and disjoint sets R and S outside it that are connected in one layer. Contract R and S in that layer, and keep only representatives r and s in the other. If the two minors together join r and s to all of Q and to each other, their union contains K₉, which is impossible. The lemma closed C₅ blow-up classes in S026–S027, but it was never applied to these candidates. Every one of them has 48–104 K₇s, and with branch sets of size 2–3 there are 84,000–500,000 branch pairs per graph.

**First test (17 Dec 2026).** The two-branch lemma with branch sets of size 2–3 ran on two candidates: 1455, the least tested, and 1456, the nearest to the edge budget. The tool was [tools/s027_two_branch.py](../../../tools/s027_two_branch.py), with 25 minutes of search each. It does its own planarity testing in Python and does not use the native library.

| Graph | Two-branch clauses | Kuratowski cuts learned | Verdict |
| --- | --- | --- | --- |
| 1455-55-305 | 1,503,456 | 53,071 | UNKNOWN |
| 1456-52-299 | 1,660,176 | 92,459 | UNKNOWN |

Neither run refuted its graph or found a split. The lemma does not decide these graphs quickly at this branch size. Branch sets of size 4 multiply the clause count again, and S028 measured that as infeasible even at 28 vertices. The learned cuts are saved as resumable checkpoints in the gitignored `artifacts/tmp/route-h/`; the tool's fifth argument seeds a new run from one.

## Two more tests that did not bite

**Satellite capacity (summed form).** [lower-bound/SATELLITE_CAPACITY.md](../../../lower-bound/SATELLITE_CAPACITY.md) bounds the deficit from below by 2k minus the board's face count, where k is the number of components left when a board B is removed. It refuted the K₈-free graph 1017-564-3371. [board_search.py](board_search.py) hill-climbs over boards and keeps exactly the components that raise the score, as the note allows. The repository checker's own `ledger` recomputes every score. Two minutes per graph found no certificate. The best scores were −1 for 1456 and −2 to −6 for the rest, where any positive score would be a certificate. Removing a few vertices never leaves the many small pieces the bound needs.

**A lazy K₇ two-branch search.** [k7_branch.py](k7_branch.py) learns two-branch cuts from each solver model, with no cap on branch size. It uses the same-layer case of CLM-0097 and a cross-layer variant written for this pass. In the variant, R is contracted in one layer and S in the other, and each layer keeps only the other set's representative; the docstring gives the proof. [k7_controls.py](k7_controls.py) plants a split of a graph containing K₈ and checks every learned clause against it and its layer swap. Across four runs on three seeds, with more than 140,000 two-branch cuts in total, none excluded the planted split. As a solver it is weak. On 1272-37-210, a K₈-free graph the repository solver refutes in 3.7 seconds, it timed out after 300 seconds with or without the two-branch cuts. The repository solver wins there through its full-layers and twin-order rules, which apply to tight sets.

That is the pattern behind the only two K₈-free graphs the solver has refuted, 1272-37-210 and 1400-73-426: both are tight, with exactly 6n − 12 edges. The eight candidates are not tight, and only one of them, 0890, even contains a tight subgraph.

<a id="three-branch-sets"></a>
**Three branch sets (22 December 2026).** K₁₀ minus a triangle is not biplanar (CLM-0157), and that gives a second K₇ rule. Take a K₇ Q and three pairs of sets (Xⱼ, Yⱼ) outside Q. The three Xⱼ are disjoint and each is connected in layer 1; the three Yⱼ are disjoint and each is connected in layer 2. Suppose every vertex of Q has, for each j, a layer-1 neighbour in Xⱼ or a layer-2 neighbour in Yⱼ. Contracting the sets then gives two planar graphs that cover K₇ joined to three independent vertices, which is impossible. Unlike the two-branch rule, this one does not need the sets to be joined to each other. [k7_branch.py](k7_branch.py) now learns these cuts from each model and checks each one again before using it. Its docstring has the exact statement and the proof, which is unreviewed.
- *Controls.* `k7_controls.py` found no three-branch cut that excludes its planted split: 14,771 cuts in four runs that used this rule alone, and 1,129 in a run with all the rules.
- *Results.* The rule is sound but weak here. It decided none of the seven graphs in ten minutes each, with the two-branch cuts on as well:

| Graph | Models tried | Kuratowski cuts | Two-branch cuts | Three-branch cuts | Verdict |
| --- | --- | --- | --- | --- | --- |
| 0665 | 2,865 | 11,456 | 91,648 | 14,011 | UNKNOWN |
| 0901 | 937 | 3,744 | 29,952 | 6,373 | UNKNOWN |
| 1455 | 1,860 | 7,436 | 59,488 | 9,057 | UNKNOWN |
| 1456 | 2,096 | 8,380 | 67,040 | 7,351 | UNKNOWN |
| 1457 | 1,586 | 6,340 | 50,720 | 15,560 | UNKNOWN |
| 1458 | 520 | 2,076 | 16,608 | 9,509 | UNKNOWN |
| 1459 | 457 | 1,824 | 14,592 | 10,401 | UNKNOWN |

The hub-triangle rules and the enumeration above decided the seven instead.

## What this leaves

- **Route H is closed.** None of the nine graphs is biplanar, so none of them can prove χ₂ ≥ 10.
- Counting edges excluded 1412, and a cut inside a tight subgraph excluded 0890. The other seven needed rules about small pieces of the graph: the hub-triangle rules for six, and an enumeration of the 12-vertex centre for 0901.
- General search decided none of those seven: 30 minutes each at native speed, two-branch cuts of size up to 3 on two of them, and ten minutes each with lazy two-branch and three-branch cuts.
- The hub-triangle rules apply to any graph made of these gadgets, so they can reject a similar design before a long run. `hub_search.py scan` tries every small set of its gadgets.
- Any new K₈-free candidate has to come from another design. Every one of these nine failed on a piece of at most 43 vertices, so testing small induced pieces first is cheap.

## Replay

```
python validation/lower-bound/route-h/budget_scan.py OUT.json validation/lower-bound/route-h/graphs/*.json
python validation/lower-bound/route-h/bipartite_scan.py validation/lower-bound/route-h/graphs/*.json
python validation/lower-bound/route-h/board_search.py 120 validation/lower-bound/route-h/graphs/*.json
python validation/lower-bound/route-h/k7_controls.py 22 2 60
python validation/lower-bound/route-h/k7_controls.py 20 4 40 --no-branch
python validation/lower-bound/route-h/k7_branch.py validation/lower-bound/route-h/graphs/0665-47-268.json 600
python validation/lower-bound/route-h/tight_separators.py
python validation/lower-bound/route-h/tight_separators.py control 60
python validation/lower-bound/route-h/review_clm0155.py 11
python validation/lower-bound/route-h/hubs.py check validation/lower-bound/route-h/evidence/hub-triangles
python validation/lower-bound/route-h/hub_controls.py planted validation/lower-bound/route-h/evidence/hub-triangles 45 31
python validation/lower-bound/route-h/hub_controls.py sharp validation/lower-bound/route-h/evidence/hub-triangles
python validation/lower-bound/route-h/hub_controls.py damaged validation/lower-bound/route-h/evidence/hub-triangles
g++ -O3 -march=native -std=c++17 -I tools/native -o TMP/centre_0901 validation/lower-bound/route-h/centre_0901.cpp
TMP/centre_0901 0 1
TMP/centre_0901 list | python validation/lower-bound/route-h/centre_0901.py
python tools/earth_moon_solver.py verify validation/lower-bound/route-h/evidence/0890-tight-separator/0890-91-522 --input validation/lower-bound/route-h/graphs/0890-91-522.json --drat-trim DRAT_TRIM
tar xzf validation/lower-bound/route-h/evidence/1455-55-305-non9.tar.gz -C TMP
python tools/earth_moon_solver.py verify TMP/1455-55-305-non9 --input validation/lower-bound/route-h/graphs/1455-55-305.json --drat-trim DRAT_TRIM
```

The budget scan takes about two minutes on 12 processes. The 0901 programs take about 5 and 30 minutes on one core; `PART PARTS` splits the work (`TMP/centre_0901 0 4`, and `centre_0901.py 0 4` for the second). The verify step checks the CNF against the graph and runs drat-trim, which takes seconds.
