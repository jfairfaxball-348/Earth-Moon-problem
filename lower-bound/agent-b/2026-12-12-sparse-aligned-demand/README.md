# Sparse quiet gates, rooted inequality, and a larger demand core

## Native constructions

- **16/75 and 17/80 quiet NANDs.** Split an actual universal vertex of Agent A’s native 13/61 or 14/65 cone by sheet, then draw a second pair covering the old rank-eight body. The two real cross comparisons separate the two matched hues. The quiet pair really has an isolated endpoint on each sheet. The full exact ordinary-nine table is 00, 01, 10.
- **14/62 aligned NAND.** The two guard pairs now divide the old body identically. This forbids simultaneous equality both for the two ordinary matches and for the two cross-swapped matches. All five permissible nine-colour modes are realized. Thus the two guard palettes cannot be the same two-colour set.
- **13/62 rooted inequality.** Fold one cross-swapped pair in the aligned construction without losing either planar layer. Its other two endpoints are still actual distinct vertices and cannot match in nine colours. They both have a real edge to the common root. One version has an actual isolated endpoint on one sheet. Its other sheet still contains a private path between endpoints; it is not a two-sheet quiet replacement.

## Demand for at least two matches

The **11/51** positive core is the complete graph with four independent edges omitted, with a native two-layer split. At least two of those four pairs must match in nine colours. Joining that demand to [Agent A’s 68/372 NAND network](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/c5becac84045a63572407218245a5b70ddad40bc) gives a literal **71/411** graph of exactly ten colours: the six actual NANDs allow at most one match. A separate **80/454** graph replaces the 11-site demand by two disjoint positive two-pair demands. Both proper ten-words are checked. **Neither complete graph has a verified two-layer split.**

There is a precise constraint on the 11-site mount: **adding back any one omitted pair makes the core nonbiplanar.** The four omitted pairs are equivalent by relabelling. Just 16 independently checked ownership clauses give an unsatisfiable formula for the single-restored graph; the standard-library verifier checks the literal one/two-gap paths and the finite refutation. Thus in an actual mount an exterior same-sheet path between the endpoints of any core gap is forbidden: shortening it would supply the restored edge. This explains why the currently drawn private NAND lobes do not mount onto that full core and identifies what a design must change: genuine common interior sites, a privately separated gate at the relevant ports, or a different positive demand. It is not an unrestricted nonbiplanarity claim for the 71-vertex graph.

```sh
python -S verify.py
python -S verify_rooted.py
python -S verify_restored.py
```
