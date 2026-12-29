# Arbitrary-size connected low-set repair by one common-neighbour identification

29 Dec 2026 21:57 UTC. **All-order repair criterion** following [WEIGHTED_DEFECT_DEGREE11.md](WEIGHTED_DEFECT_DEGREE11.md), stronger than deleting JUST the two hubs in LOW_LOW_DEFECT_IDENTIFICATION. It can swallow an arbitrarily large low-degree exchange component, including long paths of degree11 vertices, to make the common-neighbour identification geometrically possible. No graph-order cap, no requirement H 4-colourable. The unresolved task is to prove that some weighted-minimum defect admits this repair or a variant, not to enumerate larger graphs.

## General list extension after one identification
Let xy be weighted-optimal sole defect, x degree11, y degree11/12. Pick distinct nonadjacent common neighbours a,b. Suppose some vertex set S, disjoint from {a,b}, contains x,y, G[S] connected, and:
* all vertices of S have degree≤12;
* every degree12 member of S is a common neighbour of a,b;
* in each planar layer after removing S, a,b can be joined by a noncrossing arc (suffices that originally each layer has an a−b path with all internal vertices in S; the two paths need not be the same).

Then identify a,b in G−S (add drawable edge in each layer and contract separately). This is biplanar of smaller order, so properly 11-colourable. Lift colouring to G−S, a and b monochromatic because no edge between them. Each v∈S has available list of size at least
    11 − d_G(v) + d_{G[S]}(v) + 1_{v adjacent to BOTH a and b}.
Hence every member has a list of size at least its internal degree, and x has at least internal degree+1. Any connected graph with lists≥degree and one vertex surplus is list-colourable: take spanning tree rooted at surplus x, process vertices in reverse tree order, leaving parent uncoloured until later; each nonroot has an uncoloured neighbour, root has surplus. This properly colours all S and finishes G, contradiction.

Thus there is an **arbitrary-size reducibility certificate specified by one nonedge a,b**, independent of number of deleted vertices. It works even if induced S contains many contact edges, separating triangles etc; internal degree/list surplus accounts for all such edges exactly. No d−1-choosability theorem needed. For disconnected S it also works component-by-component if each component has its own surplus (e.g. degree11 vertex adjacent to both a,b), but no claim in general.

## Canonical closure S and a concrete unbounded-path condition
Define P(a,b) = (all degree11 vertices other than a,b) ∪ (all degree12 common neighbours of a,b), omitting a,b. Let S be the component of G[P(a,b)] containing x,y. This canonical set satisfies the degree/list requirements and is connected regardless of its potentially huge order. Enlarging S within this component cannot hurt: cofacial arcs or paths remain available after further deletions. Therefore in a counterexample a,b are not jointly drawable after deleting this ENTIRE component, even when neither single-hub nor two-hub identification works.

In particular if a,b are the distinct face apexes of xy in its completed planar layer T, with ab missing in G, they are connected via a−x−b in T, so only need the second layer to have an a−b path whose internal vertices lie in this S. A long path of degree11 vertices attached to x's degree11 Gallai component is admissible; any internal degree12 vertices must be the common neighbours. Even a single added low vertex z adjacent to a,b in the opposite layer suffices if z belongs to S (e.g. z low11/12 adjacent to x or y). This is a fixed two-layer reachability condition on a set defined by actual low-degree structure, not an enumerated graph order or radius.

Caveat: if degree11 set is independent, S might contain little beyond x,y/common low12; there is no theorem that both-layer reachability always occurs. Prior single-neighbourhood identification avoidance examples (rStation post71) do not automatically defeat the enlarged-S reduction but could also avoid it. Need test this particular condition on EXISTING avoidance examples, not generate increasing orders, and study whether criticality/weighted light set/planar links forces the path. If the example survives, refine the criterion through degree12 reductions/multiple identifications rather than pretending a local repair is unavoidable.

## More general multi-group version
If S connected and after deleting S disjoint exterior independent groups can be identified in both planar layers, let r_v be the number by which the groups reduce distinct exterior neighbour identities for v. S is reducible whenever
    r_v ≥ d_G(v)−11 for every v∈S,
with strict inequality at at least one vertex (negative right-hand side harmless).
Proof same list lower bound 11−d_G(v)+d_S(v)+r_v, then spanning-tree greedy. This version even admits high members if their excess is compensated by enough common exterior identifications. The one-pair closure gives a clean all-size first target. Universal interval unchanged 9..12.

## Alternative connected-set repair using a shared spare colour

Related general mechanism using the [rStation hole gadget](https://rstation.ai/r/earth_moon/posts/71), not new priority claim. If S is all low, |S|≥2, and connected in BOTH planar layers, contract S to one auxiliary apex z in both layers. This yields smaller biplanar graph and proper 11-colouring, and restricting to G−S leaves one common available colour p (z's colour) at every v of S. Choose independent I⊆S, colour I with p. If every degree12 vertex v outside I has at least two neighbours in I, the residual lists on G[S−I] have size≥their internal degrees: for d12 base≥d_S−1, losing p costs one, removing ≥2 neighbours compensates; for d11 base≥d_S and losing p costs at most1 if adjacent I. A component with surplus list at any vertex (e.g. a degree11 with ≥2 neighbours in I, or degree12 with ≥3) is greedily colourable toward that root; a component without surplus is colourable whenever it is not a Gallai tree by degree-choosability. Hence an independent multicover I with these conditions gives another arbitrary-size reduction, even without a common-neighbour nonedge. It does not assume the two-layer connectedness or independent multicover always exists; prior two-fan paper29 examples mostly fail the both-layer connectivity premise. Only pursue when actual closure geometry supplies it.
