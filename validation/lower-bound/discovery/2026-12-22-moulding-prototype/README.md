# Moulding prototype: exact colouring counts as the score (22 December 2026)

No lower-bound evidence. Every find below is an eight-colour control: it needs nine colours, which is already known to be possible.

**Method.** [tools/native/earth_moon_mould.cpp](../../../../tools/native/earth_moon_mould.cpp) holds two sphere triangulations and flips edges in them, so every state is biplanar. The score is log(1 + the exact number of partitions into at most K independent sets). For each state it also counts how often every pair shares a class. A flip that adds ab and drops uv leaves

    N - same(ab) + (partitions of G + ab - uv with u and v together)

so most flips are refused without a recount. With `WALL` 1, unions with χ_f > K are refused, which leaves only the hard class described in the [16 December results](../2026-12-16-hard-control-and-pause/README.md).

**Results at K = 8** (one core per run, 4-core cloud container):

| Run | Outcome |
| --- | --- |
| 14 vertices, random start, no wall | about 3 nine-chromatic unions a second; χ_f = 17/2 on the two certified |
| 14 vertices, every move accepted (no score) | 0 in 20 s |
| 21/108 hard control after 2, 3 or 5 random flips, wall on, 24 s each | 6 of 17, 2 of 12 and 1 of 13 starts reach a union with χ_f = 8 |
| 20–21 vertices, random start, wall on, 4 × 540 s | **0 in 216 starts**; the lowest counts were 16 (n = 20) and 32 (n = 21) |

- **Repairs:** the nine unions in `repairs.jsonl` were all certified (planar layers, drat-trim VERIFIED, exact χ_f); see `certified.txt`. One equals the starting union. The others differ from it by 3 to 17 edges. They have not been compared up to isomorphism, except that the first has an edge-minimal core with 104 edges, not the starting graph's 99.
- **From scratch:** the prototype does not discover the hard class. This is a failed search, not evidence that there is nothing to find.

**K = 9 pilot** (50 s each, random starts, no wall): lowest counts 1,830 at n = 17, 16,128 at n = 19 and 984,982 at n = 21. These runs were too short to show a floor. At n = 23 the first count of a random pair did not finish in two minutes, so exact counting needed a better vertex order (added afterwards; see below).

**Replay:**

```
g++ -O3 -march=native -std=c++17 -o mould tools/native/earth_moon_mould.cpp
./mould run k=8 start=start-21.txt kicks=2 temp=0.1 wall=1 stall=5000 hits=999 seconds=24 seed=2 > hits.jsonl
python tools/earth_moon_mould.py certify hits.jsonl OUT --drat-trim PATH
python -m unittest tests.test_earth_moon_mould
```

The engine has since become faster and changed its command line, so a replay will not give the same list. Runs stop on wall time, so the number of hits depends on the machine. `start-21.txt` is the 21-108-1319269 certificate with its layers completed to triangulations.

## Campaign tests

The prototype became a long-running campaign: [guide](../../../../tools/EARTH_MOON_CAMPAIGN.md). All tests ran on the same 4-core container.

- **Faster counting:** a new vertex order cut the nine-colouring count from 12.3 s to 0.5 s on S347 (23 vertices) and from 0.34 s to 0.01 s on S058, with equal results. Exact counting is now practical to about 24 vertices.
- **Starts:** the 61 recorded hard graphs were cut to vertex-minimal cores. 13 records gave 11 distinct usable starts of 20 to 22 vertices. 46 have cores of 27 or more vertices, and 2 had no filling with χ_f ≤ 8 in 200 tries.
- **Control (K = 8, random maps only, 30 minutes, 4 workers):** 0 hard unions in 176 jobs and 123 million recounts; 25,779 easy ones were refused. The archive does not repair the from-scratch weakness. Report: `campaign-control-report.json`.
- **Main configuration (K = 9, seeded, about 9 minutes, 4 workers):**
  - 94 new nine-chromatic unions with χ_f = 8 (different by Weisfeiler–Lehman hash) from 9 of the 11 starts. A random draw of 20 (with possible repeats) was certified in full: all 20 passed.
  - Fewest nine-colourings left: 9,192 at n = 19, 26,028 at n = 20, 96,480 at n = 21, 159,840 at n = 22, 891,648 at n = 23. No ten-chromatic union.
  - The two failed jobs in `campaign-test-report.json` were killed by the stop file; jobs now finish normally on STOP.
  - The totals in the report miss a few finds because the run was killed once on purpose; `campaign-test-pool.jsonl` is complete.
- **Not tested:** the Windows build with the real Microsoft compiler, and starting in the background on Windows.
