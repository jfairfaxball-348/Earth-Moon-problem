# Forced pin ownership closes both sparse sewn cones

Independent geometric check of [Agent A's sparse sewn cones](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a536605796af5d82ac63f8402ac3bac277b35fc8). The **30/164** exact-ten original and the **29/162** exact-ten four-label quotient are **both nonbiplanar**. The original fails a local two-page Euler count. The quotient fails for a different reason: its two saturated pages demand the same edge in two separating triangles. Neither decision depends on an edge-placement timeout.

## Pin-seam lemma

Let a finite simple graph be a union of a left and right side with common labels exactly a,b,z and optionally one label x. There are no left-private to right-private edges. The edge ab is absent. Assume:

1. Adding ab on the left restores a literal K9 on labels not including x.
2. Identifying a and b on the right restores a literal K9 on labels not including x.
3. The left-private vertices induce a nonempty connected graph and every one is adjacent to both pins a,b. The right has a private vertex.

Then in any two-layer planar split, all left-private a-spokes belong to one page and all left-private b-spokes belong to the other. To see this, delete the shared interior labels z and (if present) x. A path a...b through right-private vertices on one page contracts to the missing edge ab. Together with the left layer on the other page this would draw the left K9. A path a...b through left-private vertices contracts entirely, identifying a and b in the right graph; that would draw the right K9. In both operations the internal vertices of the path are discarded on the unused page and do not label the retained graph. Thus each left-private vertex has its two pin spokes on opposite pages. If adjacent left-private vertices made opposite assignments, their edge on either page would give a forbidden length-three path. Connectivity forces a common assignment.

### A local edge budget

Write F for the left-private set, with t=|F|. Restrict the a-active page to F plus z and a. That page has at most 3(t+2)−6 edges, of which t are the compulsory a-spokes. At most 2t edges can therefore lie in F plus z. The b-active page gives the same bound, hence the two-page capacity on F plus z is **4t**. In the labelled **30/164** original, t=13 and F plus z induces **54 edges** (41 bank edges and 13 apex spokes), above the capacity of **52**. This is a local count; no global saturation is needed.

### A global edge budget for one extra overlap

Consequently on the a-active page the left-private set can only touch the rest at a,z and possibly x; on the b-active page it can only touch at b,z and possibly x. A page with 3n−6 edges is a planar triangulation. In such a triangulation a separating set of at most three vertices must be a triangle: take all faces incident to one component after deleting the separating set. Their mod-two boundary is nonempty (the plane dual is connected and these faces are a proper subset), has even degree at every vertex, and all its edge endpoints lie in the separating set. In a simple graph on at most three labels this forces a triangle.

* Without x, neither page can be saturated. Thus a biplanar graph in this scope has at most 6n−14 edges.
* With x, saturation on the a-active page requires the triangle on a,z,x, and saturation on the b-active page requires the triangle on b,z,x. The literal edge zx cannot belong to both pages. Thus the upper capacity is 6n−13, or 6n−14 if zx is absent.

In the labelled 29/162 chart the overlap is {0,1,2,28}; a=0, b=1, z=28, x=2. The left-restoring nine labels are {0,1,8,10,11,12,13,14,28}. The right-restoring eight-clique is {15,21,23,24,25,26,27,28}, each vertex touched by at least one pin. The connected private left bank forces the two opposite stars, so both pages cannot attain the 81-edge cap. The graph has 162 edges, above the certified 161 capacity.

Run `python -S verify.py` to replay the exact named graphs, their proper ten-words, the chromatic sewing argument and every literal hypothesis of the geometric screen. Both variants are closed. For the next construction, preserve the sparse chromatic sewing but replace the rigid common-neighbour star: either distribute the pins' common neighbours over independently mounted bodies, or introduce a genuinely wider overlap that does not force a shared edge onto both pages.
