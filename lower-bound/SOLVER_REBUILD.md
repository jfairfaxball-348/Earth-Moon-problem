# Brief for the next lower-bound solver

*28 December 2026. Nothing here is evidence about the answer: 9 ≤ χ₂ ≤ 12 stands, and nobody knows whether a ten-colour biplanar graph exists.*

Five search engines have been built here. None of them can find the general kind of hard nine-colour graph from scratch, although hundreds are known, and the longest runs were started anyway. This page collects what they taught, the tests the next solver should pass before any long run, and ideas that have not been tried. The [prompt for the building session](SOLVER_SESSION_PROMPT.md) goes with it.

## Words used here

| Word | Meaning |
| --- | --- |
| Map | Two planar layers on the same points, normally two sphere triangulations. Its union is always biplanar. |
| Count, T₉ | The number of nine-colourings left, up to swapping colours. Zero is an answer. |
| One colour down | The same search with eight colours in place of nine. Answers are known, so a solver can be marked on it. |
| Easy, hard | An answer one colour down is easy if its fractional chromatic number χ_f is above 8, hard if χ_f ≤ 8. Conjecture F9 says that no biplanar graph has χ_f above 9, so a ten-colour answer would be hard. Only hard answers are a fair test. |
| Universal point | A point joined to all the others. |
| Filler point | A point whose six neighbours are all joined to each other. It triples the count and changes nothing else. |
| Matching share | For two unjoined points, the share of the remaining colourings in which they have the same colour. At 1, joining them finishes the job. |
| Missing edges, β | The fewest edges to leave out so that the rest fits in two planar layers. |

## What each engine could do

All results are one colour down, for hard answers, from random starts.

| Engine | Result | Lesson |
| --- | --- | --- |
| [Discovery](../tools/EARTH_MOON_DISCOVERY.md), 15 Dec | Easy answers only; hard control 0 of 12 in 22.6 hours | It is drawn to easy answers |
| [SAT synthesis](../tools/SOLVER_ARCHITECTURE.md#12-fractional-diagnosis-and-the-synthesis-engine-earth_moon_synthesispy), 15 Dec | 0 in 1.17 million graphs; three near-copies when given a known answer | Whole-graph SAT is too slow as the main loop |
| [`frac_anneal`](../validation/lower-bound/flip-annealing/README.md), 22 Dec | 2 successes in 439 restarts of 40 to 60 s at 18 points, both with a universal point | Forbidding easy states removes easy finds but does not lead to hard ones |
| [`apex_anneal`](../validation/lower-bound/flip-annealing/README.md#second-engine-the-positive-control-passes), 22 Dec | **62 of 80** restarts of 20 s, for graphs with two universal points only | Put a price on broken rules instead of forbidding them (the forbidding version got 0 of 46), and keep the list of colourings instead of recounting |
| [Moulding](../validation/lower-bound/discovery/2026-12-28-moulding-campaign/README.md), 22–28 Dec | 0 of 216 starts and 0 of 176 jobs; from a known answer it finds hundreds of others | Moving among hard graphs is easy. Getting in from outside is the problem |

**No engine has found a hard graph without a universal point from a random start.** That is the ability to build. A ten-colour answer has at most two universal points, and the shapes that have them leave the least room (see below).

## What the moulding campaign showed

Details and scripts are in the [campaign results](../validation/lower-bound/discovery/2026-12-28-moulding-campaign/README.md).

1. **The fewest colourings left is a misleading score.**
   - A map one to three flips from a hard answer has thousands of eight-colourings left. A dead end has about 36. In only 6 of 3,824 comparisons at equal size did the near-answer have the lower count.
   - The dead ends sit next to easy answers. At nine colours those would have χ_f above 9, which F9 says cannot fit in two layers.
   - This fits a proved fact: no biplanar graph has exactly one nine-colouring, so a forced pair cannot come from squeezing the count down to one ([route B](PROOF_MAP.md#route-b-the-kempe-lemma-for-forced-pairs)).
2. **A better signal, not yet used in a search:** the largest matching share, counting only pairs whose joining keeps χ_f within the limit.
   - It ranks near-answers above dead ends in 92% of the same comparisons.
   - It rises steadily over about 20 flips, from 0.59 to 1.
   - Filler does not change it, and it can be compared across sizes.
3. **The count at nine colours measured mostly filler.** The best maps were a known 13-point graph with filler, or little better. A ten-colour graph has a part of at least 19 points with nine neighbours each inside it. No climb map had such a part with more than 13 points.
4. **Drawing a given graph is fast.** `beta_anneal` split 300 of 300 hard graphs with 17 to 22 points into two layers from scratch, in 0.7 s typically. A search over graphs, with the drawing as the test, is therefore realistic. No engine here has worked that way.
5. **The hard region hangs together.** 283 of the 994 library graphs were reached from more than one of the 11 starts.

**Two mistakes to avoid**
- **Trusting the score.** Three times now (S045, the discovery engine, this campaign) the score rewarded graphs that could not need ten colours, and nobody looked until late. Inspect the best states themselves, early.
- **Building on an old branch.** The campaign's branch had missed five days of work on `main`, which already described the filler effect and a better engine. Read the newest work first.

## What a ten-colour answer must look like

- **Size:** at least 19 points (CLM-0165, unreviewed hand proof). Unrefereed work claims at least 21 (SRC-0047).
- **Neighbours:** at least nine for every point of the part that matters (CLM-0147).
- **Cliques:** no nine points all joined to each other. Some three points are mutually unjoined (Szeider 2026).
- **Universal points:** at most two. CLM-0139 rules out three from 20 points on. At 19 points the edge count would leave only Ore graphs, and none has the right size. Nobody else has checked that last step.
- **Edges:** at least (44n − 35)/9 by Kostochka–Yancey and at most 6n − 12. The gap between the two is the room for an answer:

| Points | 19 | 20 | 21 | 22 | 23 | 24 | 26 | 28 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| No universal point | 13 | 14 | 15 | 16 | 17 | 18 | 20 | 23 |
| One | 8 | 9 | 9 | 10 | 11 | 11 | 13 | 14 |
| Two | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 |

The sparsest hard graphs known one colour down use 17 edges above their own minimum at 18 points, 16 at 19, 13 at 20 and 10 at 21. As a guess, not a proof, that favours graphs with no universal point at about 22 to 26 points.

[PROOF_MAP.md](PROOF_MAP.md) has the full list of conditions and [BARRIERS.md](BARRIERS.md) the constructions known to fail. The [upper-bound work](../upper-bound/NEXT_TARGET.md) adds limits on what a smallest counterexample can contain.

## Tests to pass before any long run

Fix the pass marks before running the tests. The marks below are suggestions. Keep some graphs and seeds aside for the final marking, and never tune on them.

| # | Test | Best so far | Suggested mark |
| ---: | --- | --- | --- |
| 1 | **Exactness.** Counts match brute force, and every find passes separate code with a DRAT proof | Moulding passes | All |
| 2 | **The score points the right way.** Near-answers rank above dead ends (`landscape.py walks`), using dead ends made by the new solver itself | Count: 6 of 3,824. Share among hard pairs: 92% | 90% or more |
| 3 | **Recovery.** Start 2, 3, 5, 10 and 20 random flips from library graphs with no universal point, and get back to a hard answer | Moulding: 6 of 17, 2 of 12 and 1 of 13 after 2, 3 and 5 flips, 24 s each, from one graph | Half of the tries at 10 flips |
| 4 | **Joins.** The `apex_anneal` control: two universal points, 16 points in all, random starts | 62 of 80 in 20 s each | As good |
| 5 | **The main test.** Random starts reach hard graphs with no universal point at 18 to 21 points, with nothing from the library as input | **0**, in every engine | 8 of 10 tries, 30 minutes each on this laptop, giving at least five different graphs |
| 6 | **Transfer.** The settings tuned at seven colours still work at eight | Never tested | Yes, before trusting them at nine |
| 7 | **The right kind of state at nine colours.** Every point of the best maps has at least nine neighbours, and the largest matching share is reported next to the count | 0 of 2,407 maps; share 0.814 at most | All of the best maps; share above 0.814 |
| 8 | **Stepping in.** An agent takes over, improves the solver, switches versions and rolls back, with nothing lost | Never built | Rehearsed with a crash in the middle |

At nine colours, a matching share of 1 is milestone M1 of the proof map. That would be a new result in itself, and it is the honest progress number for a long run.

## Ideas worth testing

These are starting points, not orders. Each comes with the cheapest test that could sink it.

1. **Search on the matching share instead of the count,** over pairs that keep the graph hard. *Test:* 2 and 5. Look for new dead ends at once.
2. **Swap what is fixed and what is scored.** Keep "needs one colour more" true at all times and work the missing edges down to zero. The state is two layers plus a few extra edges; a move changes a layer, then repairs the extra edges. The ladder is short: two missing edges are known at ten colours, one is M1, none is an answer. *Test:* from random hard graphs that do not fit, how often does one colour down reach zero?
3. **Price broken rules.** Charge for easy states, points with too few neighbours, large cliques and extra edges, and raise the prices slowly. *Test:* 4, then 5.
4. **Keep colourings instead of counting them.** With a stored list `apex_anneal` made about 1.5 million moves a second and moulding about 14,000, although on a smaller problem and another machine. For larger graphs, keep a random sample of colourings, estimate the shares from it and settle the promising pairs exactly by SAT. That would lift the limit of about 24 points. *Test:* estimated against exact shares on the archive.
5. **Learn the score.** The archive gives any number of maps at a known distance from an answer. Fit a simple formula to features that make sense at every number of colours. *Test:* 6.
6. **Bigger moves.** Cut out a region and redraw it with SAT, or make room for one wanted edge by redrawing instead of flipping. *Test:* 3, at 10 and 20 flips.
7. **Several searches at different temperatures** that swap states, with filler stripped and the smaller graph fed back. This helps only once the score is right.

## This laptop

- i7-11800H, 8 cores and 16 threads. 16 workers were only 4% faster than 12. 15.7 GB of memory, about 370 GB of free disk, RTX 3050 Ti with 4 GB.
- Microsoft C++ 14.44 (Build Tools, no clang) and Rust 1.97. The Python with networkx 3.5 and python-sat is `C:\Earth-Moon-problem\.venv\Scripts\python.exe`. drat-trim is `C:\Earth-Moon-problem\artifacts\tmp\earth-moon-offline\drat-trim.exe`.
- WSL has g++ 15.2 but no cmake, geng, cadical or drat-trim. Its home folder holds the owner's other work.
- `beta_anneal.cpp` builds unchanged with `cl /O2 /EHsc /std:c++17 /arch:AVX2`. The other flip-annealing sources have only been built with g++.
- PySAT's `conf_budget` is ignored on Windows. Use a timer with `interrupt`.
- A long run must be launched outside the app (the campaign manager's `--detach` does this through WMI). Sleep on mains is off. A restart still ends a run, and nothing resumes it by itself.

## Where things are

- **Campaign results, library and test scripts:** [2026-12-28-moulding-campaign](../validation/lower-bound/discovery/2026-12-28-moulding-campaign/README.md)
- **The closest things to a working engine:** `apex_anneal.cpp`, `pa2.cpp`, `frac_anneal.cpp` and `beta_anneal.cpp` in [flip-annealing/src](../validation/lower-bound/flip-annealing/src/), and [earth_moon_mould.cpp](../tools/native/earth_moon_mould.cpp)
- **A manager that already saves, stops and resumes on Windows:** [earth_moon_campaign.py](../tools/earth_moon_campaign.py)
- **Exact fractional values:** [fractional_chromatic.py](../tools/fractional_chromatic.py). Certifier: `earth_moon_discovery.py certify`
- **Rules of evidence:** [CERTIFICATE_POLICY.md](../docs/CERTIFICATE_POLICY.md)
