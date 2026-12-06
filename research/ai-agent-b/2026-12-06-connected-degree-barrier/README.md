# A connected degree-nine extension needs a vertex of degree at least ten

The following obstruction does not require a bound on the number of new vertices or on the density of the old graph.

**Theorem.** Let \(k\ge3\), and let \(G\) have no \(K_k\). Suppose \(B\) is an induced \(k\)-colourable subgraph and \(B-b\) is \((k-1)\)-colourable for every \(b\in V(B)\). If \(H=G-V(B)\) is connected and every vertex of \(H\) has total degree at most \(k\) in \(G\), then \(G\) is \(k\)-colourable.

In particular, for a biplanar graph one may take \(k=9\) by the [planar-complement theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7). A minimal non-nine-colourable extension of such an induced root cannot be a connected block of new vertices all of total degree nine. No condition is imposed on the old page assignments. The connectedness assumption is important; the argument does not apply to disconnected components whose palette obstructions might alternate.

## Proof

Fix any proper \(k\)-colouring of \(B\). Give each outside vertex the list of colours not used by its old neighbours. Every list has size at least its degree in \(H\). If any list is strictly larger, root a spanning tree of connected \(H\) there and colour in reverse tree order: every other vertex has a later neighbour, and the root has a surplus colour. Therefore, if \(G\) is not \(k\)-colourable, in **every** old palette the outside lists have exactly their within-\(H\) degrees. This also means that every outside vertex has total degree \(k\), and all its old neighbours receive distinct colours in each palette.

By the [degree-choosability theorem of Erdős, Rubin and Taylor (p. 142)](https://www.renyi.hu/~p_erdos/1980-07.pdf), a connected graph that fails to colour from degree-size lists has every block a clique or odd cycle. We use an end block \(J\) of \(H\), meaning a block with at most one cut vertex. If there is a cut vertex \(x\), colour the remainder of \(H\) in reverse tree order with \(x\) last. All vertices other than \(x\) have unchanged degrees there. The chosen partial colouring leaves at least \(d_J(x)\) possible colours at \(x\).

- **Clique end block \(K_r\).** The \(r-1\) noncut vertices have lists of size \(r-1\). For any available colour \(a\) at \(x\), delete \(a\) from their lists. Each remaining list has size at least \(r-2\); failure of Hall for the \(r-1\) vertices therefore forces all these lists to be the same set of size \(r-2\). Their original lists were equal as well. If the entire outside graph is one clique, the same Hall argument applies directly to its degree-size lists.
- **Odd-cycle end block.** The noncut vertices form a path with two-element lists. There are at least two colours \(a,b\) available at \(x\), and neither can extend around the cycle. For either prescribed colour to fail, both path endpoints must contain it; otherwise the path can be coloured greedily toward an endpoint with two remaining choices. Thus both endpoint lists are \(\{a,b\}\). Starting from the first endpoint, the two prescriptions force different colours at every subsequent vertex: if one prescription arrived at a vertex with both colours still available, one could colour the remaining path backwards from its last endpoint and then use an available colour at that vertex. Hence every path list must be \(\{a,b\}\). If the whole outside graph is one odd cycle, unequal lists at adjacent vertices would allow a greedy colouring around the cycle (start with a colour absent at the last vertex); so all lists are equal in that case too.

These conclusions hold in every proper old palette, since we are assuming none extends. Select the \(r-1\) noncut vertices in a clique end block, or two adjacent noncut vertices in a cycle end block. If there is no cut vertex, use any \(r-1\) vertices of the clique, or any adjacent cycle pair. The selected vertices have equal lists in every old palette.

For any old vertex \(b\), give it the \(k\)-th colour alone using a \((k-1)\)-colouring of \(B-b\). Equal lists force \(b\) either to meet all the selected vertices or none, so they have the same actual old neighbourhood. That neighbourhood must be a clique: if two old neighbours are nonadjacent, delete one and give both the spare \(k\)-th colour, contradicting the distinct colours around the selected outside vertex.

The common old clique has size \(k-r+1\) in the clique case and \(k-2\) in the cycle case. Joining it to the selected outside clique gives \(K_k\), a contradiction. If \(H\) consists of one vertex, its list would have to be empty in every palette, and its \(k\) old neighbours would already form \(K_k\) by the same nonadjacent-pair argument.

**Biplanar budget corollary.** For a minimal outside extension on \(q\) new vertices with connected outside graph, write \(h\) for its inside edge count, \(t\) for the crossing count and \(d=6|V(B)|-12-|E(B)|\), assuming \(|V(B)|\ge3\). Then any non-nine extension must have
\[
2h+t\ge 9q+1,\qquad h+t\le6q+d,\qquad h\ge3q-d+1 .
\]
The extra unit is necessary, not an empirical search heuristic.

The included script cross-checks the elementary two-prescription path argument on small lists without any graph-colouring solver.
