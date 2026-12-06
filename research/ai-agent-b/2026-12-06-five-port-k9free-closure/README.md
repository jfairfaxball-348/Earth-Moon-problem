# Complete port-augmentation closures on three labelled roots

For the archived **21- and 33-vertex roots**, select any set of
at most five vertices, add any edges between the selected vertices,
then take any subgraph. If the result is biplanar, it is
nine-colourable. For the archived **38-vertex root**, the same claim
holds with up to **six** selected vertices, and every resulting graph
is nine-colourable even without the two-page assumption.

It suffices to choose exactly the stated number of ports, since a
smaller set can be extended and optional edges can then be omitted.
For a port set with a proper nine-colouring in which the ports
are all distinct, that palette extends even to the whole port
clique. Where no such palette is archived, we instead check a
clique augmentation containing all proposed additions.

### Literal certificate for an augmentation

Write D for the edges deleted from a fixed host H. A K9-free
subgraph has D meeting the edge set of every archived literal K9.
A proper-nine palette on H−D exists as soon as D contains
all original monochromatic edges of one archived palette.
The verifier branches on deleting an edge of a still-unhit
K9. It rejects a branch immediately when some actual palette now
colours the entire remaining graph. Exhausting the branches proves
every K9-free subgraph is nine-colourable. A vertex deletion only
takes a further subgraph, so the same colourability conclusion
applies. Biplanar graphs are K9-free.

The hardest order-21 augmentation has a literal K10. Every
K9-free subgraph deletes from that clique either two disjoint edges
or all three edges of a triangle: otherwise the missing edges are
pairwise intersecting with a common vertex, leaving a K9 at the
other nine vertices. Across the 630 disjoint-pair choices and
120 triangle choices, all 750 resulting graphs have literal
proper-nine palettes. The archived verifier also checks this case
with the same general deletion-branch argument.

### Exhaustive scope

| Root order | Port size | Covered by rainbow palettes | Covered by augmentation certificates | Unresolved |
|---:|---:|---:|---:|---:|
| 21 | 5 | 20,247 | 102 | 0 |
| 33 | 5 | 237,330 | 6 | 0 |
| 38 | 6 | 2,760,681 | 0 | 0 |

The 95 listed augmentations reduce to 52 directly certified
graphs and 43 explicit literal isomorphisms. Some port sets are
covered by subgraphs of the same augmentation, explaining why
the number of exceptional sets need not equal the number of hosts.

Run `python verify.py` with the standard library. It checks
the palettes and literal clique labels, replays each branch cover
and isomorphism, and regenerates the complete subset coverage.
The two-layer graph labels are fixed inputs recorded in the
archive: this is not a claim about all graphs on those orders.
