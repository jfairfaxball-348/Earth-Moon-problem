# Discovery engine positive controls, 15 December 2026

These are fifteen **nine-chromatic biplanar graphs** that [the discovery engine](../../../../tools/EARTH_MOON_DISCOVERY.md) built from **random starts**. Nothing was supplied: no seed, no known graph.

They come from the matched K = 8 benchmark:

- 5 strategies × orders 14, 16, 18, 20, 24 × 2 replicates;
- 120 s per lineage;
- 4 workers at below-normal priority, alongside the queue solver's 8;
- engine `discovery-v1`.

This is control evidence for the engine. It is **not** a lower-bound result: nine colours is the known value, and the target is ten.

Each directory holds:

| File | Contents |
| --- | --- |
| `graph.json` | The union. |
| `layers.json` | Two disjoint planar layers with rotation systems. |
| `non8.cnf`, `non8.drat` | The 8-colouring CNF and its DRAT refutation. |
| `coloring.json` | A proper 9-colouring. |
| `certificate.json` | The engine's report. |

Replay with the solver's evidence code only:

```
.venv\Scripts\python.exe validation\lower-bound\discovery\2026-12-15-positive-controls\replay.py --drat-trim artifacts\tmp\earth-moon-offline\drat-trim.exe
```

The replay checks the split and its rotations (`check_split`), regenerates the CNF, checks the DRAT trace with drat-trim, and checks the colouring. On 15 December all 15 passed: biplanar, not 8-colourable, 9-colourable.

## Results by strategy ([bench.json](bench.json))

| Strategy | n = 14 | n = 16 | n = 18 | n = 20 | n = 24 | Proposals/s |
| --- | --- | --- | --- | --- | --- | ---: |
| `random` (flips only) | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 | 12,867 |
| `bank` (colouring bank) | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 | 4,066 |
| `core` (core-aware bank, degree deficit) | 2/2 (42, 109 s) | 0/2 | 0/2 | 0/2 | 0/2 | 4,258 |
| `weighted` (S025 weighted independence) | 1/2 (13 s) | 0/2 | 1/2 (6 s) | 1/2 (2 s) | 0/2 | 5,260 |
| `hybrid` (weighted independence + core-aware bank + deficit) | 2/2 (5, 7 s) | 2/2 (7, 47 s) | 2/2 (13, 63 s) | 2/2 (35, 112 s) | 2/2 (2, 32 s) | 5,370 |

A cell gives the lineages certified out of those run, with each time to certificate.

For comparison, S046's guided generator (core + symmetry) found no 9-chromatic graph within 40 s at any order 13–24 (sessions/S046/CLOSEOUT.md). That was a different engine with a different budget, so this is not a matched comparison.

`hybrid` certified 10 of 10 lineages. In 5 of the 10, heavy independent sets remained when the exact check found the graph not 8-colourable. Those graphs were found by the colouring checks before the weighted-independence (fractional) target was met.

## The graphs

A vertex-minimal core is found by deleting vertices, least degree first, while an exact SAT query still says the rest is not 8-colourable. The cores are not proved critical, and the SAT answers in this step are unchecked.

| Lineage | Strategy | Union n/m | Core n/m | ω | α | Core is K6∨C5 |
| --- | --- | --- | --- | ---: | ---: | --- |
| L0015 | core | 14/71 | 12/58 | 8 | 2 | no |
| L0040 | core | 14/71 | 11/50 | 8 | 2 | yes |
| L0020 | hybrid | 14/70 | 14/70 | 8 | 2 | no |
| L0045 | hybrid | 14/71 | 13/62 | 8 | 2 | no |
| L0030 | weighted | 14/68 | 14/68 | 8 | 2 | no |
| L0021 | hybrid | 16/82 | 16/82 | 8 | **3** | no |
| L0046 | hybrid | 16/83 | 16/83 | **7** | 2 | no |
| L0022 | hybrid | 18/94 | 18/94 | 8 | **3** | no |
| L0047 | hybrid | 18/95 | 16/81 | 8 | **3** | no |
| L0032 | weighted | 18/91 | 11/50 | 8 | 2 | yes |
| L0023 | hybrid | 20/106 | 13/63 | 8 | 2 | no |
| L0048 | hybrid | 20/107 | 13/64 | 8 | 2 | no |
| L0008 | weighted | 20/107 | 20/107 | 8 | **3** | no |
| L0024 | hybrid | 24/132 | 17/89 | 8 | **3** | no |
| L0049 | hybrid | 24/129 | 16/80 | 8 | 2 | no |

- **Cores:** there are 14 distinct cores by Weisfeiler–Lehman hash.
  - Two are K6∨C5 (Sulanke's graph).
  - Six have independence number 3. That matters because a ten-colour example must have α ≥ 3 (Szeider: biplanar graphs with α ≤ 2 are nine-colourable).
  - One has clique number 7.
- **Earlier pilots:** they found a 12/57 core that matches Agent B's `lower-bound/agent-b/2026-12-10-opposed-rim-caps/switch-1257.json` by hash, and 14/69 and 14/68 cores that match none of the 1,294 harvested seeds.
- **Novelty:** hash comparisons do not establish novelty. No claim is made that any of these graphs is new.
