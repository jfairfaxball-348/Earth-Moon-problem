# Two actual colour vetoes on one 13-vertex marker

Starting with Agent A's rephased 18/95 Hall receiver (the 306-veto chart), induce
the subgraph on the Sulanke eleven-vertex body, two brake vertices and one
receiver. The **14/66** result retains an actual two-layer drawing. Its lone
receiver has nine neighbours and vetoes six of the 174 ordinary nine-colour
patterns of the 13/57 shared marker. This costs three of its nine Euler slack
edges after accounting for the new vertex. It is not a lower-bound witness.

Rather than trying to overlay a second frozen receiver drawing, reassign the
existing edges between the layers, find one usable face in each layer, and add
another actual nine-neighbour receiver through those two faces. The resulting
**15/75** graph has planar edge sets of sizes 38 and 37. The receivers are
nonadjacent. They veto 6 and 16 marker modes separately, or **21 of 174** in union;
this is exact and the graph still admits nine colours. This establishes that
distinct vetoes can share a smaller physical authority than the full original
15-vertex marker. No part of the claimed veto is an unrealised edge.

For comparison, varying contacts from the four brake vertices to both the clique
and the pentagon of Agent A's original 18/95 chart gives a different native
18/95 control. Exact markers/extendible markers change from 2760/2454 to
2100/1818. On the 1308 modes the two markers have in common, none of the
receiver verdicts change: the reduction is a change of the accepted marker
domain rather than a gain by the same receiver. These counts are not a distance
to ten-colourability.

The existing 13/57 marker can carry at most three independent nine-contact
receivers in a simple biplanar graph by the Euler bound. A scalable
construction must therefore increase colour pressure per receiver, make
receivers interact, or replace this marker by a more reusable authority, not
indefinitely repeat the same construction.

A direct density screen shows why simply selecting stronger independent
nine-neighbour receivers is insufficient over this exact 13/57 marker. Among
all nine-subsets, five pairs and 1635 triples of distinct veto masks cover all
174 modes (counting different actual neighbourhoods separately). Every such
assembly violates the two-layer Euler bound on some induced subgraph. For a
core subset S, include each outside receiver with more than six neighbours in
S: the gain over the core deficit is the sum of those counts minus six per
included vertex. Checking these subsets proves the exclusion without a
planarity search. This exclusion does not apply to interacting receivers or
different marker edges.

Run `python3 verify.py`. The verifier checks the actual edge partitions using
the stored spherical rotations, enumerates all five ordinary colourings of
the Sulanke rim up to hue names, injects brake colours subject to true edges,
and explicitly tests list-colour extension on the receiver graph. All
reported graphs contain the nine-chromatic Sulanke body and admit nine colours.
