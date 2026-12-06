# Every two-edge cone repair over labelled root 00 is excluded

Take the labelled 21-vertex, 99-edge body root 00 encoded in
`input.json.gz`. Delete exactly two original edges, insert two distinct
original nonedges, and then add one universal vertex. The resulting
22-vertex graph is never a ten-chromatic biplanar graph. This permits
arbitrary repartitioning of the old edges between the pages. It says nothing
about other roots, larger repairs, or a non-universal new vertex.

## Why the finite scope is exhaustive

A biplanar graph with exactly `6n-12` edges is the edge-disjoint union of
two planar triangulations. Such a union is 5-vertex-connected. To see this,
suppose a set S of at most four vertices disconnects it. In each plane
triangulation, choose a component A of the triangulation minus S. The
boundary of the union of closed triangles incident to A lies in the
embedded graph induced by S: an edge incident to A has both faces in that
union, and an exposed edge has both endpoints outside A but adjacent to
it. This boundary separates a vertex of A from a vertex in another
component, so the graph on S contains a cycle in each page. A forest
embedded on the sphere cannot separate it. Two edge-disjoint simple
cycles on at most four vertices cannot exist: a triangle uses three
edges and any other triangle shares an edge; any cycle of length at
least four would need at least seven edges in total. This contradicts
edge disjointness of the two pages.

Here the cone has 120 edges, so any possible body must remain connected upon
deleting any three old labels (delete those three and the apex in the cone).
On deletion of the two fixed old labels 10 and 19, the original body has a
split into two nonempty sides with no crossing edges. For a repaired body
to survive deletion of these two labels and any third, both new edges
must cross the split and they must be vertex-disjoint. Otherwise deleting
one of their endpoints removes all surviving crossing edges. The labelled
input verifies the split and leaves exactly 3,240 candidate pairs of
insertions, against all 4,851 pairs of deletions.

## Independent replay

```sh
python3 verify.py
```

The checker uses only the Python standard library. It independently
reconstructs every surviving repair from the labelled input, using bitsets
to build the following exact sieve (counts are disjoint):

1. 408,134 repairs have a verified old separator of at most three labels.
2. 15,293,378 repairs have an explicit old proper eight-colouring, which
   extends with a ninth colour for the new apex.
3. 15,728 remaining repairs have a cone edge in fewer than two triangles.
   A triangulated page would require two different triangular faces
   incident to that edge, so this is incompatible with saturation.

The final residue is empty. The earlier fast C++ enumeration had 15
unclosed repairs before the last 15 explicit palette vectors were added.
The independent replay does not invoke a solver or infer anything from
solver timeouts. The original C++ bitset search kernel is supplied for
reference; `verify.py` is the standalone evidence replay.
