# A marked vertex reduces the room budget in every colouring

These graphs tighten the [small rank-nine marked banks](../2026-12-10-smaller-marker-bays/) from 23 to **22**. The 31/156 and 32/168 controls have two verified planar layers, a literal reserved edge with equal ends in a proper nine-colouring before closure, and an explicit proper nine-colouring after closure. They are not ten-colour witnesses.

## A local condition that composes

Let the marker have independence number at most two and be the disjoint union of a rank-nine set X and a clique Y. As before, classes meeting Y have exterior room at most two and other classes at most three. Let Z be a clique of real marker sites at which **every active class containing one of the sites** has one fewer exterior slot than that baseline. A class is active if it occurs in at least one proper nine-colouring of the actual marker. Then the total room is at most

```text
27 − |Y| − |Z|.
```

All nine colours occur on X. The |Y| distinct colours seen on Y each lose one slot. The |Z| distinct colours seen on Z each also lose a slot. Even when a Y colour is also a Z colour, the room rule explicitly charges both losses. The maximum is taken over actual marker matchings, and the reduction does not depend on the marker mate of a chosen Z site.

On the 31/156 graph, site 7 pays the loss whether it is a singleton or paired with either of its two active rim mates. On the 32/168 graph, site 5 pays it whether it is a singleton (room two) or paired with any of the four possible marked mates in Y (room one). This is unlike the earlier compensation profile, where the weight savings could only be checked on whole matchings.

Each example has one such site, not two adjacent sites on a common layout. A pair of adjacent sites satisfying the rule would cap the exterior at 21 on an M15 marker. A graph with 22 actual exterior vertices and that bound would suffice. This gives a concrete target for geometry: expose two adjacent marker sites whose permitted outside sets shrink across all their possible mates while the real closing edge remains drawable.

Run `python verify.py` for a standard-library replay of the rotations, both colour words, the active tags, and the exact integer room maximum.
