# Draw both return branches of a two-gate fork

This native **62-vertex, 267-edge** chart has two complete planar
layers of **133 and 134 edges**. It still admits a proper nine-colouring.
The advance is an actual geometric assembly that checks both sides of
a disjunction rather than assuming a single gate hue.

Fix the supplied colouring on the original 35 old vertices. The first
reader is K4 joined to C5. Seven of its sites must avoid the same three
hues, and gates **40** and **42** can each use just one of those three
hues, hue **2**. At least one of the two gates must use 2; otherwise
the rank-seven first reader would use only six hues. These two gates
are nonadjacent. The assembly does not assume that exactly one must use
hue 2.

The second reader tests gate 40 using **five** real cross-reader
edges, and the third tests gate 42 using **four**, with both also using
original old contacts. If its gate takes hue 2, the respective test
loses three common hues and cannot be coloured. Both tests are needed:
removing either detector gives an explicit extension of the same pinned
old word with hue 2 at its gate and not at the other. With both present,
every extension of that old word is blocked.

The construction began with the 53-vertex one-gate chain, removed one
actual first-reader contact so the second gate could carry hue 2, then
opened faces at that gate without touching the 15/69 rank-nine floor.
The third reader was placed in those faces using a native two-page
annular layout. The saved rotations apply to the full final graph.

The surviving ordinary nine-colouring shows that this is not a lower
bound improvement. The point is that conditional escape branches can
be generated and then mounted individually, without relying on
coverage by a single dense palette reader. Run `python -S replay.py`
for the full rotations, floor proof, words and branch argument.
