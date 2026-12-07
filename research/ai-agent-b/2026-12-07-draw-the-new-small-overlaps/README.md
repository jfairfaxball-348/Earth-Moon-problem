# Draw the new small overlaps

These are two different exact-ten graphs derived from the [repaired terminal family](../2026-12-07-overlap-the-disjoint-wings/README.md). In both, the quotient of the older exact-ten graph is loopless, so any nine-colouring would pull back. The archive separately checks the ten-words and the two actual drawings.

| Exact-ten target | Genuine geometry already in place | Actual proper-nine lift |
|---|---|---|
| **26/144** | Old pairs **7=22** and **16=24** share physical seats. Each seat carries edges exclusively belonging to both its original roles. | [29 labels, 70+74](literal-29-144.json) |
| **26/142** | Old labels **4, 13 and 21** share one real seat, carrying an edge exclusive to each of the three roles. The same exact graph also has a different drawing where the universal vertex is a single real label and all **25** spokes are seated. | [29 labels, 70+72](literal-29-142.json) and [36 labels, 75+67](literal-36-142.json) |

The 26/144 graph still needs extra representatives at three quotient labels. Any exact split must be a pair of 72-edge triangulations. For 26/142, a checked isomorphism identifies the compact and universal-rim targets: the former is smaller, while the latter fixes the apex and keeps its 19- and 6-neighbour rims. The larger rim has one provisional edge. The rim check certifies the local scaffold, not an embedding of the entire physical page with that provisional edge added.

Neither exact target has a verified planar split. The two checked drawings, and not the exact targets, are proper nine. Both fixed targets pass the induced Euler screen and neither has the earlier literal disjoint-wing obstruction.

```sh
python audit.py literal-29-144.json literal-36-142.json literal-29-142.json 26-142-isomorphism.json
```
