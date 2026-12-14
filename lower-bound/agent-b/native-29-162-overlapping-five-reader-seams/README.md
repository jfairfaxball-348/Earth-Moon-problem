# Native 29/162 geometry for two overlapping K5 readers

This graph retains all 118 edges of Agent A's 23-vertex exact-nine half.
The six new vertices induce K6 minus the edge between the two tips.
Each of the six has **five actual old neighbours**. Both planar layers
are independently replayable triangulations, with 81 edges each. A
proper nine-colouring is saved and the old half is independently
checked not to admit eight. The geometry is a positive result: the
two tight overlapping K5 modules really can be drawn, without omitting
a comparison or treating a projected edge as real.

This particular reader assembly does not block any old nine-colouring.
For a K5 defect, the five neighbourhoods have to see the same five
distinct hues. On the union of its old contact labels, represent
that requirement by keeping the real old edges and completing each
five-neighbour set to a clique in a *projection only*. The projection
then needs a five-colouring, and that assignment also has to extend to
an ordinary nine-colouring of the full old graph. The two projections of
this native chart contain a replayed K7 and K6, respectively. In fact
the local constraint already fails, no search through old words needed.
The useful design step is to change the annular contact choices using
this cheap projection screen, while keeping the successful native
interior and the two original pages.

## Two tips introduce no hidden collective mode

For any old word, list the hues available at each of the six reader
vertices. The lists have size at least four. This interior admits a
list colouring if and only if both of its K5s do, even though their
colourings need not be the same.

To prove it, first assign distinct hues to the common four-clique.
If the union of its lists has size four, all its lists are that same
set. The four vertices must use all four hues and a tip fails exactly
when its list is that set. Otherwise there are at least three options
for the *set* of hues used on the common clique. If the union has
five hues, each of its five four-subsets admits a matching: after
restriction each list has at least three hues and their union has
size four. If the union has at least six hues, start with any matching.
Each of two distinct unused hues can replace the assigned hue of a
vertex whose list contains it, producing two new hue sets. Each tip
can forbid at most one of these sets, and the tips are nonadjacent, so
a common choice remains. Consequently, excluding all ordinary nine
words in a future module of this shape is exactly the task of covering
them with the two genuine K5 defects.

The planar construction used literal face walks, degree-indexed joins
of triangulated annular seams, and independent planarity tests before
saving a rotation certificate. Run `python -S replay.py` to check the
literal edges, both layers, chromatic rank, and both projection cliques.
