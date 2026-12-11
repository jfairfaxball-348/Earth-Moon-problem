# Offline Earth–Moon candidate checker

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

The runner uses one worker at a time. A first pass gives each candidate up to five minutes of search and each available DRAT proof up to two minutes of replay. Use `--seconds`, `--proof-seconds`, or `--limit` to set different budgets. The runner stops if it saves independently checked evidence for a stronger lower bound. Ctrl+C pauses the queue. Run the same command to continue pending work.

For exact checks without a wall-clock limit, use `run artifacts/tmp/earth-moon-queue --uncapped`. This revisits unresolved entries and reuses their saved evidence. Geometry comes first. The runner moves on when it verifies a nonbiplanarity proof or verifies both a planar split and a colouring with at most nine colours. It stops on an independently verified exact-ten witness, a stronger witness, or an execution or verification error that leaves the current graph unresolved.

```powershell
.\.venv\Scripts\python.exe tools/earth_moon_queue.py status artifacts/tmp/earth-moon-queue
.\.venv\Scripts\python.exe tools/earth_moon_queue.py run artifacts/tmp/earth-moon-queue --retry-unknown --seconds 900
```

A normal pass skips finished attempts, including those marked `UNKNOWN`. The explicit retry pass revisits unresolved attempts and reuses saved Kuratowski constraints, a verified non-nine-colourability proof, or a saved complete split where available. Each retry has its own evidence directory. Point `earth_moon_solver.py verify` at an individual attempt to replay its evidence.

The queue snapshots the labelled graphs and records the repository revision, source paths, exact isomorphism merges, and available planar seeds. The intake scans tracked JSON, JSON Lines, compressed records and inline research-log packets, plus specific documented reconstructions. It filters the archived 271-graph closure, other matched exclusions, and graphs with direct colouring or geometry obstructions. The remaining queue includes both documented open graphs and provisional leads whose latest status could not be established automatically. `inventory-audit.json` records exclusions and unreadable or oversized records. Graphs present only in prose, executable generators, or unsupported archives still need extraction before they can be tested. Build a new snapshot in a fresh directory with `earth_moon_queue.py build PATH`.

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
| `NOT_BIPLANAR` | A checked planar edge-count contradiction, a labelled K9 subgraph, or a replayed refutation of every split. [Repository proof of the K9 exclusion](../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md) |
| `UNKNOWN` | The evidence is incomplete. Inspect the search phase and proof statuses. |
| `ERROR` | The input or evidence could not be processed. |

Keep the entire per-graph output directory when sharing evidence. The `verify` command compares the saved partition with the graph, rechecks the colouring and rotations, regenerates each CNF, and invokes the independent checker on each available trace. Add `--input original.json` to match the bundle against the original labelled graph. Search logs and the saved verdict play no part in replay.

## How the checks work

The colouring search tries greedy DSATUR and then exact SAT. Peeling vertices of degree below the target leaves the target's core. A colouring of that core extends greedily in reverse peel order. The CNF assigns exactly one colour per core vertex and forbids adjacent vertices sharing a colour. The solver fixes an actual clique to distinct colours, which is valid by permuting the palette. SAT models are converted to and checked as full colourings. Glucose exports an ASCII DRAT trace for a negative result.

For the partition, a greedy packing supplies a quick attempt and starting phases. The exact search assigns each edge to one of two layers and uses Euler bounds on each component's layer edge counts. Whenever a layer fails planarity, it adds clauses that forbid the edges of the discovered Kuratowski subdivision from all going in either layer. Each such subdivision is structurally rechecked for a negative result. The final static CNF is solved afresh to generate the trace. For a positive result, the rotation check counts faces and checks Euler characteristic separately for each connected component of each layer.

## Installing from an offline wheel directory

The laptop setup uses Python 3.12, NetworkX 3.5, Python-SAT 1.9.dev15, and six 1.17.0. The wheels for this laptop are in `artifacts/tmp/earth-moon-offline/wheels`. With matching wheels already available, setup is local.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index --find-links artifacts/tmp/earth-moon-offline/wheels "networkx==3.5" "python-sat==1.9.dev15" "six==1.17.0"
```

The laptop's copy of the repository's previously used Windows `drat-trim` is in `artifacts/tmp/earth-moon-offline/drat-trim.exe`. For another installation, pass `--drat-trim` with the path to your checker, set `EARTH_MOON_DRAT_TRIM`, or put `drat-trim` on your PATH. Without the checker the tool can still save traces, colourings, and planar partitions. An unverified trace leaves the corresponding claim unresolved.
