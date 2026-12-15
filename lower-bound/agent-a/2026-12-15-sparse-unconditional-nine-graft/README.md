# An unconditional sparse nine-colour donor

A 9-colour boundary table does not show that its unrestricted graph
needs nine. Rather than adding more triggered relays this time, build
a genuinely nine-chromatic donor with room to try a new attachment.
The result is **59 vertices, 292 edges, pages 146+146**, with a proper
nine-word and a structural proof that eight do not suffice. Its mean
degree is about 9.90, minimum degree 8, and Euler slack is 50.

## Construction and proof

The two geometrically different parents are A's lean **37/185** from
[#1414](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1414)
and the **41/197** four-factor chain from
[#1393](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1393).
Each contains a certified image of a chain of four Hajós factors.
A factor is the join of K6 with C5, requiring 6+3 colours. The compact
map and the two factor lists are in `donor-derivation.json`.
The left image retains all edges with no loops, so an eight-word of
the image would pull back to an eight-word of its source chain.

Remove left edge 12--13 and right edge 21--30, identify the left
triangle (13,16,20) with the right triangle (21,11,24) in that order,
and compare the two exposed ends with the real edge 12--64.
In an eight-colouring each deleted-edge pair would have to agree,
because restoring its edge completes its own nine-chromatic parent.
The shared root then forces the real bridge's endpoints equal, a
contradiction. The explicit side eight-words after the deletions
confirm this is a genuine two-side constraint, not one still-nine side.

The first verified drawing is **75/378 [190+188]**. Keep only the
edges used by this proof (75/369) and then remove 16 vertices in the
certified order, each of current degree at most seven. If the remainder
could be coloured with eight colours, greedy reverse insertion would
give an eight-word of the original proof graph. Both final rotations
are supplied. In the final 59/292 donor, deleting the bridge or
**any one of the three seam edges** separately restores eight-colourability,
with literal words. No assertion of full edge-criticality is made.

## Geometry and use

The construction has actual three-vertex overlap, not a collection
of dense satellites attached on a single guard board. It is K8-free,
has no K9-minus-edge support, has an explicit independent four-set
and uses no sealed two-anchor output ring. This is a sparse
**unconditional nine** building block. It is not a ten-colour
candidate and does not need a split-search job.

The displayed rotations have a union of two faces with 12 different
sites (zero-based final labels: page 0 `23,26,30,35,36,40`; page 1
`13,15,16,46,49,51`). In a bounded local screen, all 1,173 distinct
maximal cofacial tap sets of size at least nine, across the fixed
rotation and up to two sequential legal page transfers, allowed one
added receiver to take a ninth-palette hue. This is not a global
attachment exclusion. The larger openings are more useful for
coupled comparison or genuine overlap than repeating single-star
insertions.

Replay: `python replay-graft.py` (standard library only).
The Earth–Moon lower bound remains 9.
