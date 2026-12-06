# Clique grafts inside two vertex-rotation disks

A biplanar graph stays biplanar after a compatible planar graft in
each of the two small disks replacing one of its vertices. Put the
new clone vertices on a disk boundary, cut the old incident rotation
into contiguous sectors, and attach each sector to its boundary
clone. Adjacent sectors can share their cut endpoint. A clone
strictly inside that disk takes no old spokes on that page; in the
models here it always lies on the boundary on the other page.

This file enumerates complete-graph cores for this local construction.
The two page embeddings may have different clone orders. An
outerplanar-only K7 split is impossible. Allowing two interior
clones in one of the disks changes the answer:

| Local clique | Interior counts | Compatible ordered second boundaries (and interior sets) |
| --- | --- | ---: |
| K7 | (0,0), (0,1), (1,1) | 0 in each case |
| K7 | (0,2) | 420 |
| K7 | (1,2) | 600 |
| K7 | (2,2) | 800 |
| K8 | every pair of counts with at most 2 per page | 0 in each case |

Counts fix the first boundary's cyclic label order and its interior
labels, and count rotations and reversals of the second boundary
separately. The two interior label sets are required to be disjoint.
These are results for this wheel-disk model, not a statement that K7
or K8 is nonbiplanar as a graph.

For a proposed pair of boundary orders, it suffices to enumerate
maximal triangulations of the two disks. Extending the first page
within the disk can take some chords away from the second page but
cannot make the second nonplanar. The complement of its maximal disk
is inside some maximal second disk exactly when the clique edges
have the desired partition. The zero-, one- and two-interior polygon
atlases use sector subdivision as in the
[separating-disk proof](../2026-12-06-separating-disk/README.md).
Run `python3 verify.py` for the complete small core replay.

## Why K8 cannot expose all eight clones through two faces

There is a direct obstruction stronger than the bounded K8 atlas.
For two planar layers of a complete core, call a clone exposed on a
page if it lies on the selected face for external attachments.
Place one new vertex inside each selected face and join it to the
exposed clones, then use the **same new label** on the two pages.
If a clone is exposed on both, keep just one copy of its spoke.
If all K8 clones were exposed across the pages, the augmented union
would be K9. This contradicts the
[Battle–Harary–Kodama theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7).
Thus a K8 replacement using just one exposure face per page leaves a
clone with no external attachment. That clone has degree seven and
cannot affect whether the graph is nine-colourable. In this model it
can be discarded; a larger clique offers no escape from the K7 limit.

The same contraction argument applies without choosing faces. In a
biplanar graph containing a designated K8, if the outside vertices
induce a connected graph on each page, contract the outside set to one
vertex in each page. If every core vertex has a neighbour outside the
core, the union after contraction again contains K9. In particular a
10-critical biplanar graph containing K8 must have its outside set
disconnected on at least one page. More generally, no single connected
outside component from each page may jointly touch all eight core
vertices. This is a necessary condition on the supplied planar split,
not a ban on K8 subgraphs.

## How the search tests colour

For a fixed parent vertex, the rest of the graph does not change.
After fixing the distinct clone colours up to a global permutation,
the nine-colour test is one unchanged scaffold with only different
list constraints at its vertices. Every proper scaffold colouring
also gives an ordinary Hall matching test on the clone palettes.
With distinct cut points, one root-level screen uses the parent colouring: if a q-clone
Hall obstruction exists, at least 10−q colours hit all q clones.
A colour occurring n times among their parent's neighbours needs
at least max(0,q−n) duplicate incidences and must satisfy 2n≥q.
The two k-sector rotations account for only 2k duplicates in total.
Failing all these budgets certifies a nine-colouring extension for
every split of this root under those distinct-cut assumptions, before
optional cofacial edges.

The construction is a potential search route only. A witness still
requires two independently checked plane layers and a certified
chromatic lower bound.

## Bounded search receipts

The bounded pilots and their raw counts are in [trials.json](trials.json).
No witness was found. Raw choices can repeat the same graph, and
low-degree filters are search choices, not exhaustive exclusions.
Extending clone-only additions to permit optional scaffold chords
produced 1,620 exact list-colouring calls, all with explicit proper
nine-colourings, across 3,441 confined option families.

## A concrete three-face K8 graft

The obstruction suggests a different construction, not just a larger
wheel. In the 38-vertex biplanar parent, deleting label 8 leaves one
exterior carrier on the first page, with eight old neighbours, and
two carriers on the second page, with nine and fourteen old
neighbours. Give the three carriers **one, two** attachment faces
respectively in an actual two-layer K8 fitting. The three face
boundaries together can expose all eight vertices.

Each carrier with its old root is planar. Split that root in its
cyclic neighbour order, add the temporary facial cycle on the clone
labels, and glue the carrier into the selected core face along that
cycle. Different carrier faces have disjoint interiors. The union
then uses the eight clique labels with outside attachments supplied
through three faces, so the one-face-per-page K9 argument does not
apply.

The [explicit 45-vertex fixture](K8-multiface-demo.json) gives two
disjoint planar edge sets and their rotations. Every K8 vertex has
at least two neighbours outside the core. It also has a proper
**nine**-colouring, so it illustrates the geometry rather than
raising the lower bound. Run `python3 verify_multiface_demo.py` to
check the labels, colours and both sphere rotation systems. Forty-four
sampled carrier placements independently passed literal planarity
and were given proper nine-colourings; fifteen had at least two
outside neighbours at every clone.
