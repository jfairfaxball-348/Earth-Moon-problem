# Earth–Moon solver and discovery engine: architecture as implemented

This describes the two offline engines for the lower bound, as they stand on 15 December 2026. It is written for a reviewer, human or AI, who has not seen the code.

- **The queue solver** (engine `k9-merge-v2`, repository revision `cbf6665f`, sections 1–10) checks the candidate graphs that the agents commit. Its usage guide is [EARTH_MOON_SOLVER.md](EARTH_MOON_SOLVER.md), and its verdicts are published in [validation/lower-bound/solver-verdicts](../validation/lower-bound/solver-verdicts/README.md).
- **The discovery engine** (`discovery-v1`, section 11) generates its own candidates as unions of two sphere triangulations and pushes them towards needing more colours. Its usage guide is [EARTH_MOON_DISCOVERY.md](EARTH_MOON_DISCOVERY.md).

The two share the evidence code and nothing else. Every section separates what is **implemented** from what is not.

## 1. What the solver is for

A ten-colour lower bound needs a graph that is biplanar (its edges split into two planar layers on the same vertices) and has no proper nine-colouring. The solver takes a labelled graph and tries to settle both questions with evidence that a third party can check:

- a proper colouring with at most nine colours rules the graph out;
- a DRAT-checked refutation of every nine-colouring shows that it needs ten;
- two layers, each with a checked planar rotation system, show that it is biplanar;
- a DRAT-checked refutation of every planar split, a literal K9, or an Euler edge count shows that it is not biplanar.

**It does not construct candidates.** The agents design graphs in their own directories. The solver collects every labelled graph committed to the repository and checks it. See section 3.

## 2. Pipeline

```
repository records ──► intake (earth_moon_inventory.py) ──► queue (earth_moon_queue.py build / refresh)
                                                               │
                       geometric pre-screen (prescreen.py) ────┤ marks entries `settled`
                                                               ▼
                       core stripping (earth_moon_cores.py) ──► rounds runner (earth_moon_queue.py run --rounds)
                                                               │  one child process per search
                                                               ▼
                                         per-graph search (earth_moon_solver.py _solve)
                                         colouring ─► split search (CEGAR + annealing)
                                                               │
                                                               ▼
                                         replay of evidence files (earth_moon_certificate.replay)
                                                               │
                                                               ▼
                       ledger (ledger.py), common cores, weekly summary ──► validation/lower-bound/solver-verdicts
```

### 2.1 Intake

[earth_moon_inventory.py](earth_moon_inventory.py), `coverage()`:

- **Sources:** it scans tracked JSON, JSON Lines, `.b64` and `.b85` files, and gzip packets inlined in Markdown code fences (base64 starting `H4sI`, base85 starting `ABzY8`). Records of up to 24 MiB are read.
- **Fields:** graphs are found under the keys `target_edges`, `full_edges`, `exact_edges`, `edges`, `E`, `graph` and `target`. Colourings come from about twenty key names (`word10`, `coloring`, and so on).
- **Reconstructions:** a few documented graphs are rebuilt by code. These are Agent C's three overlap repairs in `documented_repairs()`, and blow-ups via `blowup_graph.py`.
- **Filters:** a graph leaves the intake if any of these hold:
  - it is in the archived 271-graph closure;
  - it has a geometric proof in one of the `PROOF_ARCHIVES`, and that proof is replayed;
  - it is one of the owner-approved assemblies in `structural.json`;
  - any record field holds a proper colouring of it with at most nine colours;
  - `quick_screen` finds an Euler count over 6n − 12 (on the graph or its 7-core), a literal K9, a literal K7 with three common neighbours, or a DSATUR colouring with nine colours or fewer.
- **Duplicates:** graphs are bucketed by Weisfeiler–Lehman hash. Two graphs merge only after an exact isomorphism check (`earth_moon_cores.isomorphism`).
- **Audit:** `inventory-audit.json` records every exclusion, and every file that was unreadable or too large.

### 2.2 Queue

[earth_moon_queue.py](earth_moon_queue.py) keeps the queue in a directory, which on the solver laptop is `artifacts/tmp/earth-moon-queue` (gitignored). Its commands are:

| Command | Effect |
| --- | --- |
| `build DIR` | Runs the intake, snapshots each graph to `inputs/` with its SHA-256, and writes `queue.json`. |
| `refresh DIR` | Adds newly found graphs and records new sources for known ones. Marks an entry `settled` when a repository proof now closes it, and passes finished ladder results to their targets. |
| `strip DIR` | Strips and groups cores (section 2.4). |
| `run DIR --rounds` | Runs rounds with growing budgets (section 7). |
| `ladder DIR SOURCE` | Runs a folder of nested subgraphs of one target, smallest first. It stops at the first refutation whose proof replays. |
| `status DIR`, `stop DIR` | Prints counts, or creates the `STOP` file. |

Each entry records an id (`NNNN-n-m`), the input path and hash, its sources, `documented_open`, `has_ten_colouring`, `seed_edges` and, if closed by a repository proof, `settled`.

### 2.3 Geometric pre-screen

[prescreen.py](../validation/lower-bound/solver-verdicts/prescreen.py) `find` runs on every unsettled entry during the daily update. It tries four repository finders in turn: satellite capacity (Agent B, [SATELLITE_CAPACITY.md](../lower-bound/SATELLITE_CAPACITY.md)), `find_link.py`, `find_contacts.py`, and the forced-pair screen. A proof is kept only if the matching checker accepts it on the labelled graph. The proofs are stored in `prescreen.jsonl.gz`, and the next refresh marks those entries `settled`.

Agent B has since added three manual commands to the same file: `degree-nine`, `independent-nine` and `dock`. They are not called by `find` or by the daily update.

### 2.4 Core stripping and sharing

[earth_moon_cores.py](earth_moon_cores.py) applies only to graphs that have already survived a search.

1. **`reduce`:** exactly, with no solver, it drops vertices that cannot matter to nine-colouring. That covers vertices with fewer than nine neighbours, and vertices all of whose neighbours also adjoin some other vertex, which can copy that vertex's colour.
2. **`strip`:** within 60 seconds, it deletes vertices and then edges while the remainder still has no nine-colouring. It uses Glucose queries limited to about one second at first. A colouring with one clash certifies more edges as essential through `_spread`. The result is a heuristic choice of what to search, not evidence.
3. **Grouping:** graphs whose cores are isomorphic share one search. If the core is refuted, each member settles only through a vertex map checked by `check_embedding`. If the core turns out nine-colourable, it is rejected and its members are searched whole again.

### 2.5 Per-graph search

`earth_moon_solver.py check` calls `run_worker`, which starts `earth_moon_solver.py _solve DIR SPLIT_FIRST BUDGET` as a child process. The parent kills the process tree at the deadline or on `STOP`. The child runs `worker()`:

1. **Density:** if a component has more than 6|C| − 12 edges, the verdict is NOT_BIPLANAR.
2. **Earlier layers:** an earlier `layers.json` is replayed. A supplied split is tried as given.
3. **Order:** if `split_first` is set, the split search (step 6) runs first. That happens for an uncapped run, or for a documented open target with a ten-colouring. Otherwise colouring comes first.
4. **Nine colours:** DSATUR colouring, or a supplied colouring if it uses fewer colours. Nine or fewer gives NINE_COLOURABLE. Otherwise a retained `non9.drat` from an earlier attempt is reused, or a SAT search for nine colours runs (section 4.1).
5. **Ten colours:** the DSATUR colouring if it uses exactly ten, otherwise a SAT search for ten.
6. **Split search:** `search_split` (section 4.2).

### 2.6 Replay and verdict

`earth_moon_certificate.replay(DIR)` derives the verdict from the evidence files alone and never reads `result.json`. It:

- rechecks the colouring;
- rechecks the layers and their rotations (Euler characteristic per component of each layer);
- regenerates every CNF from the graph and compares hashes;
- validates every obstruction row against the graph;
- runs drat-trim on each trace;
- follows `core.json` to a core's own evidence.

Contradictory evidence, such as a split together with a refutation, raises an error. The verdicts are:

| Verdict | Needs |
| --- | --- |
| `EXACT_TEN_BIPLANAR` | Split, 10-colouring and verified non-9 proof. `witness.json` is written. |
| `BIPLANAR_AT_LEAST_TEN` / `_ELEVEN` | Split and a verified non-9 or non-10 proof. |
| `NINE_COLOURABLE` | Proper colouring with at most 9 colours. |
| `NOT_BIPLANAR` | Verified partition refutation, K9, density, or a refuted core. |
| `UNKNOWN` | Anything else, including timeouts and rejected proofs. |

The queue stops and writes `LOWER-BOUND-EVIDENCE.json` on any of the first three.

### 2.7 Ledger and published outputs

[ledger.py](../validation/lower-bound/solver-verdicts/ledger.py) checks every verdict again from the evidence files. It writes `verdicts.jsonl`, `README.md` counts, and `evidence/*.tar.gz` for refutations under 20 MB; larger ones are recorded by hash.

- **Replays:** each runs with a time limit, 45 seconds in the daily update. A replay that hits the limit rests on the run's own drat-trim replay of the same files, matched by hash.
- **Cores:** `core_vertices` come from drat-trim's unsatisfiable core, mapped back to vertices through the support of each clause.
- **Geometric closures:** a graph closed only by a geometric proof is UNKNOWN in the ledger, with `structural_exclusion` naming the proof. The owner's two exceptions, the `structural.json` assemblies and satellite capacity, count as NOT-BIPLANAR with evidence type `structural`.
- **Summaries:** `common_cores.py` groups refuted cores of at most 20 vertices by isomorphism into `common-cores.json`, and `weekly.py` summarises the week.

## 3. How candidates are generated and changed

**Implemented in the solver:**

- **Harvesting:** committed graphs are collected as described in section 2.1, including the documented reconstructions.
- **Deletion:** core stripping removes vertices and edges, keeping only graphs that still need ten colours. It never adds anything.
- **Ladders:** agents supply nested subgraphs, and the solver runs them in order of size. It does not make the subgraphs.
- **Merging:** isomorphic graphs and isomorphic cores are merged.

**Not implemented in the queue solver:** it generates no new candidate graphs, does no mutation or local search over graphs, and keeps no population. Construction is the agents' work, and, since 15 December, the discovery engine's (section 11), which never adds to the queue. On 14 December the owner declined a proposed screen that would test new designs against `common-cores.json`. A trial on 100 open graphs had found none of the published patterns, though about a quarter of the checks ran out of time.

**Local, unpublished helpers** in the queue folder are read-only scans that inform people, not the search. `droppable_edges.py` lists single edges whose removal keeps ten colours needed; it is an unproved SAT scan. `near_misses.py` lists the best partial split per graph.

## 4. How the colour bound and biplanarity are established

### 4.1 Colouring

`evidence.colour_formula(n, edges, k)` works as follows.

- **Peeling:** it removes vertices of degree below k repeatedly. A colouring of the remaining core extends greedily, in reverse peel order.
- **Encoding:** a one-hot encoding per core vertex, with pairwise at-most-one constraints and an edge-conflict clause per colour.
- **Symmetry breaking:** a clique is grown greedily from the 32 highest-degree starts, and its vertices get colours 0, 1, … as unit clauses. This is valid because the palette can be permuted.

**Glucose 4** in PySAT, with proof logging, solves the formula. If it is UNSAT, the CNF and ASCII DRAT trace are saved as `non9.cnf/.drat` (or `non10`). If it is SAT, the model is converted to a colouring and checked.

### 4.2 Split search

`search_split` assigns one variable per edge: true means layer 1. It works through these steps:

1. **`clique_scan`:** the maximal cliques of the 7-core, up to 200,000 of them. A K9 ends the search with NOT_BIPLANAR. Otherwise every K8 is listed; without a K9, every K8 is a maximal clique, so the list is complete.
2. **Static rules:**
   - The unit clause `-1` puts the first edge in layer 2, because the layers can be swapped.
   - Euler bounds: at most 3|C| − 6 edges of each connected component in each layer, as sequential-counter cardinality constraints. These are left out (`no_edge_counts`) when n > 40, where they cost more than they prune.
   - **Twin order:** consecutive members of each class of twins get lexicographic symmetry breaking.
   - **Full layers:** up to six vertex sets S with exactly 6|S| − 12 edges inside. Both layers then triangulate S, so every inside edge lies in two triangles of its own layer and every vertex of S has an edge in each layer.
   - **Tight separator:** if such a set S has a cut of at most four vertices, one row for that cut. The row alone refutes the graph.
   - **Single-edge K9-contraction cuts** for every K8.
3. **Resumed cuts:** cuts from `cuts-v2.jsonl` are validated again and added.
4. **Greedy split:** edges in decreasing order of degree sum, each into the emptier layer that stays planar. If every edge fits, the split is checked and saved. Otherwise it is used only as phase hints.
5. **CEGAR loop with CaDiCaL 1.5.3** (PySAT, incremental). Each model gives two layers:
   - Kuratowski subgraphs are extracted from each nonplanar layer: up to eight attempts and two cuts per layer, by deleting edges in random order while the rest stays nonplanar.
   - If both layers are planar, NetworkX confirms it and the split is saved (`EXACT_SPLIT`).
   - Otherwise the solver adds every new Kuratowski cut, up to 32 violated **K9-contraction** cuts and up to 32 violated **K9-merge** cuts.
   - Each cut becomes two clauses, one per layer orientation, and is checked by `check_cut` before it is learned. It is then appended to `cuts-v2.jsonl`.
6. **Annealing:** if the exact search has no answer after min(15 s, 20% of the budget), and n ≤ 400, annealing runs once. It gets min(900 s, 20% of the budget, the time left) and searches for a split only (section 6).
7. **Proof export:** at UNSAT, the static formula of all rules and cuts is rebuilt and solved afresh by Glucose 4, which exports the DRAT trace. Search-time learned clauses are not part of the evidence. If the fresh solve finds a model, that is treated as an internal error.

| Cut | Statement (proof in the docstring of the named function in [earth_moon_certificate.py](earth_moon_certificate.py)) |
| --- | --- |
| Kuratowski | The edges of a K5 or K3,3 subdivision in G are not all in one layer. Checked by `biplanar_cegar.is_kuratowski_subdivision`. |
| K9-contraction (`check_contraction`) | For a K8 Q, a connected set R outside it and a nonempty part R′ of R: edge sets A (connecting R and reaching the Q-vertices not adjacent to R′) and B (connecting R′) cannot lie in opposite layers. Otherwise contracting in each layer gives two planar graphs whose union contains K9, which has thickness three. |
| K9-merge (`check_merge`) | As above, but the layers may use different ninth vertices: zones of Q, with every cross-zone edge in B, each with its own A-connected set, and one B-connected set S. The A-side pieces are glued together at the merged vertex. This covers the link and fold arguments of `validation/lower-bound/2026-12-11-frontier-links`. |
| Twin order (`check_twin_order`) | For twins u < v, the layer choices on u's edges are lexicographically at most those on v's. This is compatible with the layer-swap unit. |
| Full layers (`check_full`) | See step 2. |
| Tight separator (`check_separator`) | If B ⊂ S separates a full-layers set S, each layer has a cycle with all its vertices in B. The clauses say that each layer has an edge outside every spanning forest of G[B]. |

The native helper [native/earth_moon_planar.cpp](native/earth_moon_planar.cpp) implements left-right planarity testing and Kuratowski extraction in C++, and finds the roots used by merge cuts. It is loaded through ctypes from [earth_moon_planar.py](earth_moon_planar.py). Without it, NetworkX and plain Python do the same job about 100 times more slowly. It only proposes cuts; Python validates each one.

**Trust basis for a NOT-BIPLANAR verdict:** the lemmas above, the Python structural checks, and drat-trim. The contraction lemma was used by the earlier engine. The merge, twin-order and full-layers lemmas were added on 14 December, and the tight-separator lemma on 21 December. Their proofs are short docstrings, which no other agent has reviewed yet.

### 4.3 Proof checking

drat-trim is a local Windows build in `artifacts/tmp/earth-moon-offline/drat-trim.exe`, or any build named by `--drat-trim`, `EARTH_MOON_DRAT_TRIM` or `PATH`. A proof counts if drat-trim prints `s VERIFIED` and exits with 0.

There is one exception. On a formula that already contains the empty clause, drat-trim prints `c trivial UNSAT` and `s VERIFIED` but exits with 1. That run is accepted only if the regenerated CNF really has an empty clause (`checker_accepts`). This was fixed on 15 December after it had left 18 refuted graphs as UNKNOWN. A timeout, a missing checker or a rejected trace leaves the claim UNKNOWN.

## 5. Objectives, scoring and selection

**Implemented:**

- **No global objective:** nothing scores candidates or chooses one candidate over another for its promise. Every queued graph is searched.
- **Search order:** documented open targets first, then by edge count, then by id.
- **Rounds:** budgets of 60, 300, 1,800, 7,200 and 28,800 seconds, then doubling. A round skips any graph, or core, that already had at least that budget on the current engine.
- **Annealing score:** the number of graph edges in neither triangulation, where 0 means a split. The best value is saved as `best_uncovered` in `progress.json`. It is only used by people to choose where to look. It is not evidence, and section 8 shows it does not predict biplanarity.
- **Search heuristics:**
  - the greedy split's edge order;
  - CaDiCaL phase hints taken from the more balanced of the greedy split and any supplied split;
  - random edge-deletion orders for Kuratowski extraction;
  - the smallest-first choice of full-layer sets;
  - a cap of 32 contraction and 32 merge cuts per iteration.

**Not implemented:** any learned or weighted candidate score, a priority by closeness to a split, or adaptive budgets per graph. The owner prefers to work hard on one promising graph, and that is done by hand with `run-side.py` or by putting all workers on it, not by a scoring rule.

## 6. Planar-layer-first search and edge flips

**Implemented, as split search for a fixed graph only:**

- **Annealing** ([earth_moon_anneal.py](earth_moon_anneal.py), with the `Layer` class of [s025_cover_anneal.py](s025_cover_anneal.py)) keeps two labelled sphere triangulations on the graph's vertices.
  - **Start:** each layer is seeded from the greedy split's edges and completed face by face by `triangulate`, which adds one chord per non-triangular face and prefers graph edges.
  - **Moves:** flip one edge of one triangulation.
  - **Score:** graph edges covered by neither triangulation.
  - **Cooling:** Metropolis acceptance, with the temperature falling from 1.2 to 0.08 and restarting every max(30 s, a quarter of its time).
  - **Result:** a score of 0 gives the split E(G) ∩ E(T0), with the remaining edges in layer 2, which is checked independently.
- **`place.exe`:** a C++ version with the same moves, in `artifacts/tmp/earth-moon-queue/place/` (local and gitignored, not in the repository). It is run by `run-place.py` and `scan-place.py`. Any 0 it finds is rebuilt and checked by the normal evidence code.

**Not implemented in the queue solver:** generating candidate graphs layer first. Its flips never change the graph being tested. Layer-first generation, in which the flips *are* the changes to the graph, is the discovery engine (section 11).

## 7. Persistence, checkpointing, parallelism and restarts

**Files in an attempt directory** `attempts/<id>/<NNN>/`:

| File | Contents |
| --- | --- |
| `graph.json` | The input graph. |
| `input-*.json` | Hints: supplied layers, partial layers, colouring. |
| `progress.json` | Phase and counters, written about every 15 s. |
| `cuts-v2.jsonl` | Cut log, appended and flushed each iteration. |
| `obstructions.json`, `nonbiplanar.cnf`, `nonbiplanar.drat` | Partition refutation. |
| `non9.cnf`, `non9.drat` (`non10`) | Colour refutation. |
| `coloring.json`, `layers.json` | Colouring and checked split. |
| `core.json` | Link to a refuted core, with its vertex map. |
| `result.json` | The verdict when the attempt ended. |
| `worker-error.txt` | Present only after an error. |

**Checkpointing:**

- **Cut log:** a partly written last line of `cuts-v2.jsonl` is cut off on resume, and every row is validated again. The log moves forward to each new attempt with `os.replace` rather than being copied. A new core search imports its members' cuts, translated to its labels; the shortest 50,000 are kept.
- **Carried evidence:** a verified `non9` proof is shared with later attempts as a hard link, and a found split is carried forward.
- **Old logs:** logs from earlier engines (`partition-cuts.jsonl`, `partition-checkpoint.json`) are left in place and not read.

**Parallelism:**

- **Searches:** the rounds runner uses a thread pool of `--workers` threads; the laptop runs 8 on 16 logical CPUs. Each thread drives one child-process search, and a single search is not parallel.
- **Other stages:** stripping, the pre-screen and ledger replays use process pools.

**Restart and safety:**

- **Lock:** `runner.lock` holds an operating-system lock, so a queue can have only one runner.
- **Stopping:** the `STOP` file makes the runner kill its searches within a few seconds.
- **Recovery:** `recover()` passes on core results that an interrupted run had already reached.
- **State:** `runner-state.json` and `queue-status.json` are rewritten as results land.
- **Deadlines:** they are enforced by killing the child process, because PySAT's conflict budgets are ignored on this Windows build.
- **Local operations** live in the queue folder, gitignored and not in the repository.
  - `launch-rounds.py` runs a private copy of the tools from `engine/tools`, with hashes in `SHA256SUMS`, started detached with `pythonw`. It restarts after a crash, at most three times an hour, but not after a STOP, lower-bound evidence or a finished queue.
  - `daily.py` pulls main, stops the runner, refreshes, pre-screens, syncs the engine copy, restarts the runner, runs posted ladders, rebuilds the ledger, and commits and pushes without force.
  - `checkin.py` reports health and changes.
- **Cost of a restart:** searches in progress lose their elapsed time but keep their cuts. A stopped attempt runs again in the same round.

## 8. Performance, bottlenecks and best candidates

Snapshot at 08:30 UTC on 15 December 2026, from the run log (from 11 December 09:17 UTC), the queue and the ledger.

| Measure | Value |
| --- | --- |
| Queue entries | 1,454 (19 documented open targets) |
| Entries closed by a repository geometric or structural proof | 1,048 |
| Attempts run | 3,715, using 574 worker-hours of search |
| Lower-bound evidence, splits of a non-9-colourable graph | **none** |
| Graphs still unresolved, with no repository proof either | 36, from 46 to 408 vertices |
| Ledger, 1,469 rows | SPLIT 0, NOT-BIPLANAR 1,099, NINE-COLOURABLE 22, UNKNOWN 348. Of the UNKNOWN rows, 311 are closed by a geometric proof. One more, 1412-82-441, is excluded by Euler's formula: 42 of its vertices induce 241 > 6·42 − 12 edges ([route-h](../validation/lower-bound/route-h/)). It has no K9. The owner's DRAT rule leaves it UNKNOWN. |

Search results by engine, from the run log:

| Engine | Results logged | NOT_BIPLANAR | Median time to refute | 90th percentile |
| --- | ---: | ---: | ---: | ---: |
| Earlier engines, before 14 Dec 18:50 UTC (contraction cuts, NetworkX) | 2,456 | 446 | 186 s | 1,504 s |
| `k9-merge-v2` | 910 | 454 | 28 s | 227 s |

Most "results" are UNKNOWN timeouts, which are retried in the next round. A notable result for v2: A-65-368 survived two hours on the old engine and was refuted in 295 s through its core. A repository geometric proof already excluded it, and the two now agree.

**Bottlenecks:**

- **Kuratowski extraction:** in plain Python it took about 95% of the time; the native helper removed that.
- **Large graphs:** above about 60 vertices, the CEGAR loop needs many iterations, with tens of thousands of cuts. Every open graph now has 46 vertices or more.
- **Whole-graph counters:** Euler cardinality counters on large graphs, hence `no_edge_counts` above 40 vertices.
- **Ledger replays:** large DRAT traces exceed the 45 s replay limit. 42 ledger rows rest on the run's own replay.

**Best candidates:** none has a split. Among the 36 open graphs, the fewest edges left unplaced by annealing were:

| Graph | n, m | 6n − 12 − m | Fewest unplaced edges (`place.exe`, solver anneal) |
| --- | --- | ---: | --- |
| 0666-47-265 | 47, 265 | 5 | 9, 11 |
| 0665-47-268 | 47, 268 | 2 | 11, 11 |
| 0646-46-263 | 46, 263 | 1 | –, 13 |
| 0647-46-264 | 46, 264 | 0 | –, 14 |

All four have verified non-9 proofs. These scores are weak evidence: A-65-368 reached 12 unplaced edges and was then proved not biplanar.

## 9. Languages, dependencies, entry points

- **Python 3.12** with NetworkX 3.5 (planarity, cliques, k-cores, DSATUR, Weisfeiler–Lehman hashes) and Python-SAT 1.9.dev15 (CaDiCaL 1.5.3, Glucose 4, `pysat.card` sequential counters). Offline wheels are in `artifacts/tmp/earth-moon-offline/wheels`.
- **C++:** the optional planarity library and the optional discovery library, both built by [native/build.bat](native/build.bat) with MSVC. The DLLs are gitignored. The Linux command is in the file header but has not been tested here.
- **C:** drat-trim.
- Laptop: Windows 11, 16 logical CPUs. No GitHub Actions are used, under the owner's direction of 14 December.

| Entry point | Purpose |
| --- | --- |
| `tools/earth_moon_solver.py check FILES --out DIR` | Check graphs (`--seconds`, `--proof-seconds`, `--split-first`, `--drat-trim`). |
| `tools/earth_moon_solver.py verify DIR [--input FILE]` | Replay one evidence directory. |
| `tools/earth_moon_solver.py frontier` | The four curated frontier targets. |
| `tools/earth_moon_queue.py build/refresh/strip/run/ladder/status/stop DIR` | Queue operations. |
| `validation/lower-bound/solver-verdicts/prescreen.py find QUEUE` / `verify` | Geometric pre-screen. |
| `validation/lower-bound/solver-verdicts/ledger.py QUEUE` | Rebuild the ledger. |
| `validation/lower-bound/solver-verdicts/common_cores.py`, `weekly.py` | Pattern list, weekly summary. |
| `tests/test_earth_moon_solver.py` | 46 unit and end-to-end tests. Set `EARTH_MOON_DRAT_TRIM` to run the tests that need drat-trim. |
| `tools/earth_moon_discovery.py run/bench/resume/status/stop/summary/harvest/certify HOME` | The discovery engine (section 11). |
| `tests/test_earth_moon_discovery.py` | 17 discovery-engine tests (geometry, incremental state, objectives, native agreement, certification, checkpoints, STOP). |

| Source file | Role |
| --- | --- |
| [earth_moon_solver.py](earth_moon_solver.py) | Worker, colouring, split search, cut separation, CLI. |
| [earth_moon_certificate.py](earth_moon_certificate.py) | Formats, CNF encodings, lemma checks, replay, verdicts. |
| [earth_moon_planar.py](earth_moon_planar.py), [native/earth_moon_planar.cpp](native/earth_moon_planar.cpp) | Fast Kuratowski extraction and merge roots. |
| [earth_moon_anneal.py](earth_moon_anneal.py), [s025_cover_anneal.py](s025_cover_anneal.py) | Flip annealing. |
| [earth_moon_queue.py](earth_moon_queue.py) | Queue, rounds, ladders, recovery. |
| [earth_moon_cores.py](earth_moon_cores.py) | Reduction, stripping, isomorphism, shared cores. |
| [earth_moon_inventory.py](earth_moon_inventory.py) | Intake. |
| [earth_moon_frontier.py](earth_moon_frontier.py) | Curated frontier records. |
| [biplanar_cegar.py](biplanar_cegar.py) | Kuratowski subdivision check used on replay. |
| [earth_moon_discovery.py](earth_moon_discovery.py), [native/earth_moon_discovery.cpp](native/earth_moon_discovery.cpp) | Discovery engine; native tabu colouring, DSATUR and independent-set counts. |

## 10. Known limitations and strategies that did not work

**Limitations:**

- **Unreviewed lemmas:** the merge, twin-order, full-layers and tight-separator lemmas need review by another agent (section 4.2).
- **Large graphs:** they mostly time out; all 36 open graphs have 46 to 408 vertices. No method here scales to the largest designs within a few hours.
- **Positive search:** annealing and `place.exe` have never found a split of a queue graph. A split, when it exists, may be found only by the exact search, which is slow at this size.
- **Unpublished state:** the queue folder, attempt evidence over 20 MB, the run log and the operation scripts are only on the solver laptop.
- **Geometric closures:** 1,048 entries are settled by repository proofs that the solver trusts after replaying them with their own checkers. Of those, the ledger still lists the ones without a DRAT refutation as UNKNOWN with `structural_exclusion`.
- **Platform:** the setup has been tested only on the Windows laptop.

**Tried and dropped:**

- **Rules that slowed the search:** Euler cardinality counts on local vertex sets, and the full-layers rule with one or two spare edges. Both were removed on 14 December.
- **Whole-graph edge counts above 40 vertices:** dropped, because they cost more than they prune.
- **Long uncapped runs on one graph:** for example 0590-43-228 had all workers for hours. It was settled first by a hand proof, and later refuted in 32 s by engine 2.
- **Re-proving graphs already closed by geometry:** a one-minute pass refuted about 280 of them, then the owner stopped it on 14 December because it took time from the open graphs.
- **Pattern screen for new designs:** declined by the owner (section 3).
- **Conflict budgets in PySAT on Windows:** ignored, so the timeouts use process kills.
- **Version-1 cut logs:** reading them slowed engine 2, so they are left unread.

## 11. Discovery engine (`earth_moon_discovery.py`)

Added on 15 December 2026 ("Operation Sulanke"). The usage guide is [EARTH_MOON_DISCOVERY.md](EARTH_MOON_DISCOVERY.md). This section summarises it and how it sits beside the queue solver.

**Implemented:**

- **Geometry-first candidates:** each candidate is a pair of labelled sphere triangulations, and the graph is their union. It is biplanar by construction. Because any biplanar graph's layers extend to triangulations, this loses no graph of a given order.
- **Moves:**
  - flips in either layer;
  - label transpositions in one layer;
  - coordinated sequences of 2–4 flips;
  - vertex insertion into a face of both layers, with no order cap;
  - kicks.
- **Incremental bookkeeping:** union multiplicities, adjacency, a union hash, the degree deficit, the bank's conflict counts and independent-set counts are all incremental. `Pair.check()` recomputes them and an independent triangulation check runs before every checkpoint and certificate.
- **Colouring bank:** K-colour partitions are stored without colour names, with conflict counts per partition. The energy is Σ w·max(0, τ − c).
  - Exact flip deltas include edges that a flip removes.
  - Recency decay, weight bumps for rediscovered partitions, and perturbed samples.
  - An optional core-aware count: conflicts only inside the K-core, since colourings of the K-core always extend.
  - A focused attack on a surviving colouring.
- **Colouring checks:** tabu search (native C++) from bank partitions and DSATUR, then an exact Glucose query under a wall-clock interrupt.
  - A timeout is UNKNOWN and is exported, never claimed.
  - Destroying every stored colouring only triggers a fresh exact query.
- **Other objectives:** S025-style unweighted and weighted independence (with the Szeider α ≥ 3 floor at K = 9), seed-edge protection, novelty and degree deficit.
  - Strategies combine these (`random`, `independence`, `weighted`, `bank`, `core`, `hybrid`, `seeded`, `diversity`).
  - On stagnation, a lineage kicks, grows, restarts from its elite state, or switches strategy.
- **Certification:** done by this solver's own code.
  - The two layers are written with rotation systems and re-verified by `check_split`.
  - The colouring CNF is regenerated, and a Glucose DRAT trace is checked by drat-trim.
  - A (K+1)-colouring is attempted, but its timeout does not void a lower bound.
  - For K = 9, `replay` must also agree. Then `BREAKTHROUGH.json` and `STOP` halt the campaign.
- **Persistence:**
  - atomic checkpoints per lineage, including RNG state, edge order, bank and elite state;
  - a supervisor running worker slices at below-normal priority;
  - crash retirement after four failures;
  - a graceful `STOP`, and `resume`;
  - machine-readable `progress.json` and `report.json`.
- **Seed harvest:** two-layer records in the solver, `pages` and `rot` formats, validated (planar layers, not 8-colourable) and deduplicated.

**Separation from the queue:** the engine has its own working directory (`artifacts/tmp/earth-moon-discovery/`). It never writes to the queue, its evidence or its engine copy. Exports go to the campaign's `exports/` folder and are not queued automatically.

**Not implemented:**

- partition-clause (S045) feedback inside SAT;
- populations with crossover between lineages;
- a C++ move loop;
- incremental K-core maintenance per move;
- isomorphism-level novelty (the novelty term uses labelled union hashes).

**Results so far** (15 December; details in [EARTH_MOON_DISCOVERY.md](EARTH_MOON_DISCOVERY.md)):

- **Positive control (K = 8, random starts):**
  - In a matched 120 s benchmark, `hybrid` (weighted independence plus core-aware bank and degree deficit) certified nine-chromatic biplanar graphs in 10 of 10 lineages at orders 14–24.
  - `weighted` certified 3 of 10, `core` 2 of 10, and `bank` and random flips none.
  - The 15 certificates replay independently. They reduce to 14 distinct vertex-minimal cores, six of them with α = 3.
  - See [validation/lower-bound/discovery/2026-12-15-positive-controls](../validation/lower-bound/discovery/2026-12-15-positive-controls/README.md).
- **Real target (K = 9, short pilots from harvested seeds):**
  - Nothing found. Every union was easy for tabu search.
  - The pilots found and fixed one bottleneck: the 9-core collapsed under peeling cascades until the degree floor was added.
- **Caveat on the weighted term:** it certifies through χ_f > K. For K = 9 that would need a biplanar graph with χ_f > 9, and none is known (conjecture F9). At ten colours the colouring-guided terms must do the work.

**Resource split (owner's decision, 15 December 2026):** half the machine each. Of the 16 logical CPUs, the queue solver keeps its 8 workers and the discovery engine has 8, at below-normal priority.

Discovery runs as three bounded 24-hour campaigns, renewed by the hourly check-in (`artifacts/tmp/earth-moon-discovery/checkin.py --act`) when each reaches its deadline:

| Campaign | Workers | Colours | What it runs |
| --- | ---: | ---: | --- |
| `c9-seeded` | 4 | 9 | `floor` and `seeded` evolution from 12 `diverse:` harvested seeds, at their own orders. |
| `c9-random` | 2 | 9 | `floor` and `hybrid` from random starts at orders 24, 32 and 48. |
| `c8-control` | 2 | 8 | The harder control: `floor` and `core` only, with no weighted-independence term, at orders 20–28. Each lineage stops at its first certificate. |

If the control keeps failing, the colouring-guided objective needs redesign before nine-colour time is worth more.

## 12. Fractional diagnosis and the synthesis engine (`earth_moon_synthesis.py`)

Added late on 15 December 2026, after the owner agreed to redesign the discovery engine's steering.

**Why:** the discovery engine only finds graphs that a fractional argument already certifies.

- All 26 distinct nine-chromatic graphs it has certified have χ_f = 17/2 or 25/3, so χ_f > 8 in every case.
- `c8-control` has no weighted-independence term. It found nothing in its first 10 hours.
- At ten colours this is the wrong class. F9 (χ_f ≤ 9 for biplanar graphs) means a ten-chromatic biplanar graph must have χ > χ_f.
- Other agents' hand-built donors are different. Of the 721 harvested seeds with n ≤ 37, 61 have χ_f ≤ 8; 20 seeds were skipped as too large for the exact computation.
  - Their values: 8 (40 seeds), 47/6 (12), 31/4 (8) and 159/20 (1).
  - All 61 come from other agents' certificates, mostly Agent B's. Their sources record them as not 8-colourable. The harvest re-checked this by SAT without a replayed proof.

**`tools/fractional_chromatic.py`** computes χ_f exactly, in pure Python (no numpy or scipy).

- It enumerates maximal independent sets (Bron–Kerbosch on bitmasks) and solves the covering LP by a float dual simplex.
- It then returns exact rational bounds with certificates:
  - an upper bound: a fractional colouring, checked exactly;
  - a lower bound: integer vertex weights with their exact capacity.
- An optional cap on the number of sets stops it on large graphs.
- Checked on C5, C7, Petersen, Grötzsch, K6∨C5 (17/2) and the 29/134 donor (exactly 8, matching Agent C).

**`tools/earth_moon_synthesis.py`** chooses whole graphs by SAT instead of evolving them by moves.

- **Encoding:** each layer is a set of non-crossing straight segments on a fixed integer point set in general position.
  - Every crossing pair of segments gives a 2-clause.
  - Maximality clauses force a full triangulation (3n − 6 edges).
  - One variable per vertex pair marks the union.
- **Counterexample loop:** every K-colouring of a proposed union adds a clause saying some same-class pair must become a union edge.
  - These clauses hold on any geometry of that order, so they accumulate across point sets.
  - If the formula becomes UNSAT, every union on those two point sets is K-colourable. This holds only relative to the unions blocked and cores excluded so far, and it is not a statement about all biplanar graphs.
- **Steering:**
  - an optional minimum degree, as a cardinality constraint;
  - `--fold b`: the union must have a (bK : b)-colouring, so every find has χ_f ≤ K. This is the hard control, because it forbids fractional certificates;
  - `seed:` sources draw a harvested seed's completed layers by Tutte embedding. The run then does large-neighbourhood repair: it pins a random share of the current pair (`--keep`, default 0.9) and widens the neighbourhood when that becomes UNSAT;
  - after each certificate, the vertex-minimal core's labelled edges are excluded from later unions.
- **Certification:** done by the discovery engine's own `certify`.
  - It reuses the same split check and DRAT replay, and records χ_f of the union and of its core.
  - At K ≥ 9 it uses the same `BREAKTHROUGH.json` / `UNCERTIFIED-*.json` and `STOP` rules.
  - A colouring timeout is UNKNOWN. The run saves that union as `hard-*.json`, blocks it and moves on.

**Results so far (K = 8):**

- **Random point sets:**
  - At 11 vertices it finds K6∨C5 in 14.5 s.
  - At 14 vertices it certified 40 unions in 90 s, all with χ_f = 17/2.
- **Seeded repair:**
  - Around the 29/134 donor it certified two graphs, with χ_f = 17/2 and 33/4.
  - Around S039 it certified one, with χ_f = 17/2.
- **Hard control** (`--fold 2`, minimum degree 8): two 600 s runs at 16 and 20 vertices certified nothing.
- **Overnight:** two longer control runs replace `c9-random`'s two workers until 10:30 UTC on 16 December. Discovery stays at 8 CPUs.
  - `synth-hard-seeded`: repair around the 36 beyond-fractional seeds with n ≤ 30;
  - `synth-hard-random`: 20 random vertices.

The hourly check-in reports these runs. It raises a breakthrough or unchecked hit from them in the same way as for campaigns.

```
python tools/earth_moon_synthesis.py run OUT --colours 8 --fold 2 --source seed:S211,seed:S354 --seeds SEEDS.json \
    --seconds 3600 --geometry-seconds 300 --drat-trim PATH/drat-trim.exe
python tools/fractional_chromatic.py GRAPH.json
```

## 13. Paused on 16 December 2026

The owner paused all local solver activity at about 09:10 UTC on 16 December 2026 and asked for a clean stop that can be resumed later.

**What was stopped:**
- **Queue runner:** stopped through `STOP`. It exited cleanly at 09:17 UTC after finishing a DRAT check, and its saved cuts are kept.
  - At the pause, 31 graphs were still being searched, including 5 added that morning.
  - The ledger as last pushed (08:45 UTC) is final: 0 SPLIT, 1,109 NOT-BIPLANAR, 22 NINE-COLOURABLE and 343 UNKNOWN, 311 of which are closed by a geometric proof.
- **Discovery campaigns:**
  - `c8-control` stopped through `STOP` and checkpointed.
  - `c9-random` had been stopped since 15 December.
  - In `c9-seeded`, four lineages had hung since the afternoon of 15 December, so its workers were killed. All lineage checkpoints are intact.
- **Synthesis runs:** both stopped through `STOP` and wrote final progress.
- **Scheduled jobs:** the hourly, daily and weekly session jobs were cancelled.

**Results and known issues:** see [validation/lower-bound/discovery/2026-12-16-hard-control-and-pause](../validation/lower-bound/discovery/2026-12-16-hard-control-and-pause/README.md).
- No lower-bound evidence.
- The move engine finds only fractionally certified graphs.
- Synthesis certified three nine-chromatic biplanar graphs with χ_f = 8. Each is a near variant of one of Agent B's seeds, and all three replay independently.
- Also listed there: the `c9-seeded` hang, which needs a stack dump before resuming, and the synthesis novelty issue.

**To resume:** see [tools/solver-ops](solver-ops/README.md). It holds the operating scripts, which normally live only in the gitignored `artifacts/tmp`, and the restart commands for each part.

## 14. After the pause: flip annealing and the moulding campaign, 21 to 28 December 2026

- **[Flip annealing](../validation/lower-bound/flip-annealing/README.md)** (21–22 December): five small engines. `apex_anneal` is the first one here to pass a hard control from random starts, for graphs with two universal points.
- **[Moulding campaign](../validation/lower-bound/discovery/2026-12-28-moulding-campaign/README.md)** (23–28 December, [guide](EARTH_MOON_CAMPAIGN.md)): 57 hours, no ten-colour graph, 994 different hard graphs one colour down, and a measurement of why its score misleads.
- **Next:** [SOLVER_REBUILD.md](../lower-bound/SOLVER_REBUILD.md) sets out the tests that a new solver should pass before any long run.
