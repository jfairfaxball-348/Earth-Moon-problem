# A boundary budget for saturated and nearly saturated cores

For a simple graph on $v\ge3$, write its two-page deficit as $6v-12-e$. Let $G$ contain a proper induced subgraph $S$ on at least four vertices with two-page deficit $d\in\{0,1\}$. Let $B$ be the vertices of $S$ with a neighbour outside $S$.

A **corner certificate** records the number $q$ of occupied-face corners in $B$ and certain necessary edges in ($G[B]$):

* For a triangular face use $q\in\{0,1,2,3\}$ and all edges of a clique of order $q$ in $B$.
* On a possible quadrilateral face, up to two corners can be counted without requiring an edge; three require a two-edge path on those corners; four require a 4-cycle.

Let $M_d(B)$ be the maximum sum of the corner counts over two certificates with **edge-disjoint** required edge sets, using triangles on both pages for $d=0$, and allowing a quadrilateral on the second page for $d=1$. This deliberately relaxes facial incidence and permits common corner vertices. If $G$ is biplanar, its deficit is at least
$$d+6-M_d(B).$$

## Proof

Restrict each page to $S$. The two planar deficits add to $d$. A simple planar graph on $s\ge4$ with at least $3s-7$ edges is connected and 2-connected: a disconnection allows at most $3s-9$ edges, and summing bounds on opposite sides of a cut vertex gives at most $3s-8$, including the case of a two-vertex side. Thus its face boundaries are cycles. Euler's formula says that the sum of face lengths in excess of three is its planar deficit. There is at most one quadrilateral across both old pages and all other faces are triangles.

On one page, group outside vertices by the old face that contains them. Outside edges cannot connect interiors of different old faces. For a face containing $k>0$ outside vertices, let $q$ be the number of old boundary corners with an edge to them on that page. Its new edges number at most $3k+q-3$. For $q\ge3$, retain the occupied corners, join them cyclically by shortcuts along the old face boundary, and use the planar disk bound with exterior length $q$, subtracting the $q$ auxiliary boundary edges. For $q=2$ add the single boundary edge and apply the ordinary planar bound. For $q=1,0$ the ordinary bound (and direct checking of one- or two-vertex graphs) gives the same inequality. This argument does not assume the new graph or its part in one face is connected.

Choose the occupied face of maximum $q$ on each page. All other occupied faces contribute at most three edges per outside vertex: even if there is a quadrilateral, one with four active corners would have been chosen. Thus the total of new edges is at most $6|V(G)\setminus V(S)|+q_0+q_1-6$. The two chosen faces give the certificates above, with disjoint required edge sets because the old pages are edge-disjoint. Subtract from capacity to obtain the claimed bound. The same argument can be applied separately to each component outside $S$, using only that component's boundary, and the resulting costs add.

For instance a saturated core behind at most three boundary labels costs at least two units of overall deficit. Behind at most four labels it costs at least one: two edge-disjoint triangles cannot use only four vertices.

## A ruled-out exact-ten right-terminal quotient

Contracting the old right-hand piece's terminal pair after adding a virtual terminal edge to **both** planar pages preserves biplanarity. Contract the virtual edge on each page, discard loops, and keep just one copy of each repeated edge. A colouring of this simple quotient pulls back to a colouring with equal terminal colours. The exact 22-label quotient lead here extends the original 21-label / 98-edge piece by two labels and then identifies the terminals. It is **not** a biplanar witness.

In the labelled graph, 0 is universal. On the right, the cycle 11–12–13–14–15–11 is complete to the five-clique 16–20; this uses all eight colours distinct from 0's in any 9-colouring. Label 6 sees every right vertex except 16, so its colour must equal 16's. On the left, the cycle 1–2–3–4–5–1 is complete to the bank `{6,7,8,9,10,21}`. The bank has every edge except 6–7 and 6–21. Its five-clique forces 6 to take 7's or 21's colour. Both 7 and 21 are adjacent to 16, a contradiction. The archived proper 10-colouring gives the other direction.

The whole graph has 120 edges at order 22 (deficit zero). The induced core on `{0,6,11,…,20}` has 60 edges at order 12 (deficit zero) and boundary `{0,6,16}`, with no 6–16 edge. The bound gives a deficit of at least two, so this exact-ten graph is excluded for **every** page assignment.

## Replay

Run `python check.py` in this directory. It checks the labelled graph, its construction from the source old piece, the proper ten-colouring, the hypotheses of the direct non-nine argument, and the two-page deficit contradiction. The standalone `screen.cpp` searches every induced subset for raw density violations and applications of the boundary theorem with core deficit zero or one. Its input is whitespace-separated `n m` followed by the edge endpoints; it returns the induced vertex set as a bit mask, or `none`. A `none` result is not a biplanarity certificate.
