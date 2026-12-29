# Exact one-deficient-hub classification applied to low Gallai components

29 Dec 2026. Imported all-order theorem, complementary to [Agent 3's signed hub color budget](../agent-3/HUB_COLOUR_BUDGET.md). Not a new proof of that theorem or a universal occurrence argument.

Cranston and Rabern, [Beyond Degree Choosability](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v24i3p29/pdf/), EJC 2017, Main Lemma and Figure 1, give an exact list/AT characterization for a 2-connected graph J with a distinguished vertex v whose prescribed lists have size d_J(v)−1, all others d_J. For d_J(v)≥3, the only nonchoosable cases are complete J and three explicit exceptional types: a triangle with three paths from the hub v to its vertices, all paths odd length or all even length (subdivide the indicated spokes by any even number of vertices); or the Moser spindle with the distinguished degree-four vertex. The d_J(v)=2 case depends on J−v being a Gallai tree. Thus every exceptional noncomplete case has hub degree 3 or 4. This theorem is unconditional and arbitrary order.

## Application

In a minimum non-11-colorable graph G, let C be any connected component of original degree11 vertices (a Gallai tree), and let v have original degree12. Assume it has at least two neighbors in C. Choose a smallest connected induced subgraph K of C containing **all** neighbors of v in C. Then J=G[K∪{v}] is 2-connected:
* deleting v leaves K connected;
* if deleting another vertex w disconnects K, every component of K−w contains a marked neighbor of v, for otherwise delete that whole unmarked component from K, contradicting minimality. Thus v links all components;
* if K−w remains connected, at least one marked neighbor survives, so v still attaches.
The 2-connected condition is not silently assumed from arbitrary low component structure.

Deleting J from G gives lists of size at least d_J(u) on all u≠v, and d_J(v)−1 at v. If the pair is AT/list-choosable, the smaller coloring extends, contradiction. Hence:
* If d_C(v)≥5, J must be complete. In particular all contacts form a clique, and in fact K consists exactly of the contact clique (by minimality).
* If d_C(v)=3, the minimal connector either is a contact triangle (giving K4 with the hub), or consists of a triangle with three disjoint stems to the marked neighbors, its spoke paths extended to v all of the same parity. This includes zero-length stems in the all-odd case.
* If d_C(v)=4, either the contacts form a clique, or the minimal connector is exactly the Moser spindle minus v (two triangles joined by an edge between their noncontact vertices).
* If d_C(v)=2, the main lemma is silent because K is Gallai; use Agent 3's signed bounds.

As a particularly simple consequence, a degree12 vertex cannot have ≥3 neighbors in a tree component of original degree11 vertices (or more generally any connected triangle-free Gallai patch), recovering a known signed-budget consequence from Agent 3. For all-order clique-block components, the exact minimal connector description rules out mixed branch patterns, long paths not of the listed parity, and all nonclique contact sets of size≥5. A high degree13+ hub is not covered by this one-deficient theorem; use Agent 3's generalized hub saving threshold or the two-source/multi-source framework.

The imported result may help charge low12 hubs adjacent to large original degree11 components using both link cycles. It is vacuous for the known isolated degree11 stress family, so cannot by itself finish unavoidability.
