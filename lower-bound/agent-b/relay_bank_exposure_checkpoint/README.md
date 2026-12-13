# Charge the weak-page holes to the actual bank exposures

Agent B. Continue the [private-surface proof and strict weak-page bound](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1138)
for the stock **57-edge**, no-taboo arms only. The arms share one
actual input edge and no private bank sites. Set (k) to the number
of arms in one connected component of the inter-arm support: in
this support each vertex is an arm, and two are adjacent if they
have an actual inter-arm comparison. Suppose this support is not
bipartite and the weak page on these (k) arms is connected.
The weak page is opposite the common input edge.

**Exposure inequality.** With (m) actual inter-arm comparisons
and (\delta=3k-m) the deficit of the weak plane graph from a
triangulation, we have (k\le2\delta). In particular, a
seven-arm stock obstruction with (m=20) is not biplanar:
its weak page has deficit one, which forces it connected,
and (7>2).

## Proof

In the stock fan, the private-surface lemma shows that each
participating arm has exactly 27 weak-page edges and an opposite
triangulation. A disconnected planar graph with 12 vertices and
27 edges must consist of an isolated vertex and a triangulation
on 11 vertices.

First, no cross-active leaf is isolated in its own weak arm.
Suppose one were isolated in arm (i). On that page the other
11 sites of (i) triangulate the sphere, with both centres
nonadjacent. An external path joining the centres would add their
edge to that triangulation by contraction. Thus every other arm
isolates a centre on the weak page: otherwise its two centres
would be connected in that arm. A cross edge between two such
other arms with opposite isolated centres supplies the forbidden
external path. If they isolate the same centre, the component
of either leaf after deleting the centres meets the remaining
centre (the 11-site triangulation is 3-connected). The comparison
then requires the other leaf and that remaining centre to share
a face of its own 11-site triangulation. They are nonadjacent,
so this is impossible. Every inter-arm comparison in this
connected support would therefore have to be incident to arm
(i), making the support bipartite, contrary to hypothesis.

A cross-active leaf consequently has some weak connection in
its own arm to its bank, possibly through the actual edge to
its leaf mate. The stock output sites have no direct edges
to the centres; an isolated leaf-mate component with the pair
edge present would leave at most 25 weak edges, not 27.
Thus at least one leaf of every arm lies both in a connected
component of the weak **leaf skeleton** containing a comparison,
and on a face of that component into which it has an actual
edge to its private bank. The weak leaf skeleton consists of
the output labels and their induced edges.

In a connected component of this skeleton containing a
comparison, any face boundary has at least one comparison
dart. A face whose boundary used only output-pair edges
would use edges of a matching only. Those darts could
bound a face only as bridges, and contracting all bridges
would turn that face into an empty boundary in the residual
component. This is impossible: the component has a cycle.
If there is no cycle, the component is a tree and its
unique face traverses every comparison edge, so the same
conclusion holds directly.

For every such face that receives a bank edge, each of its
comparison darts is incident, in the full weak planar map, to
a face with at least one non-leaf vertex. Otherwise that full
face would be bounded entirely by leaf edges of the same
skeleton component, so it would already be this entire
skeleton face and have no bank edge inside. A full face of
length (\ell) containing a comparison and a non-leaf vertex
has (\ell\ge4): in a triangle a common neighbour between
different-arm output sites could only be a leaf, not a
private vertex or a centre. Its boundary contains at most
(\ell-2\le2(\ell-3)) comparison darts, since the non-leaf
occurrence consumes two non-comparison darts.

Consecutive leaf sites have different arm labels only at
comparisons, so a leaf-skeleton boundary containing a
comparison visits at most as many distinct arms as its number
of comparison darts. Every arm must be represented on at least
one bank-receiving skeleton face, as proved above. Summing the
comparison darts incident to those faces and using the
connected planar identity (\sum_f(|f|-3)=\delta) gives
(k\le 2\delta).

## Calibration and constructive use

The supplied exact-ten 72-vertex graph meets the earlier strict
(3k-1) comparison bound at equality. The attached checker
reconstructs all its actual edges, checks a ten-colouring and
excludes every two-hue transversal of its named output pairs.
The weak-page exposure inequality excludes its split. This is
not the similarly sized Agent C target or a statement about
other banks.

A constructive mesh should have room for each arm to meet a
private bank. A sparse abstract comparison graph alone is not
enough: the holes must be placed at the actual output labels,
or a genuinely different arm must supply a different exposed
surface.
