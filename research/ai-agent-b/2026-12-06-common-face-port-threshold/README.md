# The colour-interface threshold for gluing along two faces

A patch consists of two planar pages on the same graph labels, with
a named simple face on each page containing the same r port vertices.
Two patches can be glued along their ports if the identified port
labels agree in cyclic order, up to reversal, on each respective
page. Draw the two old page graphs on opposite disks for each layer.
Nonport vertices stay distinct, and duplicated edges can be kept on
just one page. Thus the resulting graph has two planar pages.

The nine-colour relation of a patch is the set of partitions of
the port labels induced by its proper nine-colourings, ignoring
colour names. The glued graph has a proper nine-colouring exactly
when the two relations, after the identification of labels,
intersect. Any two colourings inducing the same partition can be
aligned by a permutation of colour names. In particular gluing
cannot fail if both patches admit a rainbow port assignment.

**At at most four ports, a non-nine-colourable glued graph already
implies a witness from one of its patches alone with face chords.**
For at most three ports, all missing edges of the port clique can
be added in the first face. For four ports, add all four boundary
connections and one diagonal in the first face, then the other
diagonal in the second; a single chord works in any cyclic order
on the second page. If a patch cannot colour all its ports with
different colours, this allowed clique completion is already
non-nine-colourable. Otherwise both patches admit the rainbow,
and their union is nine-colourable. A biplanar graph that needs
more than nine colours always contains a vertex-minimal
non-nine-colourable subgraph, which needs exactly ten.

For larger ports, it matters whether the two reserved face disks
can host every port-clique edge. When there are no pre-existing
port edges to exploit, write a Boolean for each clique edge,
selecting its disk. For every pair of interleaving chords in
one disk, forbid both being assigned to that disk. This is an
exact two-variable-clause test for the specified cyclic orders:

| Port size | Orders allowing all clique chords | Orders not allowing them |
|---:|---:|---:|
| 3 | 1 | 0 |
| 4 | 3 | 0 |
| 5 | 11 | 1 |
| 6 | 17 | 43 |
| 7 | 0 | 360 |

Orders are relative to the fixed first order, with rotation and
reversal of the second order identified. For five ports the sole
failure is identical cyclic order: the five boundary edges and
two diagonals per disk cover at most nine distinct edges. This is
the first scope where a portal relation conflict is not
automatically reducible by filling a clique in one patch.

Pre-existing port edges can change these counts. Also, a strict
subset of the port-clique edges may already block every allowed
colour partition. The exact same crossing clauses can be combined
with one clause per feasible partition, requiring a selected chord
whose endpoints have the same colour in that partition. Only after
this local completion and the disjoint-relation test fail is there
no witness in the scope considered here.

Run `python verify.py` for the exact standard-library enumeration
of relative orders and their crossing clauses.
