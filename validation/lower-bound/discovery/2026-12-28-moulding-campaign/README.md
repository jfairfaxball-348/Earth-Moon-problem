# Moulding campaign, 23 to 28 December 2026

**The campaign is over. It found no ten-colour graph, which is not evidence that none exists.** The owner stopped it early, to put the time into building a better solver. What the next builder needs is in the [solver brief](../../../../lower-bound/SOLVER_REBUILD.md).

Three things are worth keeping:
- **A library of 994 different hard graphs one colour down** (`critical.jsonl`), each certified with a checked proof.
- **The reason the search stalled.** Its score ranks dead ends above maps that are nearly answers. A different signal does not.
- **The whole archive** of 77,711 maps (`archive.jsonl.xz`).

**Words used here**
- A **map** is a pair of sphere triangulations on the same points. Its union is always biplanar.
- **One colour down** means asking for nine colours instead of ten. Such graphs are known, so a search can be tested on them.
- An answer one colour down is **easy** if its fractional chromatic number χ_f is above 8, because averaging alone then proves that eight colours are too few. It is **hard** if χ_f ≤ 8. Conjecture F9 says that no biplanar graph has χ_f above 9, so a ten-colour answer would be of the hard kind.

## What ran

| | |
| --- | --- |
| Time | 57.3 hours on one laptop (i7-11800H) with 12, later 16 workers, on 23–24 and 27–28 December |
| Jobs | 33,829, none failed |
| Exact recounts | 6.93 billion |
| Hard maps one colour down | 75,293 new, grown from 11 hand-built starts |
| Improvements in the nine-colour count | 2,407 |
| Maps too heavy to count | 7,243 |
| Ten-colour candidates | none |

- **Wander jobs** (35%) moved from one hard map to another. They produced the library.
- **Climb jobs** (57%) lowered the nine-colour count. They produced mostly filler, as the next section shows.
- **Fresh jobs** (8%) did the same as climb jobs, from random maps. They hold the lowest counts at 19 and 20 points.

## The progress number was mostly filler

The campaign reported the fewest nine-colourings left at each size. A **filler point** has six neighbours, all joined to each other. Adding one multiplies the count by exactly 3 and changes nothing else. The known 13-point graph K₅ ∨ (complement of the Wagner graph) has 7 nine-colourings, so with filler it reaches 7·3^(n−13) for free.

| Points | Fewest nine-colourings found | 13-point graph plus filler | Ratio |
| ---: | ---: | ---: | ---: |
| 19 | 4,992 | 5,103 | 0.98 |
| 20 | 14,040 | 15,309 | 0.92 |
| 21 | 40,320 | 45,927 | 0.88 |
| 22 | 95,880 | 137,781 | 0.70 |
| 23 | 287,640 | 413,343 | 0.70 |
| 24 | 845,424 | 1,240,029 | 0.68 |

- The best maps at 20, 23 and 24 points contain filler points themselves.
- A graph that needs ten colours has a part in which every point has at least nine neighbours (CLM-0147). Of the 2,407 climb maps, 1,900 have no such part, and in the other 507 it is that same 13-point graph.
- The filler effect was already described in [flip-annealing](../../flip-annealing/README.md) on 21 December. The campaign's branch had left `main` on 17 December and missed it.

## The library of hard graphs

14,548 of the 75,304 hard maps were shrunk by deleting every point and edge that is not needed for the ninth colour. That left 994 graphs, no two isomorphic.

| Points | Graphs | Not a join | Edges | Largest clique |
| ---: | ---: | ---: | --- | --- |
| 17 | 1 | 0 | 89 | 7 |
| 18 | 34 | 6 | 93–95 | 7 (33 graphs), 8 (1) |
| 19 | 149 | 73 | 96–100 | 7 (139), 8 (10) |
| 20 | 381 | 261 | 98–107 | 7 (360), 8 (21) |
| 21 | 347 | 316 | 99–110 | 7 (331), 8 (16) |
| 22 | 82 | 81 | 105–116 | 7 (75), 8 (7) |
| All | **994** | **737** | | |

- **Checked for every graph:** two planar layers with no shared edge, nine colours enough, eight not enough (a DRAT proof verified by drat-trim; hashes in `certified.jsonl`), every edge needed, and the exact χ_f. It is 8 for 919 graphs and between 157/20 and 95/12 for the rest.
- **The 257 joins** have one point joined to all the others (241 graphs) or two (16).
- **Why the other 737 matter:** no engine here has found a hard graph without such a point from a random start. The smallest have 18 points and 93 edges. The smallest recorded before had 20 points.
- **Nine of the 994** are the campaign's own starts, shrunk. 283 were reached from more than one start, so the hard region hangs together: moving inside it is easy, and getting in from outside is the difficulty.
- **440 graphs were seen only once,** so the rest of the archive surely holds more. `hard_graphs.py build` extracts them.
- They have not been compared with lists outside this repository, and they have no claim number yet.

**A first use.** Joining one new point to every point of a library graph gives a graph that needs ten colours. For 18 of the 21-point graphs the result has exactly as many edges as two layers allow. None fitted: the best drawings left out 3 edges (`landscape.py cone`, then three runs of 12 s each). Other ten-colour graphs are known to come within 2.

## Why the search stalled

This was measured one colour down, on saved maps. From 60 hard maps, three random walks each were scored after a number of edge flips. They are compared with 24 **dead ends**: the best maps of 75-second searches from random starts with the campaign's engine, easy answers refused.

| Flips from a hard answer | Eight-colourings left (median) | Largest matching share | Largest matching share, only pairs that keep the graph hard |
| ---: | ---: | ---: | ---: |
| 1 | 3,330 | 1.00 | 1.00 |
| 2 | 7,044 | 1.00 | 0.89 |
| 3 | 13,681 | 0.89 | 0.83 |
| 5 | 43,608 | 0.80 | 0.79 |
| 8 | 131,904 | 0.74 | 0.73 |
| 12 | 340,332 | 0.67 | 0.66 |
| 20 | 1,286,726 | 0.59 | 0.59 |
| 40 | 4,348,766 | 0.53 | 0.53 |
| **Dead ends** | **36** | **1.00** | **0.55** |

The **matching share** of two unjoined points is the share of the remaining colourings in which they have the same colour. If it is 1, joining the two points leaves no colouring.

- **The count points the wrong way.** A map one to three flips from a hard answer beat a dead end of the same size in only 6 of 3,824 pairs.
- **Dead ends are next door to easy answers.** 23 of the 24 lack only one edge, but all 37 different graphs that they complete to are easy (χ_f from 73/9 to 9).
- **A better signal exists.** Counting only pairs whose joining keeps χ_f ≤ 8, the near-answers win 3,534 of the same pairs (92%). Filler does not affect it either. It has not been used to steer a search, and a search may find new dead ends for it.
- **At nine colours** the largest matching share in the 5,407 maps that were scanned is 0.814, with a median of 0.5. A share of 1 would be milestone M1 of the [proof map](../../../../lower-bound/PROOF_MAP.md).
- **Drawing is not the bottleneck.** 300 of 300 library graphs were split into two planar layers from scratch, in 0.7 s typically and 3.8 s at most. A graph that cannot be split always keeps edges left over, so this can find a drawing but never rule one out.

## Check of the archive

All 2,407 climb maps and 3,000 random hard maps were checked again. Every layer is a planar triangulation, and every hard map needs nine colours (own CNF, CaDiCaL). Every recorded nine-colour count equals a recount by the engine's `count` command, which had matched brute force on small graphs before the run. `landscape.py archive` repeats this on a sample.

## Files

| File | Contents |
| --- | --- |
| `report.json`, `history.jsonl`, `settings.json` | The run's own totals, hour by hour |
| `archive.jsonl.xz` | Every map. Layers are strings of letters, three per triangle; a is point 0 |
| `critical.jsonl` | The library, in the solver's two-layer format, with the maps and starts each graph came from |
| `certified.jsonl` | One verdict per library graph, with the hashes of the CNF and the proof. The proofs themselves are not stored |
| `stuck.jsonl` | The 24 dead ends |
| `hard_graphs.py`, `landscape.py` | The scripts behind the numbers above |

## Replay

Each command takes about a minute on this laptop. The engine is built by `python tools/earth_moon_campaign.py build`. SPLITTER is `beta_anneal.cpp` from [flip-annealing](../../flip-annealing/src/), compiled.

```
python hard_graphs.py check
python landscape.py archive --sample 300
python landscape.py walks --sample 60
python landscape.py finish --splitter SPLITTER
python landscape.py redraw --splitter SPLITTER --sample 300
python landscape.py cone --splitter SPLITTER --seconds 4
```

`critical.jsonl` came from an earlier version of `hard_graphs.py build`, which deleted edges in another order. A rerun gives a similar list, not the same one.
