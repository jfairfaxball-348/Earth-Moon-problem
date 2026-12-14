# Offline Earth–Moon candidate checker

## Structural pre-filter handoff (14 December)

Before invoking the exact split solver, replay a labelled graph’s [forced-pair certificate](../validation/lower-bound/forced-pair-screen/README.md) if one is available, or run the static screen. The [standalone control certificates](../validation/lower-bound/forced-pair-screen/controls/README.md) close 2391-100, 214, 215 and 216 without altering the five CONTROL inputs. Keep 2391-37 on the exact split queue. The ten previously closed assembly files carry their existing proofs directly in the intake metadata. Treat NO-CERTIFICATE as a handoff to the normal solver, not as a split or an exclusion.

Run from the repository root in PowerShell. This laptop's `.venv` and local DRAT checker are already staged for offline use.

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_solver.py check validation/sulanke.json --out artifacts/tmp/sulanke-check
.\.venv\Scripts\python.exe tools/earth_moon_solver.py verify artifacts/tmp/sulanke-check/001-sulanke --input validation/sulanke.json
```

For your own files, pass one or more paths and choose a fresh output directory. The default search budget is 60 seconds per graph. Add `--seconds 180` to extend it, or `--proof-seconds 120` to allow up to two minutes per independent DRAT replay. Time already spent generating a proof counts towards the search budget. Evidence files completed before a timeout remain available for replay.

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_solver.py check candidate.json other.edges --out artifacts/tmp/local-candidates --seconds 180
```

## Check the repository frontier

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_solver.py frontier --list
.\.venv\Scripts\python.exe tools/earth_moon_solver.py frontier --only B-43-236 --out artifacts/tmp/b43-check --seconds 120
```

Omit `--only` to run all four curated targets, or repeat it to select several. The frontier command checks geometry first, since the source records already supply ten-colourings and arguments against nine colours. Any witness verdict still requires the solver's independent replay. Normalised inputs, with links to the original packets and their SHA-256 hashes, are saved under the batch's `inputs` directory.

| ID | Source record | Saved original-label drawing |
| --- | --- | --- |
| `B-43-236` | [Agent B's K9-free reroute](../research/ai-agent-b/2026-12-08-route-the-probe-colour-without-a-nine-clique/README.md) | 228 of 236 edges |
| `B-56-303` | [Agent B's K9-free reroute](../research/ai-agent-b/2026-12-08-route-the-probe-colour-without-a-nine-clique/README.md) | 294 of 303 edges |
| `C-55-312` | [Agent C's one-overlap repair](../research/ai-agent-c/mission-013-dense-frame-obstruction/README.md) | 297 of 312 edges |
| `A-65-368` | [Agent A's peeled target, listed in C's handoff](../research/ai-agent-c/mission-010-convergence-construction/CURRENT_BEST.md) | Its 83-label drawing is a lift. The search starts with the 65 original labels and builds its own partition. |

This is a hand-checked starting set. Agent handoffs record results at different dates, so consult later exact exclusions before adding entries. For instance, Agent A later ruled out the three weighted 27-vertex targets still listed as unknown in C's 9 December handoff. [Later Agent A checks](../research/AI_AGENT_A_SEARCH_LOG.md#9-dec-1318-utc--the-weighted-27146-target-is-certified-nonbiplanar)

## Run the long queue

The prepared laptop queue is in `artifacts/tmp/earth-moon-queue`. Run from the repository root in PowerShell.

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_queue.py run artifacts/tmp/earth-moon-queue
```

For unattended work, use rounds. Every unresolved graph gets a short budget, then each survivor gets a longer one (60 s, 5 min, 30 min, 2 h, 8 h, then doubling). One hard graph therefore cannot hold the queue. Documented open targets go first, then the smallest graphs. Ten searches run at once by default; set `--workers` to change this.

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_queue.py run artifacts/tmp/earth-moon-queue --rounds
.\.venv\Scripts\python.exe tools/earth_moon_queue.py status artifacts/tmp/earth-moon-queue
.\.venv\Scripts\python.exe tools/earth_moon_queue.py stop artifacts/tmp/earth-moon-queue
```

`status` prints the verdict counts and `runner-state.json`: the round budget and the graphs running now. `stop` writes a `STOP` file; the runner kills its searches within a few seconds and exits. A restart skips any budget the current engine has already completed for a graph and resumes its saved cuts. Rounds end when no `PENDING` or `UNKNOWN` graph remains. They also stop when a graph yields independently checked lower-bound evidence, which is copied to `LOWER-BOUND-EVIDENCE.json` in the queue. An `ERROR` entry is tried again in the next round. Use `--budgets 60,600` to choose different round lengths. In each round the DRAT replay limit matches the search budget, or `--proof-seconds` if that is larger.

### Subgraph ladders

A ladder is a directory of nested subgraphs of one target, posted to find which part of a design already fails. Name it `…/subgraph-ladder` (or end its name that way) under `lower-bound/`, with one JSON graph per file. The largest graph is the target. Each smaller file either keeps the target's labels or lists them in `labels`, one for each of its own vertices. The daily upkeep picks these up; to run one by hand:

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_queue.py ladder artifacts/tmp/earth-moon-queue PATH\TO\subgraph-ladder
```

Graphs are searched from the smallest up, an hour each by default. The ladder stops at the first subgraph that is NOT_BIPLANAR with a replayed proof. The next `refresh` gives the target a queue entry if it has none and passes the refutation on to it with a checked vertex map.

### Cores

Many queue graphs carry edges they do not need, and many are the same graph once those are gone. Before each round the runner strips every graph that has survived a search. It first drops vertices with fewer than nine neighbours and vertices whose neighbours all adjoin some other vertex, which never affect nine-colouring. It then removes vertices and edges while the rest still has no nine-colouring, for up to a minute per graph. What is left is the graph's core. Graphs with isomorphic cores are then searched once, on the core. A graph with nothing to strip and no twin is searched as it stands.

- A refuted core settles every graph that contains it. Each of those graphs gets its own attempt directory with a `core.json`: the core's attempt, its graph hash, and a vertex map. `earth_moon_solver.py verify` checks that the map embeds the core in the graph and replays the core's proof, so keep both directories when sharing evidence. Large proofs need more than the default 30 seconds to replay; add `--proof-seconds 600`, or the check times out and reports `UNKNOWN`.
- A biplanar core with a verified non-nine-colourability proof is itself the witness, and stops the queue like any other.
- Stripping uses unproved solver answers to choose what to search, so it is never evidence. The search proves the core's colour bound afresh. If the core turns out to be nine-colourable it is rejected, and its graphs go back to being searched whole.

A new core search starts from its graphs' saved cuts, translated to the core's labels (the shortest 50,000), and skips any budget one of those graphs has already had. `cores/cores.json` holds the groups. To strip ahead of a run, or while one is going:

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_queue.py strip artifacts/tmp/earth-moon-queue --workers 4
```

A runner reads the groups when it starts.

Graphs marked `settled` have a geometric proof in the repository and are skipped. With `--settled-seconds 300`, rounds of up to five minutes also search them, after the open graphs, for a refutation that `drat-trim` can replay.

Without `--rounds`, `run` makes one pass over pending graphs with `--seconds` per graph (default five minutes). Add `--retry-unknown` to include unresolved graphs, or `--uncapped` to give every unresolved graph unlimited time. An uncapped pass can spend days on one graph, so prefer rounds.

Each attempt has its own evidence directory, and point `earth_moon_solver.py verify` at one to replay it. A retry reuses a verified non-nine-colourability proof or a saved complete split. It also takes over the previous attempt's `cuts-v2.jsonl` search log, so cuts are not copied per attempt. Logs from earlier engines, `partition-cuts.jsonl` and `partition-checkpoint.json`, are left in place and not read.

The queue snapshots the labelled graphs and records the repository revision, source paths, exact isomorphism merges, and available planar seeds. The intake scans tracked JSON, JSON Lines, `.b64` and `.b85` records, and inline gzip packets in base64 or base85, plus specific documented reconstructions. It filters the archived 271-graph closure, graphs closed by a replayed structural proof, other matched exclusions, and graphs with direct colouring or geometry obstructions. The remaining queue includes both documented open graphs and provisional leads whose latest status could not be established automatically. `inventory-audit.json` records exclusions and unreadable or oversized records. Graphs present only in prose, executable generators, or unsupported archives still need extraction before they can be tested. Any field of a record that holds a proper colouring in at most nine colours rules its graph out, whatever the field is called.

To bring an existing queue up to date, pull, stop the runner, and refresh from the repository root:

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_queue.py refresh artifacts/tmp/earth-moon-queue
```

`refresh` refuses to run while a runner holds the queue. It scans the repository again and appends only graphs the queue does not hold, compared first by label hash and then by exact isomorphism. Existing entries keep their ids, inputs and attempts; a repeated graph only adds its source to the entry. An entry the repository has since closed with a replayed proof is marked `settled` and is not searched again. `queue.json` keeps a record of each refresh, and `inventory-audit-<commit>.json` holds its exclusions. Run it twice and the second run adds nothing.

[Solver verdicts](../validation/lower-bound/solver-verdicts/README.md) lists what the queue has decided, with evidence. `prescreen.py find QUEUE` in that folder looks for short geometric proofs among the waiting graphs; the next `refresh` settles what it finds. `weekly.py QUEUE` lists new targets, verdicts and which screens did the closing.

## Input

- Graph JSON uses zero-based integer vertices and an edge list. For example, `{"num_vertices":4,"edges":[[0,1],[1,2],[0,2]]}` includes isolated vertex 3.
- A supplied split can use `edges_part1` and `edges_part2`, as in `validation/sulanke.json`. The historical `n`, `E1`, and `E2` names also work. If you supply both the union and layers, they must agree. An integer `coloring` array can supply a candidate colouring.
- For an incomplete drawing, provide the complete `edges` list and a `partial_layers` array containing the two disjoint partial edge lists. The solver first tries to extend their assignments and can then move any edge in its exact split search.
- A text edge list contains one `u v` pair per line, with optional `#` comments. It infers the order from the largest label. JSON preserves isolated vertices above that label. A `.g6` or `.graph6` file contains one graph6 record.

Every edge belongs to exactly one layer. If a supplied partition fails planarity, its layer assignments can change during search while its edge union stays fixed. The default workflow filters out graphs that admit nine colours before it searches for a replacement split. Use `--split-first` to attempt geometry first, including for a known nine-colourable control.

## Results and replay

Open `summary.json` for the batch or `result.json` in an individual graph directory.

| Verdict | Evidence |
| --- | --- |
| `EXACT_TEN_BIPLANAR` | A proper ten-colouring, two independently checked spherical layer rotations, and a verified non-nine-colourability proof. The submission is in `witness.json`. |
| `BIPLANAR_AT_LEAST_TEN` or `BIPLANAR_AT_LEAST_ELEVEN` | Verified layers and a verified proof against nine or ten colours, respectively. The evidence can establish a lower bound even when exact chromatic number is unresolved. |
| `NINE_COLOURABLE` | A directly checked colouring with at most nine colours. |
| `NOT_BIPLANAR` | A checked planar edge-count contradiction, a labelled K9 subgraph, or a replayed refutation of every split. Every cut and rule in the refutation is rechecked against the graph. [Repository proof of the K9 exclusion](../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md) |
| `UNKNOWN` | The evidence is incomplete. Inspect the search phase and proof statuses. |
| `ERROR` | The input or evidence could not be processed. |

Keep the entire per-graph output directory when sharing evidence. The `verify` command compares the saved partition with the graph, rechecks the colouring and rotations, regenerates each CNF, and invokes the independent checker on each available trace. Add `--input original.json` to match the bundle against the original labelled graph. Search logs and the saved verdict play no part in replay.

## How the checks work

The colouring search tries greedy DSATUR and then exact SAT. Peeling vertices of degree below the target leaves the target's core. A colouring of that core extends greedily in reverse peel order. The CNF assigns exactly one colour per core vertex and forbids adjacent vertices sharing a colour. The solver fixes an actual clique to distinct colours, which is valid by permuting the palette. SAT models are converted to and checked as full colourings. Glucose exports an ASCII DRAT trace for a negative result.

For the partition, a greedy packing supplies a quick attempt and starting phases. The exact search assigns each edge to one of two layers and uses Euler bounds on each component's layer edge counts, for graphs of at most 40 vertices. It learns three kinds of cut:

- **Kuratowski cuts.** When a proposed layer fails planarity, the edges of the discovered Kuratowski subdivision may not all go in either layer.
- **K9-contraction cuts.** Let Q be a K8 of the graph, R a vertex set outside Q, and R' a nonempty part of R. Suppose edge set A connects R and gives each vertex of Q without a neighbour in R' an edge into R, and edge set B connects R'. Then A and B cannot lie in opposite layers. Otherwise, contract R in A's layer; in B's layer delete R − R' and contract R'. Both layers stay planar and their union contains K9, which has thickness three. The simplest case contracts one edge: in Agent B's 43/236 target, five such steps force a contradiction.

- **K9-merge cuts.** Each layer may use a different vertex set for the ninth vertex, and may glue separate pieces together. Let Q be a K8, divided into zones with every edge between two zones in B. Give each zone its own set connected by A, and let S be one set connected by B, all outside Q. Suppose each q in Q has an A edge to its zone's set, a B edge to S, or a graph edge to a vertex in both. Then A and B cannot lie in opposite layers: in A's layer, contract the zone sets and glue the separate zones together at them, and in B's layer contract S. Again the union contains K9. This covers the linking and folding arguments used in `validation/lower-bound/2026-12-11-frontier-links`.

Two rules are added at the start where they apply:

- **Twin order.** Vertices with the same neighbours, apart from each other, can be swapped, and so can the layers. The search may therefore assume that the list of layer choices is the smallest among its mirror images. This compares each pair of consecutive twins.
- **Full layers.** If s ≥ 4 vertices span 6s − 12 edges, both layers are triangulations there. Every one of those edges then lies in two triangles of its own layer, and each vertex has an edge in both layers.

The proofs are in the docstrings of `check_contraction`, `check_merge`, `check_twin_order` and `check_full` in `earth_moon_certificate.py`. The same functions check every cut and rule before it is used and again on replay. So a refutation rests on those lemmas, the Python checks and the DRAT replay of the final formula.

At the start the search adds every single-edge contraction cut. After each proposed split it adds up to four Kuratowski subdivisions, and up to 32 each of the violated contraction and merge cuts. Cuts are appended to `cuts-v2.jsonl` as they are found. The final static CNF is solved afresh to generate the trace.

Finding Kuratowski subdivisions takes most of the time in plain Python. `tools/native/build.bat` builds an optional library that does it about 100 times faster; the header of `earth_moon_planar.cpp` gives the Linux command. The library only proposes cuts, and the Python checks are the same with or without it.

If the exact search has no answer after 15 seconds, a slice of the budget (up to 20%, at most 15 minutes, graphs of at most 400 vertices) goes to flip-annealing two sphere triangulations from the greedy packing, as in S025 (`earth_moon_anneal.py`). This only looks for splits. Any split it finds is replayed like any other, and an unsuccessful anneal is not evidence. For a positive result, the rotation check counts faces and checks Euler characteristic separately for each connected component of each layer.

## Installing from an offline wheel directory

The laptop setup uses Python 3.12, NetworkX 3.5, Python-SAT 1.9.dev15, and six 1.17.0. The wheels for this laptop are in `artifacts/tmp/earth-moon-offline/wheels`. With matching wheels already available, setup is local.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index --find-links artifacts/tmp/earth-moon-offline/wheels "networkx==3.5" "python-sat==1.9.dev15" "six==1.17.0"
```

The laptop's copy of the repository's previously used Windows `drat-trim` is in `artifacts/tmp/earth-moon-offline/drat-trim.exe`. For another installation, pass `--drat-trim` with the path to your checker, set `EARTH_MOON_DRAT_TRIM`, or put `drat-trim` on your PATH. Without the checker the tool can still save traces, colourings, and planar partitions. An unverified trace leaves the corresponding claim unresolved.
