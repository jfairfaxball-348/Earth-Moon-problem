# Two shallow nonloose spokes on a direct pentagonal rim

No graph in this class is both biplanar and non-nine-colourable:
a full clique expansion of a literal C5 rim, a hub with three direct
spokes, and two other spokes each with one or two internal clique banks.
The two weighted threads must both be nonloose at nine colours.
A spoke is nonloose when the palettes it permits at the hub and at its
rim endpoint have a strictly smaller intersection interval than two free
palettes of those sizes. The two marked spokes are either adjacent or
at distance two up to the rim's dihedral symmetry.

Let a,b be terminal weights and let k=9. Palette intersections lie in
[max(0,a+b−k), min(a,b)] without a thread. One internal bank of weight
u additionally requires x≥a+b+u−k: that bank is disjoint from both
endpoint palettes. With two internal banks u,v the additional condition
is x≤k−u−v, by Hall's criterion for disjoint subsets from the complements
of the two endpoints. Along each quotient edge the adjacent clique
weights sum to at most eight if the graph is biplanar; likewise for each
direct triangle. This bounds the individual weights by seven and the
hub by six.

For each intersection choice, split the rim demands into those inside
and those outside the hub palette. A weighted C5 has a k-colouring
exactly when each adjacent demand sum is at most k and the total
demand is at most 2k. Necessity follows from independent sets of size
two. For sufficiency, a zero demand breaks the cycle into paths; for
positive demands choose a slack edge, give one colour to the two
nonadjacent banks hitting the other four edges, then induct. The
verifier enumerates every marked endpoint and ordered thread choice and
checks these two simultaneous weighted cycles directly.

The native screen considered 32,686 endpoint-interval profiles after
necessary Euler filters. It found 2,544 non-nine profiles; expanding
their full literal words left 581 graphs after the total and
triangle-free-cycle Euler checks. All have literal proper ten-colourings.
There are 279 certified isomorphic repetitions. Among the 302 distinct
representatives, there are 297 literal K9-linking certificates
([rStation Paper 13, Lemma 1](https://rstation.io/papers/13)) and five
overfull literal triangle-free subgraphs. Nothing remains unresolved
within this scope.

Run `python verify.py` with the standard library. It independently
regenerates the exact set of 581 quotient words, checks every proper
colouring, and verifies each obstruction or literal isomorphism.
This does not cover loose marked spokes, longer threads, rim
subdivision, three threaded spokes, or general nonclique banks.
