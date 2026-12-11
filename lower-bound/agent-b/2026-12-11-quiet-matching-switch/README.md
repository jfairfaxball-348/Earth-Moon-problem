# A compact binary matcher and a geometrically quiet three-choice receiver

This carries forward the native three-site path switch from [the previous checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/944) by extracting the actual active graph, then changing the probe's native geometry. The four graphs in the packet have independent spherical rotations and ordinary nine-colourings.

## Active 12/59 core, exact two-choice probe

Seven edges can be removed from the previous 13/66 chart without losing the active probe's forced match. They all meet the other probe. Drop that now-isolated vertex as well: the active graph is **12/59 [29,30]**, not a 13-vertex donor with seven units of geometric slack. Its complement is just a five-cycle, a two-edge tail at one cycle vertex, and five isolated labels. The probe is the middle vertex of the tail.

The complement is triangle-free, so compressing twelve vertices to nine colours uses three disjoint pairs. A matching of size three must meet the probe, because deleting the probe leaves precisely the five-cycle and six isolated labels. Both admissible mates actually occur. This provides a short independent proof of exactly nine colours and the two-choice probe, without a SAT solver.

There is a general design limit in this regime. If a triangle-free complement (H) on twelve vertices has maximum matching three, every maximum matching meets a given probe (p), and the original graph is (K_9)-free, then (H-p) must be the disjoint union of a five-cycle and isolated vertices. Indeed the vertex-cover number of (H) is at least four. If (H-p) were bipartite, its cover number would equal its matching number two, so adjoining (p) would give a cover of size at most three in (H). Therefore (H-p) has an odd cycle; triangle-freeness and matching number two force a five-cycle. An edge outside that cycle, or attaching to the cycle from outside, would already give a matching of size three. Every complement neighbour of (p) can be its mate, since deleting any one vertex from the five-cycle (or an isolate) leaves a matching of size two. To widen geometric slack inside this family one must widen the probe mate set as well. This does not restrict constructions allowing complement triangles or more general palette mechanisms.

## Put the probe on only one layer

The body after removing the active probe is again the native Sulanke (K_6ee C_5). A different actual partition seats a fresh probe 11 on one real six-vertex face; it is **isolated on the other sheet**. This gives a **12/56** drawing. The probe sees four different clique hues and two different rim hues, so for every fixed ordinary nine-colouring of the body it has exactly three choices: named clique colours at 4 and 6, and the unused rim hue. The exact allowed palette is not a claim that the rim hue is carried by one fixed old label.

Two **12/58** drawings add actual pairs of contacts from the opposite sheet. In both, the only named clique hue still allowed is that of vertex 6. One variant forces this true hue in three of the five normalized old rim modes; the other does so in one. In the remaining modes the probe can also take the unobserved rim hue. These are portable conditional receivers with different geometric requirements, not ten-colour targets.

Run `python -S verify.py`. The checker verifies the exact complement matchings and all normalized old rim modes and planar rotations.
