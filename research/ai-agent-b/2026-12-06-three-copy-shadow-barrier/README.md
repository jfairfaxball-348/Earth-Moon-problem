# Three-copy Hajós shadow lifts are not biplanar

**Theorem.** No selective shadow lift of a binary Hajós assembly of
exactly three copies of (K_9) is biplanar. Groups may share one shadow
across leaves, as long as each group is an independent set. No bound
on the number of selected groups is assumed. Four or more original
copies are not covered.

The lift and the four forms of a one-deletion (K_9) block are
defined in the [clean-block overlap theorem](../2026-12-06-shadow-join-overlap/README.md).
In particular, two clean blocks sharing an old label are already
impossible. An untouched (K_8) with at most one selected vertex
produces a literal (K_9) after adding the apex and, if necessary,
replacing that selected vertex by its shadow. We use the
[nonbiplanarity of (K_9)](https://doi.org/10.1090/S0002-9904-1962-10850-7).

## 1. The middle block and an outer pivot

If the second join deletes the first generated cross edge, the
first two blocks are still clean and share an old label. Otherwise
one middle block loses two original edges, the two other blocks
are clean, and both cross edges are retained. If the clean blocks
share a label, we again use the overlap theorem. In the remaining
case their respective shared labels with the middle are distinct.

The middle block is (K_9) with two edges removed. Its unshadowed
cone has deficit five. For each independent group (S) inside this
block, the local shadow cost is (|N(S)|-|S|-5). This cost is
nonnegative: any independent group has at most two vertices; a pair
is a deleted edge and has seven common-union neighbours, and a
singleton has degree at least six. Counting only these local edges,
the shadowed middle piece therefore has deficit at most five.

Call a middle shared pivot **outer** if it is incident to exactly
one deleted middle edge. Let that edge have ends (x,g), where the
clean leaf shares (x) and its own deleted edge has ends (x,a).
The retained cross edge is (ag). **Such a pivot (x) cannot be
selected.** Suppose it were. The clean leaf and middle pieces
share at least the apex, (x), and its shadow. If these are the
only shared labels, their only shared edge there is the
apex-to-shadow edge. Euler requires the two deficits to sum to at
least five, even before counting the extra cross (ag). If
there are at least four shared labels the requirement is stronger:
their number is at most five and the complete graph on these
labels gives a lower bound of six. A saturated clean profile
therefore fails because the middle deficit is at most five.

The only other clean profile has deficit two and shares a single
shadow between the endpoints (x,a) of its missing edge. The
middle shadow of (x) cannot also represent (g), because (ag)
is an edge. It acts as a singleton on the middle piece and costs
one, so the deficit sum is at most six. In addition to (ag),
the lift has (g) joined to the common shadow, via the old
neighbour (a). This second edge is absent from both local
templates. With three shared labels, these two extra edges raise
the requirement to seven. With at least four shared labels, even
the single cross (ag) raises it to seven. This is a contradiction.

Whenever a clean leaf's pivot is not selected, its shape is the
saturated two-interior profile. A middle piece meeting such a leaf
must have deficit at least three. For intersection size at least
three this follows from Euler (there are at most four shared
labels). With just the apex and pivot shared, it follows from the
[saturated-piece path obstruction](../2026-12-06-constructive-two-apex/README.md):
the page missing their common edge must disconnect the terminals
in the middle piece and therefore loses at least three edges.

## 2. Adjacent middle deletions

Write the two missing edges as (xg,yg). The eight labels other
than (g) form a clique and at least two must be selected. If the
two clean pivots are (x,y), both are outer and therefore
unselected. Two of the other clique vertices would each consume
two units of deficit, leaving the middle deficit at most one
instead of the required three.

If the pivots are (x,g), the outer pivot (x) is unselected.
To select two vertices from the eight-clique at total cost at most
two, one must take (y) in the zero-cost pair ({y,g}), and
one other degree-eight vertex. Indeed a singleton (y) costs one
and each ordinary clique vertex costs two. But the clean leaf at
(g) cannot be saturated while (g) is selected: there are at
least three shared labels and the extra cross edge, while the two
deficits would sum to at most five. In its only other profile the
shadow of (g) also represents the leaf's other deleted endpoint.
That endpoint is adjacent to (y) by the retained cross, contrary
to independence of the group. Interchanging (x,y) gives the last
distinct-pivot case.

## 3. Disjoint middle deletions

Both pivots are outer and unselected, so both clean leaves have the
saturated two-interior profile. The middle piece can spend at most
two units of shadow cost. Its only possible selected vertices are
either one of the ordinary degree-eight vertices, one of the two
other endpoints of the deleted edges, or both of those endpoints.
They give singleton groups as far as the middle is concerned.

The two leaves cannot share a shadow: they already share the apex,
and two saturated pieces cannot share two labels or a larger set
of at most three labels here. To account for all remaining
cross-block groups, fix the two interior choices in each leaf
using their internal symmetry. Each selected middle vertex has
an individual shadow or may share one of the four leaf shadows.
The two selected middle endpoints are adjacent, so cannot share
the same shadow. The checker reconstructs exactly 57 choices. All
48 choices involving a shared shadow fail the global Euler count.
The nine remaining profiles have separate shadows in each block.

Let (z) be the apex, and (p,g) and (q,h) the two deleted
middle edges, with pivots (p,q). In the page opposite each
spoke (zp,zq), the corresponding pivot and (z) are disconnected
in the restricted middle piece, because the saturated leaf has
no common face for that pair. Both disconnections must use the
same page: otherwise the two page deficits in the middle are
at least three each, exceeding five. In whichever page a cross
edge from one leaf to (g) or (h) is placed, the corresponding
pair (p,g) or (q,h) must be disconnected **after removing (z)**
from that page's middle piece. Otherwise the cross and an
external path from the middle terminal to its pivot would connect
the two nonadjacent endpoints of the leaf's deleted edge through
a face of its triangulation.

A disconnected planar graph of this order with deficit at most
five has exactly two components and a component of size one or
two. A two-vertex component costs at least five. If the middle
has any shadow, its deficit is at most four, so the opposite
page isolates (z), and the other page is at most one edge
short of triangulation. Its graph remains connected after
removing (z): a triangulation minus (z) is 2-connected and
removing one further edge leaves it connected. In the opposite
page all vertices other than (z) form the other component.
Thus neither page can carry either cross.

In the unshadowed middle the deficit is five. If the opposite
page still isolates (z), then it is connected after removing
(z). If the main page is at most one edge short, we are done
as above. Otherwise it is two edges short, contains all nine
apex spokes, and its old graph has 13 edges on nine vertices
and is outerplanar. If disconnected it has exactly one isolate
and one maximal outerplanar component on eight vertices (the
edge bound for two components of sizes at least two is 12).
It cannot disconnect both disjoint terminal pairs. If the opposite
page has a two-vertex component containing (z), removing (z)
again leaves at most one isolate and the main page is triangulated.
This also cannot accommodate both crosses.

The only remaining possibility is a small component ({p,q})
in the opposite page. The main page is a triangulation and both
crosses must use the opposite page. Its large component is a
triangulation on the other eight labels. In this component
(z) must be adjacent to (g) and to (h): the cross to the
corresponding leaf plus a path in that leaf to (z) would
otherwise give an external path between noncofacial vertices of
this large triangulation.

In the main page (p,q) are nonadjacent and have six common
neighbours, including (z). They form a plane (K_{2,6})
skeleton. Fix the cyclic order of the six common neighbours
using their symmetry. Its six quadrilateral faces must accommodate
(g,h) and be triangulated, retaining the required edges (qg,ph)
and excluding (zg,zh). For each possible face assignment,
the remaining edges of the small disks and the opposite-page
complement can now be tested exactly. The checker tries all 36
face assignments, has 20 local combinations, and all 20 have
a nonplanar complement. This closes the last case.

## Replay

```sh
python profiles.py
python -m pip install networkx
python verify_middle.py --out rotations.json
```

The first replay needs only the standard library. The second
caps each candidate disk with a new vertex adjacent to its
four boundary labels, tests planarity, and checks the whole
opposite-page graph. Any genuine plane disk survives this cap
test; no assumption about a preferred embedding of an old page
is made.
