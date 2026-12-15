# First checked no-split row for the separated 24/126 group

**Mask 410626 is impossible.** This is one of the 108 symmetry representatives in [A #1486](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1486), for the induced 24/126 geometry rung of [A #1476](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476). The 107 other representatives and the full 47/261 split remain open. This is not a verdict on the rung without the cut pins.

## Why the Boolean model is necessary

1. Keep all 126 labelled group edges. For the specified separation (local anchor 7), every edge across its cut except an edge at anchor 7 must belong to page 1. Replaying the mode's Euler cap gives at most 60 edges on page 0. Page 1 therefore has exactly 66 edges, so it is a connected triangulation on these 24 labels.
2. Each owned edge contributes two directed darts, each occurring in exactly one oriented facial triangle. At a vertex the selected facial turns belong to a single cyclic order. Consequently a set of selected face turns that closes a smaller cycle at that vertex cannot coexist with any extra incident edge there. The checker verifies all 42 recorded exclusions directly as such cyclic sublinks.
3. [A #1487](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1487)'s planarity and face-pair propagations for this row independently replay. For a forced edge the two actual incident triangles must be one of the surviving face pairs, not just some set of triangles that implies the same edge pins. The model explicitly enforces both of those pair disjunctions. One further checked Kuratowski subdivision cannot be monochromatic on either page.
4. These necessary conditions give 31,731 Boolean clauses. A **16-addition pure RUP** trace ends in the empty clause. Each addition, negated, unit-propagates to contradiction using only the regenerated clauses and earlier additions. This is independent of the SAT solver used to find it.

The two page counts use standard unary prefix counters. Their clauses say a true input starts count one, previous counts are carried forward, a new true input increases each previous count, and one beyond the limit is prohibited. Any genuine count-respecting assignment extends by setting the counter variables to their actual prefix thresholds.

## Replay

Run python replay-row.py path/to/PR-1476/group-rung.json. This standard-library checker verifies the input edge digest, Euler/pin derivation, 13 propagation witnesses, the additional subdivision, all cyclic-link clauses, and the complete UNSAT trace. Use --cnf row410626.cnf to export the regenerated clauses for an additional RUP verifier.

It is a scoped case exclusion. Keep the 47-site target OPEN and do not submit a whole-graph verdict based on it. The reusable next step is to keep actual face-pair constraints and learn local link cuts on the other forced-triangulation rows.
