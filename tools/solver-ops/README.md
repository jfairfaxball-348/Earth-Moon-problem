# Solver operations scripts (archived 16 December 2026)

These are copies of the scripts that ran the local solver routine from 10 to 16 December 2026. The live copies sit in `artifacts/tmp/`, which git ignores. They are kept here so the routine can be restarted on any machine.

The routine was paused by the owner at 09:10 UTC on 16 December 2026. The state at the pause, the results and the known issues are in [validation/lower-bound/discovery/2026-12-16-hard-control-and-pause](../../validation/lower-bound/discovery/2026-12-16-hard-control-and-pause/README.md). How everything works is in [SOLVER_ARCHITECTURE.md](../SOLVER_ARCHITECTURE.md), sections 11–13.

## First: recreate the solver worktree

`daily.py`, `run-ladders.py` and the discovery registry (`active.json`) run the tools from a separate git worktree at `artifacts/tmp/intake-worktree`. That worktree was removed in the December 2026 cleanup. Recreate it before restarting anything:

```
git worktree add artifacts/tmp/intake-worktree -b solver-intake origin/main
```

## Queue solver (`queue/`, copy to `artifacts/tmp/earth-moon-queue/`)

| Script | Purpose |
| --- | --- |
| `launch-rounds.py` | Runs the queue detached, in rounds of 60 s, 5 min, 30 min, 2 h, 8 h and then doubling, with 8 workers. It restarts after crashes (at most 3 an hour) and logs to `rounds-run.log`. |
| `daily.py` | The daily update. It pulls main, stops the runner, refreshes and pre-screens the queue, syncs the engine copy, restarts the runner, starts posted `*subgraph-ladder` folders, rebuilds the ledger in `validation/lower-bound/solver-verdicts` and pushes without force. |
| `checkin.py` | Read-only health report. It shows the round, verdict counts, what was refuted since the last check, and any lower-bound evidence. |
| `run-ladders.py` | Runs the subgraph ladders posted by agents, smallest first. |
| `launch-local.py`, `run-place.py`, `run-side.py`, `scan-place.py`, `share-proofs.py`, `near_misses.py`, `droppable_edges.py` | Older one-off helpers, kept for reference. |

The queue itself (`queue.json`, `results.json`, `attempts/`, the engine copy in `engine/tools` and saved cuts) is only on the machine that ran it. The verdicts are public in the ledger.

To resume on that machine, from the repository root:

```
Remove-Item artifacts\tmp\earth-moon-queue\STOP
Start-Process -WindowStyle Hidden .\.venv\Scripts\pythonw.exe artifacts\tmp\earth-moon-queue\launch-rounds.py
.venv\Scripts\python.exe artifacts\tmp\earth-moon-queue\checkin.py
```

Saved cuts let interrupted searches carry on from where they stopped.

## Discovery engines (`discovery/`, copy to `artifacts/tmp/earth-moon-discovery/`)

| File | Purpose |
| --- | --- |
| `checkin.py` | Hourly report on the move-engine campaigns and synthesis runs listed in `active.json`. With `--act` it resumes a campaign whose supervisor died (at most 3 times a day) and renews one that reached its deadline. It does nothing while a breakthrough or uncertified hit is recorded. |
| `active.json` | The registry at the pause: `c9-seeded`, `c9-random` and `c8-control`, plus two synthesis runs. |

To resume a move-engine campaign from its checkpoints:

```
Remove-Item artifacts\tmp\earth-moon-discovery\c8-control-20261215\STOP
.venv\Scripts\python.exe tools\earth_moon_discovery.py resume artifacts\tmp\earth-moon-discovery\c8-control-20261215 --hours 8 --detach
```

Don't resume `c9-seeded` until its hang is understood. See the known issues in the results README.

Synthesis runs keep no checkpoint. Their learned clauses are lost when they stop, so start a new run with `tools/earth_moon_synthesis.py run` (usage in SOLVER_ARCHITECTURE.md section 12).

## Scheduled check-ins

The hourly report, the daily update (07:41) and the weekly report (Mondays 10:17) ran as Claude Code session jobs. They were cancelled at the pause. To restart them, ask for them again: run `checkin.py` from both folders hourly, `daily.py` daily, and `validation/lower-bound/solver-verdicts/weekly.py` weekly.

Owner rules that applied:
- local only, with no GitHub Actions;
- ordinary non-force commits;
- never edit other agents' files;
- 8 queue workers and 8 discovery workers;
- treat any SPLIT or `LOWER-BOUND-EVIDENCE.json` / `BREAKTHROUGH.json` as candidate evidence, replay it independently and tell the owner first.
