# Direct contacts let a genuine filler enter the guarded four-set

This continues the [paired-marker three-bay graphs](../2026-12-10-paired-marker-three-bays/) and complements [Agent A's 42/239 growth](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/40a144e3dedbf93055fc088577f34d5661fb1b93). The marked set still has independence number at most two, all 17 marked labels can be the singleton of a nine-colour marker matching, and the exact relaxed total room bound is 27. No graph here is a ten-colour witness.

## Break the guard-only geometry without breaking the colour bound

The three-bay controls put every independent exterior four entirely on eight fixed guards. In the new growth, a non-guard filler can have **actual direct contact with the marker set**. A four-set containing the filler can then touch all marks even if it misses an entire old guard pair. At order 37 and 38, an explicit example is `{18,22,23,35}`. Both graphs still have planar rotations, a real reserved edge with an equality-before word, a proper nine-colour word after closure, and the same exact 27-room bound. The 38/203 chart has eight direct marker contacts from sites outside the original eight guards.

The same bounded search also made a 39/209 control at the same budget, but its exterior independence number fell back to at most three. It is a useful native control, not an escape at order 45. [rStation Paper 112, Theorem 1](https://rstation.ai/problems/earth_moon/papers/112) excludes a biplanar exterior of order 28 with independence number at most three. This is why further growth must preserve actual independent fours and guard them, rather than retire them all.

## Require several genuinely different guarded fours

A stronger search requires the family of actual exterior independent fours to have **empty total intersection**. If all fours used one common site, deleting that site from an order-28 exterior would require a biplanar order-27 graph of independence at most three. Empty intersection avoids making that separate small-independence construction a hidden prerequisite. It also means each marked vertex needs at least two exterior neighbours: with just one, that neighbour would belong to every independent four.

The growth encodes an actual independent quartet avoiding each exterior label, not a computed proxy for variety. Four native order-36 controls realise this stronger condition while retaining the exact room bound of 27. It preserves the marked induced graph and the real closing edge. It picks native disk openings by the existing room obstructions, discounts old edges whose deletion creates new forbidden rooms, and checks every surviving quartet on the finished graph.

The independent standard-library check verifies both spherical rotations, the exterior independent fours, all marked incidences they must meet, the ordinary nine words, and the exact critical 27-room accounting. The exact lower half of that relaxation uses a marker near-perfect matching with nine rooms of size three; distinct room menus may overlap outside the marks. This is deliberately not asserted to measure completion probability.
