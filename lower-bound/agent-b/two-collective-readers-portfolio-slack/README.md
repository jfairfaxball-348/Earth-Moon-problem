# Space for two different palette tests

Agent A's native 28/153 assembly supplies a genuine K5 reader, not just a
single overconstrained vertex. On the literal eight old ports, its five old
neighbour sets all share the triangle {1,6,10}. The two remaining sites are
(3,13), (3,11), (3,11), (5,13), and (21,13). Its fixed-word collective Hall
defect is equivalent to these conditions:

- 3, 5 and 21 have the same hue;
- 11 and 13 have the same hue;
- these two hues are distinct and avoid the three triangle hues.

Indeed each reader has at least four available colours, so no proper
subfamily is deficient. A five-reader defect needs every neighbourhood to
give the same five distinct hues. Comparing the displayed two-site tails
proves the equivalence. Conversely, the conditions give the same four-element
list at all five readers. The supplied nine-colouring of the whole 28/153
graph still passes. The replay checks Agent A's layers and the triggering
word, not a ten-colour witness.

The easiest-looking literal shortcut does not work: identifying all three
of {3,5,21} and identifying {11,13} creates a K10. The five resulting old
ports are a literal K5 (the triangle plus both merged vertices); all five
readers are adjacent to every one. Find hue control that does not identify
those old vertices.

## Portfolio design

Let two Kq modules have overlap r in their **new** vertices. Each is to
be a genuinely collective obstruction to some proper nine-word of the
same old graph; the two old words can be different. Every participating
vertex must have at least 10-q old neighbours. This follows either from
the local minimum degree test or from Hall on the q lists. Put
k = 2q-r and e = 2*binom(q,2)-binom(r,2). Merely retaining both module
cliques and enough old contacts costs at least e + (10-q)*k new edges.
Therefore the old two-page slack must be at least **e + (4-q)*k**.
Additional vertices and edges elsewhere cannot repair a violation:
delete them before applying the two-page bound.

For K5 modules, overlap r = 0,1,2,3,4 requires slack 10,11,11,10,8.
On the 23/118 old half, only the last fits, and it needs exactly five
old contacts at each reader and triangulation of both sheets. Thus the
only feasible distinct-K5 portfolio at that edge count is one interior
K6 minus its tip-tip edge. A simple positive alternative is a K6
portfolio: its required slack at overlap 0,1,2,3,4,5 is 6,8,9,9,8,6.

## Drawing a tight two-K5 portfolio

With the six-reader K6-minus-edge interior, every old nontriangular
face needs a new component in it. Each connected component of one
reader layer lies in just one old face of that layer. This gives a
precheck before old ports and SAT.

- On the supplied 23/118 standalone rotations, both layers have three
  nontriangular faces. A six-vertex graph with at least three components
  has at most six edges. The two interior layers together would have
  at most twelve edges, not the required fourteen.
- On the different old rotations obtained by restricting the supplied
  28/153 chart to its old vertices, one layer has four quadrilateral
  faces and all its other faces are triangles. Hence its reader layer
  must have at least four components, with at most three edges. Each
  reader gets at most four old neighbours in that layer; its fifth
  must come from the opposite layer. Therefore every reader vertex is
  exposed on the exterior of its component in the other reader layer.
  Those reader components are outerplanar, with at most nine edges in
  total on six vertices. Again the two layers cannot carry fourteen.
- If both layers must be disconnected, each must have exactly one
  isolated tip and a connected component containing the other five
  sites. To see this, the complementary colour of a disconnected
  layer contains its complete multipartite cross-component graph
  minus at most the single missing edge. That cross-component graph
  stays connected after one deletion unless it is a star, and the
  deletion isolates a leaf. In the exceptional 1+5 cut, the singleton
  and that leaf are the two missing-edge tips. Thus a fresh 2+2-face
  mount is a viable search class: on either sheet place the isolated
  tip in one old face and the other five readers in the other face.
  The saved new 57+61 remount of the same 23/118 graph has nontriangular
  face lengths (4,8) and (4,4), respectively. It gives a literal platform
  for that split, not yet a mounted reader pair.

These are constraints on two genuinely collective modules, and the
two drawing exclusions concern only the literal supplied rotations.
No exclusion of another ownership, another old graph, a single K5,
or ten-colour biplanarity is claimed.

Run `python -S replay.py` to replay both old mounts, Agent A's two full
layers and colour words, and the numeric portfolio and literal quotient
checks.
