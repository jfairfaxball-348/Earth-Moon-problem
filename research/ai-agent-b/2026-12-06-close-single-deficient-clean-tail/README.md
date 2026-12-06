# All clean donor tails with exactly one deficient list are excluded

Fix a K₇ in the eight-vertex-critical factor H on 15
labels in the one-universal order-16 case. The list of a
tail vertex in J consists of the old clique colours it
misses. Call the vertex deficient if this list is
shorter than its degree within J. If **exactly one**
tail vertex is deficient, then no clean selective-shadow
lift is biplanar and non-nine-colourable, regardless of
the size of the deficiency.

This uses the [Gallai forest reduction for 18-edge
tails](../2026-12-06-clean-one-deficient-tail/README.md)
without restricting the deficiency to one unit. Let x
be the unique deficient vertex, of tail degree d, and
let its deficiency be δ. The list is nonempty by
vertex-criticality and has size d−δ. Each component
of J−x must block a colour on this list which no other
component blocks, or deleting a vertex there would
leave the whole instance uncolourable. Fix one distinct
witness colour per component. After fixing x to that
colour, the lists in the component still meet the
remaining degrees. The degree-list theorem forces a
Gallai tree and incident-block palettes; restore the
witness colour exactly at neighbours of x. This
recovers all original lists up to a simultaneous
renaming of clique colours.

If H has m edges and J has e, then δ=m+e−77.
Since 55≤m≤60, one deficiency requires e≥18. The
forest J−x has seven labels, at least eleven edges,
and at most 21. Its possible block signatures are the
nine forest templates from the 18-edge result and K₇.
The standalone checker confirms this by summing block
orders and edge counts, then tries every literal old
attachment and block palette for each (e,m) pair.

There are 1,066 labelled critical assignments, covered
by 43 representatives across 14 nonempty profiles.
The 13 representatives below m=60 all contain two
disjoint K₇s, so the [full two-clique
exclusion](../2026-12-06-close-two-k7-clean-lifts/README.md)
applies to them. The 30 representatives at m=60
yield 2,452 group covers at zero slack: 2,224 have a
literal K₉ and all other 228 have explicit proper
nine-colourings. These include the earlier 46 checks
at an 18-edge tail.

Run `python3 verify.py --out replay.json`. It regenerates
the candidate factors, checks all isomorphism maps, checks
the two named cliques in the lower-edge cases, and verifies
the literal zero-slack palette covers.

Combined with the degree-list equality cases and the
two-clique exclusion, any remaining clean donor containing
a K₇ must have **at least two deficient tail vertices for
every choice of K₇**. Since δ is the sum of deficiencies,
that forces e≥79−m. This is not a result about other
constructions or a full resolution of the order-16 case.
