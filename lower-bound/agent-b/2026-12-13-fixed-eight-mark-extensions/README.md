# The verified eight-mark chart cannot be extended to ten by adding one or two vertices alone

**Scope.** Fix the particular native 19/96 graph from [the rainbow-frame construction](../2026-12-13-rainbow-frame-growth/). Every biplanar graph obtained by keeping all of its edges and adding at most two vertices, with arbitrary contacts to the old graph and to each other, is nine-colourable. This is not a bound for other starting graphs or for substitutions/deletions within this graph.

The 19-site graph contains the old 11-site Sulanke donor (K_6ee C_5), four initial marks, and a real four-clique on the remaining marks. The clique uses six colours, the cycle uses three, and the two original mark pairs must use hues from opposite old support sets. Given those four distinct hues, the four clique marks use any four of the five remaining hues. This describes all proper nine-colourings up to renaming colours. A direct generator checks 60,480 such words.

## One new vertex

Any original donor site can be a global singleton. Choose its hue to occur just once in the donor, use two of the remaining old clique singleton choices available in each support for the first four marks, then choose the four new clique hues to avoid the singleton. Thus any new vertex missing a donor site can use a singleton's hue. A new vertex adjacent to all 11 old donor sites instead includes (K_7ee C_5) (12 sites, 61 edges; cap 60), so that choice cannot be biplanar.

## Two new vertices

Both must have degree at least nine in a hypothetical counterexample: deleting a lower-degree new vertex leaves a biplanar one-vertex extension, so a ninth colour is available for reinsertion. The Euler bound permits at most 18 additional edges. With adjacent new vertices this is at most 17 spokes in total and each new vertex needs at least eight spokes. With nonadjacent new vertices both must have nine spokes.

For each possible old nine-colouring and each choice of new colours (different if the new vertices are adjacent), a clause requires some new spoke to block one of those colours at the corresponding end. This gives exactly 6728 distinct ordered class-pair clauses in the adjacent case and 6832 in the independent case. The finite formulas also forbid literal K9s. If adjacent new vertices only see the eight marks, any missing spoke allows the available marked hue at one end and the spare hue at the other. Otherwise both see all eight and contain the already excluded 21/113 extension, so every still-relevant adjacent case has at least one original donor contact and lacks some direct mark contact. These are necessary filters, not geometry assumptions.

Both resulting formulas are UNSAT. The bundled proof traces independently replay with DRAT-trim. The positive use of the result is to change the old structure, or to use a genuinely larger attachment; do not retry a different two-vertex aperture on this fixed drawing or merely modify page ownership.

Run `python3 replay.py /path/to/drat-trim` with `python-sat` and `networkx` installed. It rebuilds both formulas, verifies the archived planar rotations, and replays the bundled proofs. The only scope closed here is add-one-or-two on this specific native graph.
