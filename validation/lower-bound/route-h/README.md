# Route H: the open K₈-free candidates

The proof map's route H ([PROOF_MAP.md §5](../../../lower-bound/PROOF_MAP.md#5-routes-that-remain)) lists nine graphs from the queue. Each is K₈-free and within the edge budget 6n − 12, and none has a split or a refutation in the solver ledger. When the list was made, all but 1455 had verified proofs that they cannot be nine-coloured. This pass adds 1455's proof and shows that 1412 is not biplanar. On 21 December 2026 a small cut showed that [0890 is not biplanar](#0890-is-not-biplanar) either. **Seven candidates remain**, and a split of any one would prove χ₂ ≥ 10. The sections dated 17 December still count 0890 among the candidates.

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

## What this leaves

- Route H is now seven graphs: 0665, 0901, 1455, 1456, 1457, 1458 and 1459. Each has a verified proof that it needs ten colours, and none has a split or a refutation.
- Counting arguments are exhausted: the Euler budget exactly, and the bipartite budget and satellite capacity by local search.
- All seven survived 30 minutes each at native speed.
- 0890 fell to a cut inside its tight subgraph. None of the seven has a tight subgraph, so the same rule does not apply to them.
- Refuting them needs much longer runs, or a new structural rule that works without a K₈ and without tightness. The two-branch lemma, statically up to size 3 and lazily without a cap, did not decide them. Splitting any one of them would prove χ₂ ≥ 10.

## Replay

```
python validation/lower-bound/route-h/budget_scan.py OUT.json validation/lower-bound/route-h/graphs/*.json
python validation/lower-bound/route-h/bipartite_scan.py validation/lower-bound/route-h/graphs/*.json
python validation/lower-bound/route-h/board_search.py 120 validation/lower-bound/route-h/graphs/*.json
python validation/lower-bound/route-h/k7_controls.py 22 2 60
python validation/lower-bound/route-h/tight_separators.py
python validation/lower-bound/route-h/tight_separators.py control 60
python validation/lower-bound/route-h/review_clm0155.py 11
python tools/earth_moon_solver.py verify validation/lower-bound/route-h/evidence/0890-tight-separator/0890-91-522 --input validation/lower-bound/route-h/graphs/0890-91-522.json --drat-trim DRAT_TRIM
tar xzf validation/lower-bound/route-h/evidence/1455-55-305-non9.tar.gz -C TMP
python tools/earth_moon_solver.py verify TMP/1455-55-305-non9 --input validation/lower-bound/route-h/graphs/1455-55-305.json --drat-trim DRAT_TRIM
```

The budget scan takes about two minutes on 12 processes. The verify step checks the CNF against the graph and runs drat-trim, which takes seconds.
