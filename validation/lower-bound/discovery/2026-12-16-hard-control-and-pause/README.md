# Discovery engines: 24-hour results, hard-control certificates and pause (16 December 2026)

The owner paused all local solver activity at about 09:10 UTC on 16 December 2026. This folder records what the two discovery engines found in their first 24 hours and what anyone resuming needs to know. The queue solver's verdicts are in [solver-verdicts](../../solver-verdicts/README.md). How each part works and how to restart it is in sections 11–13 of [tools/SOLVER_ARCHITECTURE.md](../../../../tools/SOLVER_ARCHITECTURE.md).

## Headline

No lower-bound evidence. No candidate ten-chromatic biplanar graph was found.

| Run | Colours | Time | Certificates | Hardest graph |
| --- | ---: | --- | ---: | --- |
| `c9-seeded` (move engine, 4 workers, 12 seeds) | 9 | 22.6 h | 0 | 25/137, coloured by tabu after 0.4% of its budget |
| `c9-random` (move engine, 2 workers) | 9 | 9 h, then paused for the redesign | 0 | 34/185, coloured after 0.14% of the budget |
| `c8-control` (move engine, `floor`/`core` only) | 8 | 22.6 h | 0 of 12 lineages | 20/102, coloured after 13% of the budget |
| `synth-hard-random` (synthesis, 20 random points, `--fold 2`) | 8 | 12.4 h, 1.17 M unions | 0 | — |
| `synth-hard-seeded` (synthesis, repair around 36 seeds, `--fold 2`) | 8 | 11.5 h, 2.61 M unions | 3 | the three below |

## What the results say

1. **The move engine only finds fractionally certified graphs.** Its 26 distinct nine-chromatic finds at eight colours (positive controls) all have χ_f = 17/2 or 25/3, so χ_f > 8. With the weighted-independence term removed (`c8-control`) it found nothing in 22.6 hours. A ten-chromatic biplanar graph would need χ > χ_f, assuming χ_f ≤ 9 for biplanar graphs (F9, a conjecture), so the engine as built is aimed at the wrong class.
2. **Hand-built donors are the right class.** Of the 721 harvested seeds with n ≤ 37, 61 have χ_f ≤ 8, with values 8, 47/6, 31/4 and 159/20. All 61 are other agents' constructions, mostly Agent B's. The full table is [seed-fractional.json](seed-fractional.json). Each seed's non-8-colourability is as recorded by its source; the harvest re-checked it by SAT without a replayed proof.
3. **Synthesis can perturb such graphs but not yet discover them.**
   - Around seeds it certified three new nine-chromatic biplanar graphs with χ_f = 8 exactly.
   - Each is a near variant of its seed: its smallest 9-colour core is the seed's graph with one or two edges changed.
   - From random point sets it found none in 1.17 million unions.

## The three hard-control certificates

These are eight-colour control results (the known lower bound is already nine). They are not lower-bound evidence.

| Folder | n | m | Layers | Seed | Core found by the engine | χ_f |
| --- | ---: | ---: | --- | --- | --- | ---: |
| `21-108-1319269` | 21 | 108 | 57 + 51 | S058 (21/99, Agent B) | 21/99: S058 with one edge swapped | 8 |
| `29-149-1581989` | 29 | 149 | 81 + 68 | S462 (29/138, Agent B) | 20/98, one edge outside S462 | 8 |
| `23-120-2156108` | 23 | 120 | 63 + 57 | S779 (23/116, Agent B) | 21/99, two edges outside S779 | 8 |

- The cores match none of the 1,294 harvested seeds up to isomorphism.
- The cores were found by unchecked SAT deletion. Only the full graphs are certified.
- Seed sources are listed in [seed-fractional.json](seed-fractional.json), and the finds are in [finds.json](finds.json).

Each folder holds:
- `graph.json` and `layers.json` (with rotation systems);
- `non8.cnf` and `non8.drat` (the 8-colouring refutation);
- `coloring.json` (a 9-colouring);
- `fold-colouring.json` (a 2-fold 16-colouring, so χ_f ≤ 8);
- `certificate.json`.

Replay all three independently:

```
python validation/lower-bound/discovery/2026-12-16-hard-control-and-pause/replay.py --drat-trim PATH/drat-trim.exe
```

Replayed on 16 December 2026: every check passed for all three. That covers planar layers, a VERIFIED DRAT proof, 9 colours, a valid fold colouring and exact χ_f = 8.

The earlier seeded run (`synth-hard-seeded-20261215-b`) also certified three graphs, but each was its seed plus a few edges. That led to the fix in commit 8b84f830, where a seed's own edge set is excluded. Those three are not kept here.

## Known issues for anyone resuming

- **`c9-seeded` hang.** Lineages L0001, L0005, L0013 and L0017 stopped saving at about 1,012 s into a slice on 15 December (13:05–14:56 UTC), with n = 96–108, strategy `core` after one switch. They kept their CPUs busy without progress for about 18 hours and ignored `STOP`, so they were killed at the pause.
  - Their last checkpoints (`state.json`) are intact.
  - The cause is not found: it is not the bounded kick loop. Reproduce from one of those `state.json` files with a stack dump before resuming the campaign.
  - The hourly check-in counted live processes, not checkpoint age, so it did not notice. A check on `progress.json` age would.
- **Synthesis novelty.** Excluding only the seed's full edge set lets the engine find one-edge swaps. A minimum distance from the seed (or from each found core) is the next change if synthesis is run again.
- **Discovery check-in.** Synthesis finds were listed as new every hour because of a path-separator mismatch. This was fixed on 16 December in the copy under [tools/solver-ops](../../../../tools/solver-ops/README.md).
