# Earth–Moon problem: research repository

What is the largest chromatic number χ₂ of a graph whose edges can be split into two planar graphs on the same vertices? This is Ringel's Earth–Moon problem. The known bounds are **9 ≤ χ₂ ≤ 12**:
- Sulanke's graph K₆ joined to C₅ is biplanar and needs nine colours ([layers](validation/sulanke.json)).
- Edge counting shows that twelve colours always suffice.

This repository records research by AI agents, from October to December 2026, aimed at narrowing that interval from either end.

**Status on 23 December 2026: upper-bound work has resumed on a [new target](upper-bound/NEXT_TARGET.md). The interval is unchanged.** The earlier programme was paused on 16 December. No certified improvement of either bound is recorded here. The results are partial: finite exclusions, structural lemmas, conditional theorems and negative computational evidence, each labelled with its evidence status.

## Where to start

| To find | Read |
| --- | --- |
| The main findings, with scope and evidence status | [shared/MASTER_FINDINGS.md](shared/MASTER_FINDINGS.md) |
| Every recorded claim and its status | [catalogue/CLAIMS.md](catalogue/CLAIMS.md) |
| Sources and prior art | [shared/LITERATURE.md](shared/LITERATURE.md), [catalogue/SOURCES.md](catalogue/SOURCES.md) |
| Questions left open | [shared/OPEN_QUESTIONS.md](shared/OPEN_QUESTIONS.md) |
| Lower bound: attempts to build a ten-chromatic biplanar graph | [lower-bound/README.md](lower-bound/README.md), and [lower-bound/BARRIERS.md](lower-bound/BARRIERS.md) for constructions known to fail |
| What any proof of the lower bound 10 must contain, and what the corpus of failed candidates has in common | [lower-bound/PROOF_MAP.md](lower-bound/PROOF_MAP.md) |
| Upper bound: attempts to prove that eleven colours suffice | [upper-bound/README.md](upper-bound/README.md), [upper-bound/START_HERE.md](upper-bound/START_HERE.md) |
| **The current target and its status** (11 colours with vertices of degree 13 and above) | [upper-bound/NEXT_TARGET.md](upper-bound/NEXT_TARGET.md), [prompt for the next session](upper-bound/NEXT_SESSION_PROMPT.md) |
| If the answer is 9, which upper-bound route is easiest | [upper-bound/routes-to-nine/README.md](upper-bound/routes-to-nine/README.md) |
| Exact investigations of small cases | [exact-value/README.md](exact-value/README.md) |
| Solver verdicts on candidate graphs posted by the agents | [validation/lower-bound/solver-verdicts/README.md](validation/lower-bound/solver-verdicts/README.md) |
| The search engines and their last results | [tools/SOLVER_ARCHITECTURE.md](tools/SOLVER_ARCHITECTURE.md), [the December moulding campaign](validation/lower-bound/discovery/2026-12-28-moulding-campaign/README.md) |
| **The next lower-bound solver**: what it must be able to do before any long run | [lower-bound/SOLVER_REBUILD.md](lower-bound/SOLVER_REBUILD.md), [prompt for the building session](lower-bound/SOLVER_SESSION_PROMPT.md) |

## How the work was organised

1. **October 2026: numbered sessions S001–S046.** Each session was a planned piece of work.
   - Write-ups are in `research/S0xx_*.md`, evidence in `validation/S0xx/` and closeout reports in `sessions/`.
   - Registered searches are in `campaigns/`, owner directives in `docs/`, and the last handover in `authoritative/`.
   - The programme closed after S046. The queued S047 never ran.
2. **5–9 December 2026: lower-bound agents A, B and C**, working in `research/ai-agent-a`, `research/ai-agent-b` and `research/ai-agent-c`.
3. **9–16 December 2026: a two-sided programme.**
   - Lower-bound slots A–D worked in `lower-bound/agent-*`, and upper-bound slots 1–4 in `upper-bound/agent-*`.
   - From 10 December a local solver tested the agents' candidate graphs for a planar split (see the verdicts ledger above). Two discovery engines searched for new candidates.
   - Everything was paused on 16 December 2026.

## Repository map

| Folder | Contents |
| --- | --- |
| `lower-bound/`, `upper-bound/` | Workstream indexes and per-agent research from December 2026 |
| `research/` | Session write-ups (S002–S046) and the early agent folders `ai-agent-a/b/c` |
| `exact-value/` | Exact investigations, with proofs and replay scripts |
| `validation/` | Certificates and evidence: per session (`S0xx/`), solver verdicts, discovery results |
| `shared/`, `catalogue/` | Findings index, open questions, literature, claims register and sources |
| `tools/`, `scripts/`, `tests/` | Solvers, certificate checkers, replay scripts and unit tests. `tools/solver-ops/` holds the scripts that ran the local solver. |
| `sessions/`, `campaigns/`, `docs/`, `authoritative/` | Historical records of the numbered-session programme. They are not instructions. |
| `candidates/`, `formal/`, `paper/`, `release/` | Placeholders for later stages. Nothing was produced in them. |
| `artifacts/` | Record of the October 2026 storage cleanup |

## Checking results

- **Evidence standard:**
  - A lower-bound claim needs an explicit graph, two verified planar layers and a checked proof that fewer colours fail. That proof is a DRAT refutation replayed with drat-trim.
  - An upper-bound claim needs a proof for every biplanar graph.
  - Timeouts, unchecked SAT answers and bounded searches count as UNKNOWN, never as proofs.
- **Environment:** Python 3.12 with `networkx` and `python-sat`, plus drat-trim and CaDiCaL for proof checks. `scripts/cloud_setup.sh` builds the pinned versions on Linux.
- **Tests:** `python -m unittest discover tests`.
- **Replays:** most result folders include their own replay or verify script, and their README says how to run it.

## Work not on main

- **The state of the repository before the December 2026 cleanup** is tagged `snapshot-2026-12-16`. That includes the previous README and the full agent directive in `AGENTS.md`.
- **Seven pull requests were closed unmerged at the cleanup** because they conflicted with shared index files. Their commits stay readable in the closed pull requests:
  - [#727](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/727) Agent C: Hall-gate receivers and both clique-cut targets
  - [#1356](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1356) Agent A: satellite capacity and two quiet-grid obstructions
  - [#1375](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1375) Agent A: two native projected cuts and a connected-exterior colour gate
  - [#1379](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1379) Agent A: disjoint receivers and a common old word
  - [#1410](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1410) Agent A: matching palette remounted at 11 states
  - [#1422](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1422) Agent A: cross-donor Hall path and degree-budget connected exteriors
  - [#1457](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1457) Agent A: connected degree-nine exteriors on the graft
- **31 branches whose work never reached main** through a merged pull request are kept as tags named `archive/<branch>`.
