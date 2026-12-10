# A shared triangle, cyclic five-colour banks, and a two-name Hall gate

This builds on [the native shared-path clamp](../2026-12-10-shared-path-palette-clamp/) and [Agent A's sparse non-unanimity and virtual-rainbow interfaces](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/e7559e2cb4beda3fc9962998e03e1f4a06f109f1). Rather than putting seven universal spokes on each of A's four ports, this uses an actual shared triangle and overlapping five-site blocks. These are exact **eight**-chromatic palette controls, not ten-colour witnesses.

## One triangle restricts the palette of arbitrarily many sites

Take a real K7 with two named hues a,b. Add a triangle u,v,w; its three vertices miss respectively only a, a and b, and only b among the clique neighbours. Every input sees all three triangle vertices and need not see any old clique vertex. Write s,t for the remaining two colours in a nine-word. The input colours lie in one of the following four **six-name** sets:
 
- the five old hues other than a,b, together with one of a,b,s,t.

Indeed, using both spare hues leaves only a,b for the triangle. Using a spare and either loan name likewise leaves at most two colours. Using both loan names but neither spare leaves only s,t. Conversely, for a valid input word, if one spare is used assign the triangle a, the other spare, and b. If no spare is used, colour one end with an unused loan name and the other two sites with the two spares. This is an exact extension test for the whole input graph, not a separate per-bank condition.

Literal K4 and K5 input controls have **14/59** and **15/66**. A ring of h ≥ 3 literal K5 banks, with each bank sharing a different real hinge with each of its two neighbours, has **10+4h vertices and 41+22h edges**. The supplied rings are **22/107**, **30/151**, and **46/239**. Each has a proper eight-word and an active-spare nine-word.

For the ring embedding, orient the banks consistently. On the double-spoke page, each bank contributes a P4 on four of its sites. Its incoming hinge is internal to the P4 and the outgoing hinge is isolated on that page within that bank. Consequently these P4s are vertex-disjoint, rather than forming a closed barrier on the double-spoke page. Place them in strips of parallel two-edge paths between the two triangle vertices. The other page cones the complement of each P4, including the fifth site, from the third triangle vertex. Before taking that cone each block is an outerplanar fan over another P4; its two hinge sites are joined by an exposed edge. Glue the fans along the corresponding edges of a cycle of hinges, which preserves outerplanarity. The connector to the old drawing is that single apex. The supplied rotations verify the labelled old frame and the required splice, including the 9-bank example.

## Two anchor names must occur on an actual edge

Use one K5 input bank. Choose two actual old clique sites p,q outside {a,b}. Join each of three interior bank vertices to both p and q. The other two bank vertices are the hinges. A complete reassignment of the pages gives a certified **15/72** drawing, 36+36.

In each of the four admissible six-name palettes both p and q remain. If neither hinge takes a colour in {p,q}, the three interior vertices have only two colours left. If the hinge colours are distinct and at least one belongs to {p,q}, at least three remain and the interior clique extends. Any two distinct colours with at least one in {p,q} occur together in one of the four subpalettes. The exact output is therefore **an unconditional two-name hitting constraint on a real edge**, with all 30 ordered hinge modes independently replayed. This is not a conditional anchor rule or a statement based on sampled colourings.

One useful pressure point is that in the eight-colour chart the two hinges must use p and q, whereas in nine they need only hit that pair. The full six-name set and the three-vertex Hall deficit matter; attaching six literal comparisons to every block of a ring would add 6h edges while the ring has only 2h+7 Euler slack. A scalable composition must share or replace those comparisons, or alternate anchored and unanchored banks; do not assume that the saturated single gate can be repeated unchanged.

Run `python verify.py` to replay the two actual rotations per graph, proper colourings, graph identities and the full ordered two-hinge projection using independent direct list enumeration. No third-party packages are needed.
