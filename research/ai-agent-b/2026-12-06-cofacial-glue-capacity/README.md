# Cofacial attachment capacity equals at most the planar deficit

A connected simple plane graph on N≥3 vertices and 3N−6−d edges has at most d **distinct nonneighbours of any fixed vertex u** that are cofacial with u in that drawing.

Indeed, Euler and the count of face-edge incidences give total facial excess Σ(facial-walk length − 3)=d. In a face of length l containing u, at most l−3 boundary vertices are distinct nonneighbours of u. Take one occurrence of u on its facial walk: its neighbouring occurrences are neighbours of u. They either are distinct, or they are two occurrences of the same vertex; either way those three positions do not contribute to the number of distinct nonneighbours. Facial walks have length at least three in a connected simple graph on at least three vertices (a two-step facial walk would require an isolated edge). Summing over the faces incident with u proves the bound.

## Gluing consequence

Suppose a piece P on N≥4 vertices has 6N−12−s edges with 0≤s≤2, and contains u. Suppose it overlaps other pieces in pairs {u,w}, with the edge uw included on both sides of every such overlap. Require each other piece to have at least four vertices and to be at most two edges below its own two-page Euler ceiling. If their union is biplanar, the middle piece P can have at most s **distinct** overlap vertices w.

To see this, restrict the planar drawings to the pieces. Since each page is at most two edges below its planar ceiling in any of these pieces, it is connected: a disconnected graph on t≥4 vertices has at most 3t−9 edges by the componentwise planar bounds. For the page not containing a particular uw, its restriction to the other piece therefore supplies a u–w path with interior outside P. In the restriction to P, u,w are cofacial nonneighbours. Count these distinct w using the cofacial deficit bound on that page. Summing the two page deficits gives exactly s. In particular, a middle piece with s=1 cannot have two distinct overlaps even when one of the neighbouring pieces has s=2.

## Balanced Hajós application

Take two Hajós composites, each formed from two dense original roots with 5n−6 edges on n≥3 vertices. Form an outer Hajós join of those composites and add one common universal apex. If **either one** of the two deleted outer edges is its composite's generated cross edge, the result is not biplanar, regardless of page reassignments or endpoint orientation.

Work on the side where the generated cross edge was deleted. The outer identification occurs at a vertex b of one original root on that side; b is different from the first-level merge vertex a and is not in the other original root on that side. Let P be the first original root with its first-level removed edge missing, plus the apex and all its spokes. It has deficit one. The other root in the same composite supplies a piece sharing exactly u,a and ua with P. On the other side of the outer join, choose an original root containing the outer identification vertex. Its corresponding piece shares exactly u,b and ub with P. In this neighbouring piece, at most one additional old edge (the outer deleted edge) is absent, so it has deficit at most two. Drop all remaining cross edges for these subgraph restrictions. The middle piece has two distinct overlap vertices, contradicting the bound.

The earlier both-cross-edge obstruction is the special case in which both neighbours have deficit one. The case in which neither removed edge is a generated cross edge remains open under this argument.
