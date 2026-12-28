# Moulding campaign: guide

> **Ended on 28 December 2026.** It found no ten-colour graph. Its score turned out to rank dead ends above near-answers, so do not start it again as it is. See the [results](../validation/lower-bound/discovery/2026-12-28-moulding-campaign/README.md) and the [brief for the next solver](../lower-bound/SOLVER_REBUILD.md).

A search for a biplanar graph that needs ten colours, made to run for days on one machine. It never leaves the set of biplanar graphs: every state is a pair of sphere triangulations on the same vertices, and the moves are edge flips. Method and first measurements: [moulding prototype](../validation/lower-bound/discovery/2026-12-22-moulding-prototype/README.md).

| File | Role |
| --- | --- |
| [native/earth_moon_mould.cpp](native/earth_moon_mould.cpp) | The engine. The score is the exact number of K-colourings left. |
| [earth_moon_campaign.py](earth_moon_campaign.py) | The manager: jobs, archive, resume, certification. |
| [earth_moon_mould.py](earth_moon_mould.py) | Certifies engine output by hand and writes start files. |
| [data/earth_moon_campaign_seeds.json](data/earth_moon_campaign_seeds.json) | Hand-built hard starts, cut to their cores. |

## What it does

- **wander** (about 35% of jobs): from a nine-chromatic union with χ_f ≤ 8, flip a few edges and mould back to another one.
- **climb** (about 57%): from an archived pair, sometimes with one more vertex, reduce the number of nine-colourings.
- **fresh** (about 8%): the same from a random pair, as a control.

The archive keeps up to 300 hard unions per order and the 25 best climbs per order and fractional band (χ_f ≤ 8, 8–8.5, 8.5–9, 9 and over). Repeats are recognised by Weisfeiler–Lehman hash: different hashes mean different graphs, and equal hashes are treated as repeats.

## Commands

Use `.venv/bin/python` on Linux and `.\.venv\Scripts\python.exe` on Windows.

```
python tools/earth_moon_campaign.py build
python tools/earth_moon_campaign.py check --drat-trim PATH
python tools/earth_moon_campaign.py run HOME --hours 96 --workers 12 --drat-trim PATH --detach
python tools/earth_moon_campaign.py status HOME
```

- **Stop:** create a file called `STOP` in HOME. Running jobs finish first (at most about two minutes with the default job length). Delete the file before resuming.
- **Resume:** give the same `run` command again. The archive is kept, and `--hours` starts afresh. `--colours`, `--min-n`, `--max-n`, `--job-seconds` and `--no-seeds` are fixed when HOME is created.
- **Control run:** `--colours 8 --no-seeds` asks whether the search finds hard nine-chromatic unions from random maps.
- **Memory:** at most about 130 MB per worker, plus the manager.
- **Windows build:** `native/build_mould.bat`, with the Visual Studio 2022 Build Tools.

## Files in HOME

| File | Contents |
| --- | --- |
| `report.json` | Current totals, rewritten every 20 seconds. Its age shows whether the run is alive. |
| `history.jsonl` | The totals once an hour. |
| `pool.jsonl` | The archive. |
| `hits/` | Every union the engine found to have no K-colouring, with its certificate. |
| `failures.log`, `supervisor.log` | Jobs that ended badly, and the manager's messages. |
| `BREAKTHROUGH.json` | A ten-chromatic candidate whose planar layers and DRAT refutation both checked. The run stops. |
| `UNCERTIFIED.json` | The engine reported a target hit that did not certify. The run stops. This is a bug or a timeout, not a result. |

A breakthrough still has to be checked by an independent tool before anyone claims it: see [docs/CERTIFICATE_POLICY.md](../docs/CERTIFICATE_POLICY.md).

## Reading the results

- **`fewest_colourings_left`** was the progress measure: the lowest count for each order and band. Zero is success. In the campaign it mostly measured filler points, which triple the count and change nothing else, so a falling number does not mean progress.
- **`wander finds, new`** and `finds_by_seed` show whether the known hard graphs lead to new ones.
- **`too heavy to count`** should stay small beside the number of jobs. If it does not, lower `--max-n`.
- **A failed search proves nothing.** It is not evidence that nine colours suffice.

## Known limits

- **Size:** exact counting is practical up to about 24 vertices. Of the 61 recorded hard graphs, 46 have cores of 27 vertices or more and are left out.
- **Score:** the count does not lead reliably to the hard class from random starts. See the control result in [the campaign tests](../validation/lower-bound/discovery/2026-12-22-moulding-prototype/README.md#campaign-tests).
