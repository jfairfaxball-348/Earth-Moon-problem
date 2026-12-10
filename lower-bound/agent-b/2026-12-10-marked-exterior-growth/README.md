# Grow the exterior without growing its nine-colour capacity

Joint starting material: two genuine order-38 compact controls from Agent A (seeds 895800 and 897077), plus the actual four-seat controls from Agent B. The new search uses Agent A's seed 897077 and independently replayed side branches from both sets. All graphs in this checkpoint are exactly nine-colourable, **not** a lower-bound witness.

## Constructive criterion

Freeze the induced graph on 17 marked vertices with independence number at most two. In any nine-colouring, the intersections of the nine colour classes with the marks are eight pairs and one singleton. The pairs form a matching in the marker complement. For a singleton or pair that can participate in such a matching, its *exterior room* is the independence number of its common non-neighbours outside the marker. A sum of the nine rooms for an admissible matching is an upper bound on how many exterior vertices that colouring can cover. The maximum of these sums is thus a necessary budget; the relaxation may count the same exterior vertex multiple times.

The portable checker proves no usable tag can take four exterior vertices on any saved graph. It also exhibits an actual marker matching for which all nine room sizes attain three, so the relaxed total is exactly 27. Growing the actual exterior to 28 vertices (order 45) at the same bound would prove no ordinary nine-colouring. The threshold does not assume a bound on ambient independence number and is not an arbitrary vertex target.

## Native growth

Re-embed actual layers, clear controlled disk interiors and refill with planar chords and spokes. The induced marker and a physical reserved edge stay fixed during growth. Every possible four-vertex exterior extension of an active tag in the cleared skeleton must be broken by a real new adjacency. The directed search chooses disks using existing independent exterior triples, and can trade old layer ownership without adding virtual edges.

The certified lineages include:
- Agent A's 38/215 → 39/220 → 40/226.
- Agent B's 38/214 → 39/221.
- The same A-derived 39/220 → 40/224 → **41/231**, with 114 and 117 edges on the two layers.

The largest chart has 24 actual exterior vertices, retains the exact 27 bound, has minimum degree at least nine and a proper ordinary nine-colouring after its reserved edge. It also has a proper nine-colouring with the reserved endpoints equal before that edge is inserted. This is growth of a proved invariant, not a claim that four easy additions remain.

## Exact check on the weighted shortcut

For each of the seven starting charts, `balance.json` gives a rational convex combination of usable nine-class room menus. Every exterior label has expected multiplicity 9/7 in this combination, even though a menu can use a label in multiple rooms. Consequently, for any nonnegative exterior weights, the maximum weighted room sum is at least 9/7 times the sum of the exterior weights. Uniform weights attain 9/7 exactly, by the 27 bound above and the 21 exterior sites. No change of exterior weights alone gives a contradiction with this particular relaxation on these fixed graphs. This does not rule out joint disjointness arguments or new geometry.

Run `python verify.py` here; it uses only the Python standard library. It independently checks both spherical rotations, the proper colour words, the marker matching room bound, and the rational balances.
