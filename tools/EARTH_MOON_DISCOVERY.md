# Earth–Moon discovery engine

[earth_moon_discovery.py](earth_moon_discovery.py) builds candidate graphs that are **biplanar by construction** and pushes them towards needing more than K colours. K = 9 is the real target: a certified union that is not nine-colourable would raise the lower bound to ten. K = 8 is the positive control, which should rediscover nine-chromatic biplanar graphs.

It is separate from the queue solver ([SOLVER_ARCHITECTURE.md](SOLVER_ARCHITECTURE.md)):

- **No shared state:** it does not read or write the queue, its evidence, its checkpoints, its engine copy or its operating scripts.
- **Shared code:** it reuses the evidence code in [earth_moon_certificate.py](earth_moon_certificate.py) and [earth_moon_solver.py](earth_moon_solver.py), and the `Layer` class of [s025_cover_anneal.py](s025_cover_anneal.py).
- **Offline:** it runs on this laptop only, with no GitHub Actions, no external service and no language model in the loop.

## What a candidate is

A candidate is a pair of labelled sphere triangulations T0 and T1 on the same vertices 0..n−1. The graph is their edge union. The two triangulations may share edges.

**Why this loses nothing.** Every planar graph on n ≥ 3 vertices is a spanning subgraph of a triangulation on the same vertices. Adding edges never lowers the chromatic number. So if a biplanar graph needs ten colours, so does the union of two triangulations that extend its layers. Searching triangulation pairs therefore covers every biplanar graph of each order.

The split used as evidence is E(T0), then E(T1) − E(T0). Both are planar because each is a subgraph of a triangulation.

## State and moves

`Pair` holds two `Layer` objects (faces and an edge-to-face index) and maintains:

- union multiplicities, adjacency sets and bitmasks;
- an incremental 64-bit hash of the union;
- the degree deficit;
- the colouring bank's conflict counts;
- optionally, the count of heavy independent sets.

Every quantity is updated per move. `Pair.check()` recomputes all of them from scratch, and checkpoints call it before saving. The triangulation test `check_triangulation` is independent of the search code. It checks:

- 2n − 4 faces;
- every edge in exactly two faces;
- every vertex link a single cycle;
- Euler characteristic 2.

| Move | Effect on the union |
| --- | --- |
| Diagonal flip in either layer (only if the new diagonal is not already in that layer) | Adds at most one edge and removes at most one |
| Label transposition in one layer only | Changes the edges at two vertices |
| Coordinated sequence of 2–4 flips, judged as one move | Several edges |
| Vertex insertion into a face of each layer (stacking) | n grows by one; banked colourings are extended |
| Kick: 3n random flips | Large perturbation after stagnation |

There is **no built-in maximum order**. Growth happens on stagnation, governed by the schedule, `--max-order` (default none) and the memory limit.

## Objectives

The energy is a weighted sum chosen by the strategy. Moves are accepted by Metropolis, with the temperature cycling from 1.0 to 0.05 every 30 seconds.

**Colouring bank (`Bank`).** Up to 192 distinct K-colour partitions are stored by class, with no colour names, each with a weight.

- **Conflicts:** `c_i` counts union edges inside a class of partition i, updated per union edge through a cached bitmask of the partitions in which that pair shares a class.
- **Energy:** Σ w_i · max(0, τ − c_i), with τ = 2. A surviving proper colouring costs τ·w_i. Each conflict, up to τ, earns w_i back.
- **Removals count too:** removing an edge can restore a defeated colouring, and that raises the energy.
- **Exact deltas:** threshold bitmasks for c < τ and c ≤ τ make the energy change of a flip a few bit operations.
- **Recency and diversity:**
  - weights decay by 0.98 every 2,000 accepted moves;
  - a rediscovered partition's weight is multiplied by 1.5;
  - eviction drops well-defeated, light, old partitions first;
  - each new colouring brings two perturbed tabu samples.
- **Core-aware counting (`core` and `hybrid`):** only conflicts with both ends in the union's K-core count. A K-colouring of the K-core always extends to the peeled vertices, so a colouring defeated only outside the core is still alive.

**Focused attack.** When a stored colouring survives, a guided step lists every flip in either layer whose new diagonal joins two core vertices of one of its classes. It takes the best of up to 64 of them by predicted energy.

**Degree deficit.** Σ max(0, K + 2 − deg v). This builds a K-core that does not fall apart when one vertex drops below degree K.

**Independence (S025 arm A).** It counts independent sets of weight above A, with at most A + 1 vertices.

- **Unweighted:** A = ⌈n/K⌉ − 1, so a count of 0 gives χ ≥ n/A > K.
- **Weighted:** A = ⌈n/K⌉ and K·A + 1 − n anchors of weight 2, so a count of 0 gives a fractional certificate W > K·A.
  - For n = 11 and K = 8, this forces exactly the K6 ∨ C5 pattern.
- **Floor:** A ≥ 3 for K = 9, because biplanar graphs with α ≤ 2 are nine-colourable (Szeider, source-stated).
- **Use as evidence:** a count of 0 is used only to trigger the exact check, never as evidence by itself.

**Other terms.** `protect` penalises missing edges of a supplied seed. `novelty` penalises labelled states already visited, by union hash.

| Strategy | Terms |
| --- | --- |
| `random` | none: every legal move is accepted (the control) |
| `independence`, `weighted` | independence count (unweighted / weighted) |
| `bank` | bank on all edges, focused attack |
| `core` | core-aware bank, focused attack, degree deficit |
| `floor` | `core` with a degree floor: a vertex that reaches degree K never drops below it, so the K-core cannot collapse |
| `hybrid` | weighted independence, plus core-aware bank and deficit at weight 0.25 |
| `bank+independence` | the pilot's hybrid: bank, plus independence at weight 0.05 |
| `seeded` | core-aware bank, deficit, degree floor, protect a seed's edges |
| `diversity` | bank, plus novelty |

## Colouring checks

A check asks whether the union is K-colourable:

1. **Survivor:** if a stored colouring survives (on the K-core, for core-aware strategies), the graph is colourable and nothing runs.
2. **Heuristics:** tabu search (TabuCol) runs from the two best stored partitions and from DSATUR. A success is stored with its samples.
3. **Exact:** otherwise a fresh exact query runs on `earth_moon_certificate.colour_formula`, using Glucose 4 with a wall-clock interrupt (PySAT's conflict budgets are ignored on this Windows build).
   - **SAT:** the colouring is checked and stored.
   - **Timeout:** the result is **UNKNOWN**. The union is exported to `exports/` in the solver's input format, and nothing is claimed.
   - **UNSAT:** the union goes to certification.

**Schedule.** Checks run only when no stored colouring survives.

- **Flat landscape:** when no stored colouring is even nearly alive (c < τ for none), a check runs at once.
- **Otherwise:** checks are held to 30% of the time.

**Destroying every stored colouring proves nothing.** It only triggers a fresh exact query.

## Certification

`certify()` writes a certificate directory using the solver's own code. Before it runs, `Pair.check()` recomputes the state.

| File | Contents |
| --- | --- |
| `graph.json` | The union. |
| `layers.json` | The two disjoint layers with NetworkX planar rotation systems, re-verified by `check_split`. |
| `nonK.cnf`, `nonK.drat` | The regenerated colouring CNF and a Glucose DRAT trace, verified by drat-trim through `check_proof`, which accepts a trivial refutation only if the CNF has an empty clause. |
| `coloring.json` | A (K+1)-colouring, if one is found within 60 seconds. A timeout here does **not** discard the lower bound. |
| `certificate.json` | Status `CERTIFIED` only when the split, rotations and DRAT check all pass. |

**For K = 9**, `earth_moon_certificate.replay` must also return `BIPLANAR_AT_LEAST_TEN` or `EXACT_TEN_BIPLANAR`. When it does, the engine:

- writes `BREAKTHROUGH.json`;
- writes `STOP`, so every worker checkpoints and exits.

That is still **candidate evidence** until it has been replayed independently and the owner told (AGENTS.md).

**Proof failures.** If an exact query says UNSAT but the certificate does not check within `proof_seconds`, the report is written to `UNCERTIFIED-<lineage>.json` and the lineage pauses with its state kept. Its next slice tries the proof again. This is not evidence.

**Positive controls.** For K = 8, a certificate is recorded and the lineage kicks away rather than certifying the same union again. In benchmark mode it stops instead.

`python tools/earth_moon_discovery.py certify GRAPH.json DIR --colours 9` certifies any two-layer file the same way.

Heuristic indicators (`progress.json`, `report.json`) and rigorous evidence (`certificates/`) are kept apart.

## Campaigns, persistence and resources

```
HOME/campaign.json        settings and lineage specs (strategy, source, order, seed)
HOME/seeds.json           validated seeds (from `harvest`)
HOME/supervisor.json      supervisor pid and deadline
HOME/report.json          aggregate progress for people or an external supervisor
HOME/STOP                 graceful stop request
HOME/BREAKTHROUGH.json    a CERTIFIED K = 9 report (stops everything)
HOME/UNCERTIFIED-L*.json  K = 9 UNSAT whose certificate did not check in time (not evidence; lineage paused)
HOME/exports/             SAT timeouts and first tabu-resistant unions, in solver format (200 per lineage, never queued)
HOME/lineages/LNNNN/      state.json (checkpoint), progress.json, worker.log, certificates/, done.json
```

**Persistence:**

- **Checkpoints:** `state.json` is rewritten atomically every 60 seconds and on exit, after `Pair.check()`.
- **Contents:** both layers with their random-edge order, the bank and its weights, the RNG state, the counters, the elite state and the 20,000 most recent visited hashes.
- **Resuming:** resuming replays the same move sequence from a checkpoint. Wall-clock check scheduling makes whole runs timing-dependent, but they are reproducible from their seeds up to that.

**The supervisor (`supervise`):**

- keeps `workers` lineage slices running in child processes at **below-normal priority** with no console window;
- runs the least-used open lineage first, so more lineages than workers share time;
- retires a lineage after four crashes;
- stops at the deadline, at `STOP`, or at a breakthrough.

A worker checks for `STOP` every 256 moves.

**Limits:**

- **Settings:** `--workers`, `--lineage-seconds`, `--slice-seconds`, `--sat-seconds`, `--max-order`, `--memory-mb` (vertex growth stops above it), and `--hours` per invocation.
- **No psutil:** memory is read through the Windows process API, because psutil is not installed here.

**Stagnation.** A lineage with no improvement in hardness for 120 seconds cycles through:

1. kick;
2. grow by one vertex;
3. restart from its elite state;
4. switch strategy (`core` → `hybrid` → `bank` → `diversity`).

Benchmarks use only kick and restart, so each arm keeps its order and strategy.

**Hardness**, the improvement signal, is a pair: the check level reached (0 survivor, 1 tabu, 2 SAT-satisfiable, 3 SAT timeout, 4 UNSAT), then the share of the tabu budget used or the SAT seconds.

## Commands

Run from the repository root with the project venv:

```
# seeds: tracked two-layer graphs that are not 8-colourable, validated and deduplicated
.venv\Scripts\python.exe tools\earth_moon_discovery.py harvest artifacts\tmp\earth-moon-discovery\seeds

# a bounded campaign, in the background (owner approval needed before anything long)
.venv\Scripts\python.exe tools\earth_moon_discovery.py run artifacts\tmp\earth-moon-discovery\c9 --colours 9 --workers 4 --lineages 8 --orders 30,40 --strategies core,hybrid --lineage-seconds 7200 --hours 8 --detach

# monitor, stop, resume
.venv\Scripts\python.exe tools\earth_moon_discovery.py status artifacts\tmp\earth-moon-discovery\c9
.venv\Scripts\python.exe tools\earth_moon_discovery.py stop artifacts\tmp\earth-moon-discovery\c9
.venv\Scripts\python.exe tools\earth_moon_discovery.py resume artifacts\tmp\earth-moon-discovery\c9 --hours 8 --detach

# matched benchmark: each lineage stops at its first certificate
.venv\Scripts\python.exe tools\earth_moon_discovery.py bench artifacts\tmp\earth-moon-discovery\b8 --colours 8 --workers 4 --lineages 50 --orders 14,16,18,20,24 --strategies random,weighted,bank,core,hybrid --lineage-seconds 120 --hours 0.75
.venv\Scripts\python.exe tools\earth_moon_discovery.py summary artifacts\tmp\earth-moon-discovery\b8
```

**Seed sources** are:

- `--sources random`;
- `seed:S012` from `seeds.json`;
- `diverse:N`, which takes N seeds round-robin over order bands (≤15, ≤25, ≤40, ≤70, more) and contributing directories;
- `file:validation/sulanke.json`;
- `minus:validation/sulanke.json:0`, the file minus one vertex.

An order of 0 keeps the seed's own order. A seed's layers are completed to triangulations by `earth_moon_anneal.triangulate`. It grows to the lineage's order if that is larger.

**Building the native library** (optional; it gives the same results, faster): `tools\native\build.bat`. It provides tabu colouring, DSATUR and heavy independent-set counts. `EARTH_MOON_DISCOVERY_NATIVE=0` forces pure Python. Native output is a search aid: colourings are rechecked in Python and nothing native is evidence.

## Seeds

`harvest` reads every tracked JSON file outside `artifacts/` and takes two-layer records in three formats:

- `edges_part1`/`edges_part2` or `E1`/`E2`;
- `pages`, skipping records marked `pages_complete: false` or with `unplaced` edges;
- `rot`, two rotation systems.

A record is kept as a seed only if:

- both layers are planar (NetworkX);
- any `edges` field equals the union;
- an exact SAT query finds the union not 8-colourable.

Duplicates are dropped by Weisfeiler–Lehman hash, with their paths recorded. Seeds are inputs, not evidence: their sources keep their own certificates.

## Results, 15 December 2026

All runs used 4 workers at below-normal priority, beside the queue solver's 8 workers on 16 logical CPUs, and the native library.

### Positive control (K = 8, random starts, 120 s per lineage)

| Strategy | n = 14 | n = 16 | n = 18 | n = 20 | n = 24 | Proposals/s |
| --- | --- | --- | --- | --- | --- | ---: |
| `random` | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 | 12,867 |
| `bank` | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 | 4,066 |
| `core` | 2/2 | 0/2 | 0/2 | 0/2 | 0/2 | 4,258 |
| `floor` (separate run) | 1/2 | 0/2 | 0/2 | 0/2 | – | 6,084 |
| `weighted` | 1/2 | 0/2 | 1/2 | 1/2 | 0/2 | 5,260 |
| `hybrid` | **2/2** | **2/2** | **2/2** | **2/2** | **2/2** | 5,370 |

**Totals:** 16 certificates in total. The 15 from the main run are committed with an independent replay in [validation/lower-bound/discovery/2026-12-15-positive-controls](../validation/lower-bound/discovery/2026-12-15-positive-controls/README.md).

**Hybrid:** it certified every lineage, at 2–112 s. In half of them the exact check found the graph not 8-colourable while heavy independent sets remained, that is, before the fractional target was met.

**The graphs:** 14 distinct vertex-minimal cores.

- Two are K6∨C5.
- Six have α = 3, the regime a ten-colour example needs.
- One has ω = 7.

All were found from random starts. An earlier pilot also found Agent B's 12/57 `switch-1257` graph independently.

**Earlier pilots:** with the first versions of the bank (before the faster bank, the check schedule fix and the focused attack), only `weighted` and the bank-led hybrid certified beyond n = 12.

### K = 9 pilots (from harvested seeds, 240–300 s per lineage)

**Seeds:** S210 (K6∨C5), S039 (21/111), S211 (29/134, the donor with χ_f = 8), S001 (Agent A's 41/221) and S1272 (Agent C's 86/482). Each was run under `core` and `seeded`, and three of them under `floor` and the floored `seeded`.

**Results:**

- No certificate, no SAT call, no uncertified UNSAT and no export.
- Tabu found nine-colourings using under 0.3% of its budget in every lineage.

**What the first pilot showed:**

- The 9-core of every union kept collapsing to empty, so the core-aware bank lost its signal.
- With many vertices at degree exactly 9, one vertex dropping to 8 starts a peeling cascade.
- The degree floor fixed that. In the second pilot every union stayed its own 9-core, and the bank tested 70,000–80,000 fresh colourings per lineage.
- The unions were still easy to colour.

### Throughput and bottlenecks

- **Python bank:** the first Python bank ran at 324 proposals/s at n = 30. Threshold bitmasks and lazy eviction brought it to 3,800.
- **Native library:** tabu runs about 40 times faster than in Python, and the heavy-set counts are now negligible.
- **Core changes:** making them incremental took n = 40, K = 9 from 1,150 to 1,650 proposals/s.
- **What is left:** the Python move loop (`predict_flip`, `Layer.flip`, bank edge updates) dominates. A C++ move loop is the next speed-up, but discovery is currently limited by the objective, not by speed. Random flips run fastest and find nothing.

## Known limitations

- The weighted-independence certificate needs fractional chromatic number above K. For K = 9 that means χ_f > 9. No such biplanar graph is known: the census maximum is 9, and conjecture F9 says χ_f ≤ 9. So `weighted` and `hybrid` are probably unable to certify the real target by their main term. The colouring-guided terms (`core`, `bank`, `seeded`) are the ones aimed at graphs with χ > χ_f.
- Bank pressure is local: it rewards any edge that defeats a stored colouring, not structure that defeats all of them. The core-aware count and the deficit term correct part of this. S045/S046 found the same weakness in partition-clause generation.
- The core is recomputed every 256 moves and before each check, not per move, so the search sees core changes late. Without the degree floor, the K = 9 core is brittle (see the results above).
- At K = 9, no strategy has yet produced a union that tabu search finds hard to nine-colour. The engine's mechanisms work, as the K = 8 controls show, but it has no evidence yet of progress towards ten.
- The independence count is exponential in A and is practical only for small A (orders up to about 40 at K = 9).
- The Python move loop runs at 3,000–15,000 proposals per second. The C++ library covers only the colouring and counting hot spots; flips and bank updates remain in Python.
