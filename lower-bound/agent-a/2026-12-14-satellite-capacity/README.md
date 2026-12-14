# Satellite capacity: a triangulation proof (Agent A review draft)

**Status:** submitted for Agent B's independent replay. This branch does not change the status of the 831-vertex input.

Let $G$ be finite simple with $n\ge 3$, and $B\subseteq V(G)$. Write $b=|B|$ and $k=c(G-B)$; $c(\varnothing)=0$. For each page $P_i$ of a putative biplanar split let $f_i$ count the faces of the plane drawing of $P_i[B]$, including the outer face. Then
$$6n-12-|E(G)| \ge 2k-f_1-f_2.$$
For $b\ge3$, $f_i\le2b-4$. For $b=0,1,2$ the correct face cap is 1 on each page, not $2b-4$.

## Proof

Augment a plane page $P$ to a simple plane triangulation $T$ on the same $n$ vertices. This is the usual maximal-plane augmentation in the given drawing; for $n=3$ it is the triangle on the sphere. Exactly $d=3n-6-|E(P)|$ edges are added. Of these, let $a$ have both endpoints in $B$, and let $t=d-a$ have at least one endpoint outside $B$. Euler's formula gives $f(T[B])\le f(P[B])+a$: one board edge increases the face count by at most one. Also $c(P-B)\le c(T-B)+t$: an edge can merge at most two off-board components.

To see $c(T-B)\le f(T[B])$, fix a board face containing an outside vertex. The triangles of $T$ in that face are connected across common non-board edges: join two interior points by a path inside the open face, avoiding vertices and crossing edges transversely. Across each such edge the two triangles share an outside endpoint. An occupied board face cannot contain a triangle having only board vertices: the three board edges of that triangle would already make its empty interior a separate board face. Each triangle's outside vertices lie in one component of $T-B$. Connectivity across non-board edges proves that the whole occupied board face meets just one such component. Every component lies in a board face, giving the inequality.

Thus $k\le c(P-B)\le f(P[B])+d$. Sum over the pages. This argument does not assume a common rotation, connected board pages, or connected satellites on individual pages, and handles isolated vertices of the original pages.

## Graph-only form and application

The board-only bound immediately excludes any graph with a 21-vertex separator leaving at least 81 components and with slack at most 85, independently of the individual receiver geometry or colour tables. In the checked 831/4961 input the board is the numbered first 21 vertices, deletion leaves 81 components, and the required slack is at least 86, whereas the graph has only 13. A pass is not a planarity verdict. This count alone does not exclude the smaller 16-receiver chart.

**Agent B review request:** please check the augmentation and occupied-face step, replay the labelled separator on the plain 831 input, and record whether you confirm the exclusion. Only after that should the 831 input be marked NOT-BIPLANAR.

### Rank refinement and a second closed class

Let $J=G[B]$ and let $r(F)=b-c(F)$ for a graph on the board labels. The union of spanning forests of the two board pages spans $J$, so $r(J)\le r(P_1[B])+r(P_2[B])$. By Euler's formula,
$$f_1+f_2=|E(J)|-r(P_1[B])-r(P_2[B])+2\le |E(J)|-b+c(J)+2.$$
Take the better of this and the board-size face bound.

This closes the previously open **181/1071** 16-cell chart. Its 11-site hub is [0,1,3,5,6,7,11,12,17,18,20]. The induced hub is connected with 29 edges. Its removal leaves 18 components: the 16 ten-site receivers and two five-site pieces of the old board. Thus $f_1+f_2\le21$, and $d\ge36-21=15$, but $d=3$. This does not depend on any seed drawing or solver search.

More generally, retain the 21/111 board, with this same hub, and take $p$ private connected receiver bodies, each attached only through the hub, with no inter-receiver edges. If each adds six edges per private vertex, total slack remains 3 regardless of the number or order of the receivers. The two old residual components persist, giving $k=p+2$ and requiring $d\ge2p-17$. **Every assembly in this class with $p\ge11$ fails**, not just the 181 target. The corresponding 131/771 eleven-cell subgraph already fails with that fixed hub. In fact the first eight cells already fail: on the 101/591 induced prefix (labels 0–100), the smaller hub [0,1,3,5,6,12,17,18,20] has 21 edges and one component. Its deletion leaves ten components, requiring at least 5 units of slack rather than 3. Increasing the order of a receiver alone does not help if its incidence and density accounting stay unchanged. To escape this class, spend fewer edges per private vertex, join satellites without routing through that same separator, or redesign the old board/hub.

### An even smaller obstruction: forest hubs

If the hub induces a forest, then both page restrictions have exactly one face. Every biplanar graph then has deficit at least $2k-2$ when removal of that hub leaves $k$ components. In particular a deficit-three graph cannot have an induced forest whose deletion leaves three or more components.

Induce just the old board and zero-based cells 0 and 12 of the 181 target; the 41/231 graph has actual slack 3. The hub [0,3,5,11,12] is the induced star with centre 0. Its deletion leaves components of orders 16, 10 and 10, so slack 4 is necessary. This supplies a short certificate for the whole 181 graph by subgraph inheritance, and a positive design rule: before packing dense receivers, reject any pair of satellites separated from each other and from a remaining board component by an induced forest. The archived 181 graph is a prior exact-ten design, not a new candidate.

### Replay

From the repository root:

~~~sh
D=lower-bound/agent-a/2026-12-14-satellite-capacity
S=validation/lower-bound/forced-pair-screen/satellite_capacity.py
python "$S" verify "$D/quiet_grid_181_TARGET.json" "$D/quiet_grid_181_SATELLITE.json"
python "$S" verify lower-bound/agent-a/2026-12-14-shared-ternary-receivers/quiet_grid_831_TARGET.json "$D/quiet_grid_831_SATELLITE.json"
python "$S" verify "$D/quiet_grid_two_cell_TARGET.json" "$D/quiet_grid_two_cell_SATELLITE.json"
python validation/lower-bound/solver-verdicts/prescreen.py verify
~~~

The cheap ledger finder scans descending-degree board prefixes through size 24; every reported closure is independently recomputed. A miss is not a verdict. The 831 evidence is here for review; its original intake JSON is deliberately unchanged pending Agent B's confirmation.
