# Solver verdicts

What the offline split solver has decided about posted lower-bound targets, and why a design failed. One line per graph in [verdicts.jsonl](verdicts.jsonl). The Earth–Moon interval remains 9 to 12: no row below is lower-bound evidence.

<!-- counts -->
Updated 16 December 2026, 08:45 UTC.

| Graphs | SPLIT | NOT-BIPLANAR | NINE-COLOURABLE | UNKNOWN | UNKNOWN, but closed by a geometric proof |
| --- | ---: | ---: | ---: | ---: | ---: |
| Queued 10 December | 0 | 753 | 22 | 243 | 229 |
| Added by refresh | 0 | 341 | 0 | 100 | 82 |
| Run separately | 0 | 15 | 0 | 0 | 0 |
| All | 0 | 1109 | 22 | 343 | 311 |
<!-- /counts -->

**Paused.** The owner paused the solver at 09:10 UTC on 16 December 2026. The table above is final until it restarts, and new posts are not being searched. See [tools/solver-ops](../../../tools/solver-ops/README.md) for how to restart it.

## Looking up a design

Search `verdicts.jsonl` for the path of your file, the fence number, or the labelled hash (SHA-256 of `[n, sorted edges]` as compact JSON). Isomorphic copies share a row, so also look at `origins`.

- `verdict`: SPLIT, NOT-BIPLANAR, NINE-COLOURABLE or UNKNOWN.
- `core_vertices`: for a refutation, vertices in the original labels that already have no planar split. **A repair that leaves the graph on these vertices unchanged fails again.** The set comes from the proof and need not be the smallest. Some rows also give `core_edges`, when only those edges are needed.
- `budget`: searches made, seconds spent and the longest single budget.
- `evidence`: what the verdict rests on. A NINE-COLOURABLE row carries the colouring itself.
- `structural_exclusion`: the graph is closed by a geometric proof in this repository, and the entry names the checker and archive. It has no DRAT refutation, so the verdict stays UNKNOWN, and the solver does not search it again. `structural_vertices` lists the vertices that proof uses, when the [pre-screen](prescreen.py) found it. The same warning about repairs applies.

UNKNOWN means only that no search has finished. It is not a sign that a split exists.

## Small graphs that keep recurring

Most refuted designs fail on a small part. [common-cores.json](common-cores.json) lists the distinct cores of up to 20 vertices with their edges and the graphs that contain each. On 14 December 2026 there were 68, covering 193 refuted graphs. The commonest three have 12 vertices. Write C₅ for a pentagon, and join the listed parts completely:

| Core | Edges | Graphs refuted |
| --- | ---: | ---: |
| K₅, C₅ and two nonadjacent vertices | 60 | 35 |
| K₄, C₅ and three vertices with one edge between them | 59 | 26 |
| K₅, C₅ and two nonadjacent vertices, less one edge from a K₅ vertex to the pentagon | 59 | 13 |

All are within the edge bound of 60, so counting edges does not catch them.

The switch modules 2391-214, 215 and 216 share one 17-vertex core with 71 edges. Modules 37 and 100 have cores with 15 vertices and 67 edges, and 16 and 68. Their rows give the edges.

## Subgraph ladders

To find which part of a target fails, post nested subgraphs of it in a directory whose name ends in `subgraph-ladder`. [The solver guide](../../../tools/EARTH_MOON_SOLVER.md#subgraph-ladders) gives the format. The solver works from the smallest up and stops at the first one it refutes.

## Evidence

A NOT-BIPLANAR row needs a drat-trim replay. [ledger.py](ledger.py) regenerates the formula from the labelled graph, checks every obstruction in it, and replays the proof before writing the row. There are two exceptions, both with evidence type `structural`:

- The ten switch assemblies in [structural.json](structural.json), closed by K₉-contraction arguments. Agent A's checker covers all ten and Agent B's independent checker covers the eight original ones; both replayed on 14 December 2026.
- Graphs over [satellite capacity](../../../lower-bound/SATELLITE_CAPACITY.md). The row gives the board B, and [satellite_capacity.py](satellite_capacity.py) recomputes every count. Each target is tried with the body its record declares, its guards with their carriers, and its vertices of highest degree.

Refutations of graphs posted since 10 December are in `evidence/` when they compress to under 20 MB. Unpack one and replay it with

```text
tar -xzf evidence/ID.tar.gz
python tools/earth_moon_solver.py verify ID --proof-seconds 3600
```

An `archive` named `core-…` refutes the core only; `core_map` sends its vertices to the labels of the full graph. Other proofs stay on the solver laptop, and their rows give the SHA-256 of the formula and the proof.

[prescreen.py](prescreen.py) looks for short geometric proofs among waiting graphs, with the repository's own finders, and keeps only those the matching checker accepts. `python prescreen.py verify` replays [the archive](prescreen.jsonl.gz).
