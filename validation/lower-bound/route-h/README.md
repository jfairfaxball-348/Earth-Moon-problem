# Route H: the open K₈-free candidates

The proof map's route H ([PROOF_MAP.md §5](../../../lower-bound/PROOF_MAP.md#5-routes-that-remain)) lists nine graphs from the queue. Each is K₈-free and within the edge budget 6n − 12, and none has a split or a refutation in the solver ledger. When the list was made, all but 1455 had verified proofs that they cannot be nine-coloured. This pass adds 1455's proof and shows that 1412 is not biplanar, so eight candidates remain, and a split of any one would prove χ₂ ≥ 10.

[graphs/](graphs/) holds the nine graphs exactly as the queue ran them. [budget_scan.py](budget_scan.py) checks each against its row in the [solver-verdict ledger](../solver-verdicts/verdicts.jsonl) by labelled SHA-256 before using it.

## The Euler budget, exactly

Every subgraph S of a biplanar graph with |S| ≥ 3 has at most 6|S| − 12 edges. [budget_scan.py](budget_scan.py) finds the exact minimum of the slack 6|S| − 12 − e(S) over all such S, by one minimum cut per pair of non-adjacent vertices. The script's docstring gives the argument.

| Graph | n | m | Slack of the whole graph | Least slack over subgraphs | Tight subgraphs (slack 0) |
| --- | --- | --- | --- | --- | --- |
| 0665-47-268 | 47 | 268 | 2 | ≥ 0 | none |
| 0890-91-522 | 91 | 522 | 12 | 0 | one maximal one, on 28 vertices with 156 edges |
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
- **0890's tight subgraph** would have to split into two edge-disjoint triangulations of 28 vertices if 0890 were biplanar. It is tested below.

## What they have in common

All eight remaining candidates have:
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

**New this pass (17 Dec 2026)**, all with `tools/earth_moon_solver.py check`:

| Run | Result |
| --- | --- |
| 1455-55-305, colouring first, then 30 minutes of split search | **Not 9-colourable: DRAT proof verified by drat-trim** and replayed from the archive [evidence/1455-55-305-non9.tar.gz](evidence/1455-55-305-non9.tar.gz). Split search UNKNOWN; the best partial split leaves 12 edges unplaced. |
| 0890's tight 28-vertex subgraph, 30 minutes | UNKNOWN; the best partial split leaves 3 edges unplaced. A refutation would have refuted 0890. |

So **all eight remaining candidates now have verified proofs that they need ten colours**, and a split of any one would prove χ₂ ≥ 10.

## Why these resist the solver

The solver refutes K₈-based graphs quickly with its K₉-contraction and K₉-merge cuts ([SOLVER_ARCHITECTURE.md §4](../../../tools/SOLVER_ARCHITECTURE.md)). Both lemmas start from a K₈ inside the graph. For example, each of the three 14-vertex window graphs in [m1-below-19](../m1-below-19/) fell in under a second, on 72 contraction cuts and no Kuratowski cuts at all. The eight candidates are K₈-free, so the solver has only Kuratowski cuts and its static rules. The [corpus profile](../corpus-profile/profile.jsonl) shows the effect. Of its 1,094 refuted graphs, 1,091 contain K₈; only three K₈-free graphs were ever refuted. The nine K₈-free graphs still UNKNOWN are exactly this list.

The repository has a lemma of the same kind that starts from a K₇: the two-branch contraction lemma ([CLM-0097](../../../catalogue/CLAIMS.md), proof in [S026_TWO_BRANCH_LEMMA.md](../../../research/S026_TWO_BRANCH_LEMMA.md)). Take a K₇ Q and disjoint sets R and S outside it that are connected in one layer. Contract R and S in that layer, and keep only representatives r and s in the other. If the two minors together join r and s to all of Q and to each other, their union contains K₉, which is impossible. The lemma closed C₅ blow-up classes in S026–S027, but it was never applied to these candidates. Every one of them has 48–104 K₇s, and with branch sets of size 2–3 there are 84,000–500,000 branch pairs per graph.

**First test (17 Dec 2026).** The two-branch lemma with branch sets of size 2–3 ran on two candidates: 1455, the least tested, and 1456, the nearest to the edge budget. The tool was [tools/s027_two_branch.py](../../../tools/s027_two_branch.py), with 25 minutes of search each.

| Graph | Two-branch clauses | Kuratowski cuts learned | Verdict |
| --- | --- | --- | --- |
| 1455-55-305 | 1,503,456 | 53,071 | UNKNOWN |
| 1456-52-299 | 1,660,176 | 92,459 | UNKNOWN |

Neither run refuted its graph or found a split. The lemma does not decide these graphs quickly at this branch size. Branch sets of size 4 multiply the clause count again, and S028 measured that as infeasible even at 28 vertices. The learned cuts are saved as resumable checkpoints in the gitignored `artifacts/tmp/route-h/`; the tool's fifth argument seeds a new run from one.

## What this leaves

- Route H is now eight graphs. Each has a verified proof that it needs ten colours, and none has a split or a refutation.
- Counting arguments are exhausted: the Euler budget exactly, and the bipartite budget by local search.
- Refuting them needs either much longer runs or a K₇-based lemma stronger than two-branch at size 3. Splitting any one of them would prove χ₂ ≥ 10.

## Replay

```
python validation/lower-bound/route-h/budget_scan.py OUT.json validation/lower-bound/route-h/graphs/*.json
python validation/lower-bound/route-h/bipartite_scan.py validation/lower-bound/route-h/graphs/*.json
tar xzf validation/lower-bound/route-h/evidence/1455-55-305-non9.tar.gz -C TMP
python tools/earth_moon_solver.py verify TMP/1455-55-305-non9 --input validation/lower-bound/route-h/graphs/1455-55-305.json --drat-trim DRAT_TRIM
```

The budget scan takes about two minutes on 12 processes. The verify step checks the CNF against the graph and runs drat-trim, which takes seconds.
