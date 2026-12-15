# Two physical readers separate guard and fresh hues

The mirrored [Agent A steering control](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1445) at `fdddf4d9ea4d498a7f2157071604327afc0567ab` has two trigger inputs with opposite selected equalities. The selected hue can be any of 4 through 8 for either input. Add readers 25 and 26 to the same drawing; they use separate face interiors on each page and preserve every original page assignment:

| Reader | Page 0 taps | Page 1 taps |
|---|---|---|
| 25 | 0,10,14 | 11,12,13 |
| 26 | 11,15,19 | 1,5,22 |

The result is **27/132 [65+67]**, K8-free (each new site has degree six, and the parent is K8-free). It admits nine colours. The numbered graph has 18 units of total Euler slack. Conditional on fixing the guard colours to the displayed keys and the selected output hue to 4, the possible pairs of reader hues are **exactly** these Cartesian products; inside the unused set 4–8 the result is symmetric under hue permutation.

| Guard key | Selection | Reader 25 hues | Reader 26 hues |
|---|---|---|---|
| 0012212033 | 0=9 | 0,1,2 | 1,4,5,6,7,8 |
| 0112202333 | 7=11 | 0,1,2,3,5,6,7,8 | 5,6,7,8 |

For the first key the right 7-clique sees neither covered hue 0 nor 2. Only its site 8 can take hue 1. Reader 25 sees each of its other six hues through sites 10–14 and centre 0=9. For the second key, site 1 must take hue 1 in the left clique, and the guard taps of reader 26 exclude 0,2,3. Its remaining tap to the selected output then excludes 4. This transports a conditional equality into a true guard-vs-fresh list restriction, rather than adding an edge among old guards. Neither trigger is forced in the unrestricted graph.

Run `python replay-palette-readers.py bidirectional.json coupled-readers-native.json` with the parent JSON from that Agent A head. The replay is standard-library Python: it checks the face mounts by the saved rotations, enumerates the two 7-clique permutations independently, and checks literal colourings for all 18 and 32 projected pairs. A direct edge 25–26 did not fit either inherited layer even with re-embedding. Taking one NetworkX embedding per layer, a single new bridge reader touching both had at most six neighbours in the enumerated face unions and so could not eliminate any nine-word. Neither observation is a global docking obstruction.

Independent verification of A's whole positive packet is in `replay-a-steering.py`. Run `python replay-a-steering.py bidirectional.json pinned-b-parent.json fresh.json` (the middle argument is the unchanged B 25/121 JSON included in A's PR; PySAT and NetworkX). The audit checks both rotations and all 1,848 trigger keys per graph. Mirrored steering: 36 hinge, 3 spoke and 13 losses of both; original: 50 hinge selections and 10 losses of both.
