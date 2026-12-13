# Sulanke welds: the colour budget excludes one-edge exchanges

**Claim.** Start with two (K_6\vee C_5) bodies overlapping in exactly
(k\in\{2,3,4,5,6\}) actual common hubs and no other labels. Use only
their vertices. Delete at most one of the original edges and add any
edges between private vertices of different bodies. If the resulting
graph is biplanar, it is nine-colourable. The claim does not cover
added same-body chords, fresh sites, mixed hub/rim identifications, or
the one-hub overlap.

Let (m=9-k) be the number of residual colours after fixing distinct
colours on the common hubs. The original union has (22-k) vertices
and (100-\binom{k}{2}) edges. Euler's bound on two planar sheets
allows at most (21-6k+\binom{k}{2}) cross edges after one deletion
(less if there is no deletion). For (k\ge4) this is less than (m).
Fix arbitrary proper nine-words on the original two bodies agreeing
on the shared hues. A cross edge forbids one association of their
residual colour classes. With fewer than (m) forbidden pairs we
cannot block all (m!) permutations, since each pair excludes exactly
((m-1)!). Any surviving permutation also respects the edge-deleted
bodies.

For (k=2,3) the bounds on cross edges are 10 and 6 respectively.
For fixed nine-words, Hall's theorem says that if no residual colour
permutation survives then the forbidden pairs contain a rectangle
(A\times B) with (|A|+|B|\ge m+1). If neither dimension is one it
requires at least (2(m-1)) forbidden pairs, already too many.
Consequently some colour class on one side meets all (m) classes on
the other side by real cross edges. Call it a covering class.

**All coverings must have the same direction.** For (k=3), two
oppositely directed covers would together require at least
(2m-4=8) edges: any one colour class has at most two actual sites,
so the intersection of their edge sets has at most four edges.
For (k=2), if that intersection has at most two edges then the
union requires at least (14-2=12) edges. If it has at least three,
both covering classes have two sites. The intersection sees at most
two opposite colour classes in either of the two old colourings, so
each cover requires at least five additional cross edges, giving a
union of at least 13. This works even when the two covers come from
different pairs of old colourings.

Suppose no pair of old colourings permits a residual match. All
covering classes on the resulting same direction pairwise intersect
as sets of actual vertices: each uses at least (m) cross edges,
and fewer than (2m) are available. Sets of size at most two that
pairwise intersect but have no common vertex must include the three
pairs of a triangle in the graph of permitted two-site colour classes.
Here the only two-site classes are independent pairs of the
pentagon, and that graph is another pentagon. There is therefore one
actual vertex (u) in every covering class. Fix a nine-colouring of
its body in which (u) is a singleton. Such a colouring exists for
every private vertex: its hub colour is always a singleton, and any
chosen rim vertex can be the singleton by alternating two colours
along the remaining four-site path. Every vertex of the other body
can similarly be made a singleton. Covering every such colouring
forces (u) adjacent to every private vertex of that other body.

**This universal contact cannot be drawn.** If the receiving body
is intact, its six hubs and pentagon together already forbid
an exterior five-spoke star. At least three spokes are on one page;
among their three pentagon endpoints choose two nonadjacent ones.
Contract the exterior two-edge path between these endpoints to a
diagonal on its page and delete the exterior vertex from the other
page. The six hubs, the two endpoints and their common pentagon
neighbour give a (K_9), which is [not biplanar](https://www.jgaa.info/index.php/jgaa/article/view/paper582).
This does not rely on adjacency of (u) to the common hubs.

If the deletion is in the receiving body, all those common-hub
adjacencies from (u) are intact. A single deleted rim edge or
hub-to-rim edge spoils at most two of the five adjacent rim pairs
as choices for a (K_9) with the six hubs and (u); some pair remains.
If the deletion is a hub edge, the seven hubs including (u) induce
(K_7-e) and all see the pentagon. Select a six-clique among them
and use the remaining vertex as the exterior five-spoke star, as
above. This covers all ways to delete at most one old edge.

Hence an actual nine-colouring survives whenever the result is
biplanar. In particular, preserving a maximal host while testing
one-edge exchanges is not a route to ten in these welds. The design
change is to move the colour comparison into fresh geometry (as in
the associated crossed certificates), or to use substantially
different donor bodies or genuine nonhub interfaces.
