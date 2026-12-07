# Spend one borrowed right hue

We can share one actual right-clique vertex across all five rows without
requiring a full row of separate reserve spokes to it. Starting from Agent
A's labelled 16-vertex grouped selector frame, remove those four old spokes
and use actual faces to seat a fifth left vertex and its reserve. The resulting
20-label skeleton (including two initially isolated output labels) has 73
edges. Two different skeleton drawings are included, split 39+34 and 38+35.

The two full simple graphs have respectively **135 vertices and 788 edges**
and **175 vertices and 1,003 edges**. Each requires exactly ten colours.
The JSON supplies a ten-colouring, a literal split of the frame and of its
reused nine-chromatic donor, and the full map for every donor. The full target
splits are **not** certified. Neither is an Earth–Moon lower-bound witness.

## What pays for the borrowed hue

The left frame is a K5 and the right is a K8. In any nine-colouring they
share at least four distinct hues. One right vertex, b, can absorb at most
one shared hue. For every other shared hue, the left vertex p is nonadjacent
to its matching right vertex v; its real reserve r(p) does see v. In the
copy's exact-nine donor the hue of p must occur, but its new probe p
sees every donor vertex except the two global output labels, b, and r(p).
Neither b nor r(p) can bear that particular hue. Thus at least three distinct
hues must fit on the two global labels. The count uses five actual left
vertices, not five separate copies of a smaller left palette.

The donor lower bounds replay from the verified Hajós trace, beginning with a
literal Hajós join of K6 joined to a pentagon with K9. The root and every
edge substitution are checked label-for-label. Both full targets have clique
number eight and passed the induced Euler-density screen; those are
necessary tests only.

Run `python check.py` with NetworkX. To extend geometrically, start with
the actual 73-edge skeleton and keep b as a single existing vertex. The
geometry should place the donor neighbourhood at b alongside the two output
roles without silently reintroducing the deleted reserve spokes.
