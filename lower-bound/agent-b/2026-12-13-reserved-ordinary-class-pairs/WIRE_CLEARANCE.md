# One-pin clearance limit of the stock 13/61 wire

This concerns the existing rank-nine split-apex wire: old body
(D=K_6\vee C_5), independent terminal labels (x,y), and
exactly one terminal contact at each old body vertex.
For **any** old site (w), in every two-plane split at least one
layer has an (x)-to-(y) path avoiding (w).

Suppose both pages separate the ports after deleting (w).
For each page, partition its other twelve vertices into two
nonempty sets containing (x) and (y), with no cross contacts
there. Adjoin (w) to both sides. A page has at most 30 edges
if both sides have size at least two; otherwise it has at most
31. Since the total is 61, some page has exactly 31 edges and
one terminal is a leaf at (w). Removing that leaf leaves a
12-vertex triangulation. In the other page, neither terminal
can see (w): the single possible contact at (w) is already
the leaf edge.

If a terminal is isolated on the 30-edge page, delete the
leaf edge in the first page and identify the terminal labels
in both pages; in each there was an isolated terminal, so
each identification is planar. The quotient has 12 vertices
and 60 edges and contains (D). But
[the classification of 12-vertex extremizers](https://rstation.ai/problems/earth_moon/papers/124)
gives (K_{12}-6K_2) as the only such biplanar graph; its
11-vertex induced subgraph has matching complement, whereas
(D), with the same edge count there, has (C_5) complement.

Otherwise the two pieces of the 30-edge page both attain
their separate planar caps at (w). Each contains at least
three old sites besides its terminal and (w), since a
three- or four-vertex triangulation would use the missing
terminal–(w) edge. Among the ten old sites other than (w),
let the smaller piece have size (sin\{3,4,5\}). Between the
pieces there are at most four missing old pairs, because the
old missing graph is a pentagon. The smaller piece has a
triple incident with at most 4, 3, or 2 missing cross pairs,
respectively (average over triples if (s=4,5)). This triple
sees at least three sites in the other piece. Its (K_{3,3})
must all be on the first page, a contradiction.

**Use in a weld.** If a real frame edge is intrinsically
undrawable in either page of every split of its edge-deleted
frame, that frame cannot be repaired by this stock wire with
only one shared old pin. Restrict any alleged joint drawing
to the frame and the path that avoids the pin, and contract
the external path to the missing edge. This does not rule
out thinner wires, genuine multipin interfaces, or simultaneous
redesign of the frame and its inequality mechanism.
