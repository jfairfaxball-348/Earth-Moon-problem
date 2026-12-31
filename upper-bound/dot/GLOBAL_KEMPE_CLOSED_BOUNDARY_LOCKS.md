# Global Kempe-closed boundary locks and same-state relay charge

31 Dec 2026, 08:15 UK. Direct attempt to overcome the compatibility gap of GLOBAL_HIGH_INTERACTION_PALETTE_LOCK and GLOBAL_ESSENTIAL_VACANCY_GRAPH. We enlarge to ACTUAL Kempe moves at a low vacancy, and derive an unavoidable compatible colour connection to every singleton anchor at any still-blocked T boundary. No successful 11-colouring yet.

## Quantified obligation

Let G be arbitrary vertex-minimal edge-maximal biplanar non-11-colourable, arbitrary high H. Starting at an arbitrary proper deletion colouring with low vacancy x, allow all singleton moves between low vertices AND arbitrary ordinary Kempe swaps of the 11-colouring while the low vacancy stays omitted. Let S be all original low vacancy sites reached; B the high sites reached by one last singleton move in any of these states (not processed); T=V−(S union B).

The enlargement is intended to remove potential artificial singleton-only traps. In contrast to the earlier low-only orbit, colours of T/B need NOT be constant throughout this enlarged orbit. However for EVERY reachable state at low v in S, each T-neighbor is nonsingleton (else reaches T), so if it has any T-neighbor then v is degree12, all T-neighbors share its unique duplicated label and are nonadjacent. All earlier **two-page no S,T,T arguments** still apply to this full Kempe-closed S/B/T. In particular conditional BK forces geometric interaction of B and exclusive separator spokes; no assumption about fixed colours across the whole enlarged orbit is necessary for those topological arguments.

## 1. Existing degree-list repair applies even to unions of many same-colour exterior neighborhoods

Fix ONE state in this enlarged orbit, with colouring on G−x' (x' low). For a label a, put T_a={u in T of colour a in THAT state} and R_a = S intersect N(T_a), the union of their low neighbor sets. Then every connected component of G[R_a] which contains x' is a Gallai tree. More generally the same assertion applies to a component if a vacancy is known reachable in it while preserving that coloring on T_a. If such a reached state is the chosen starting state, the following proof gives the precise hypothesis; do not assume all components can be reached with T_a colors frozen.

Let R be the connected component of R_a containing x'. Keep all exterior colors fixed and use only singleton moves in R. Every R vertex is adjacent to at least one T_a vertex and therefore has degree12 at its vacancy, with a as the repeated label. Every colored R vertex avoids a. Thus from any vacancy in R every internal neighbor is singleton, and we can visit ALL vertices of R while keeping the same exterior coloring. At every such vertex the two repeated a neighbors are BOTH exterior to R (every R vertex adjacent to T_a), so its actual available list for G[R] has size at least d_R. Standard degree-list repair rules out any non-Gallai R, or any strict list surplus. Hence exact Gallai block palettes.

This applies the existing repair globally to the union of potentially arbitrarily many exterior same-color neighborhoods, and works also after arbitrary Kempe switches by restarting the argument in the new reached state. It does NOT assert that arbitrary unions of different-color neighborhoods have the degree surplus.

For a SINGLE T vertex u, the earlier per-neighborhood Gallai proof also works after enlarging the orbit: choose the reached state at any vertex of the desired component, freeze exterior and walk within N(u) intersect S. Thus the entire independent-B high-wire proof survives the enlargement, although one must choose the fixed exterior colouring separately for that path.

## 2. Unavoidable Kempe connection at every still-blocked T contact

In ANY reached state at low vacancy v with a T-neighbor u, write a for the color of u and w for the unique other neighbor of v with color a. The other ten labels b != a occur on unique neighbours r_b. In the graph G-v:

**For every b != a, w and r_b lie in one a-b Kempe component. Furthermore if w also belongs to T, that component contains all THREE u,w,r_b.**

Proof. If u,w lie in the same a-b component but r_b does not, swap the component containing r_b. Label b disappears entirely from N(v), giving a proper 11-colouring, impossible.

If u,w lie in separate a-b components and r_b is not in w's component, swap w's component. Then u is the unique neighbor with label a (w changes, r_b does not). Moving the vacancy to u (or stopping there if high) would make u reached, contrary to u in T. Therefore if u,w separate, r_b is in w's component. If w in T too, a swap of u's component would instead make w singleton, also impossible. Thus in this case the separate-components alternative cannot occur. QED.

In particular w is frozen against any single-vertex recolouring in G-v: an available alternate colour would let us change w alone, making u singleton (and that recolouring is a legal singleton Kempe swap). If w is also T, both u and w are frozen.

This is an actual all-eleven-label lock on the *unavoidable common exterior interaction*: in an independent-B page transition with S vertex v, B high p and T vertex u all on a face, the label b of p is unique at v (p adjacent u), so the duplicate partner w is connected to that genuinely reached high p in the a-b Kempe graph in the SAME state. If both duplicate neighbors lie in T, the connection includes u as well. It uses far more than the mere existence of a high-to-high graph path.

## 3. Same-state capacity for relays of a triple lock

Assume we have a reached state at v with two T-neighbors u,w. Since the enlarged orbit cannot reach either, every Kempe coloring with vacancy v has the pair equal. Fix the labels of the eleven neighborhood colors in this state (a at u,w, fixed distinct b at r_b); consider only Kempe swaps preserving those anchor labels at their endpoints. Among reachable such states, choose one minimizing the sum over b != a of the number of vertices in the anchored a-b component C_b containing u,w,r_b. These components exist by Section2 in every such state.

At this minimum, EVERY vertex z colored a belonging to at least one C_b is frozen in G-v. For the anchors u,w this follows directly from Section2. For any other such z, z is not a neighbor of v (only u,w at v have label a). If z can change to some c!=a, no neighbor of z has label c; z also has no neighbor of color a because the colouring is proper. Changing z alone is a valid Kempe singleton switch and does not change any anchor labels. In a-b for b!=c, it simply deletes z from the induced two-color graph, so anchored components cannot increase. In a-c it changes an isolated vertex to another isolated vertex, so the anchored component is unaffected. Since z belonged to at least one anchored component, and cannot belong to a nontrivial anchored a-c component if it has no c-neighbor, some C_b strictly shrinks. The three anchors still belong to one component by Section2, so this contradicts minimum. Thus frozen. QED.

Now choose, in that one SAME colouring, a simple u-to-w path for each of the ten b labels inside C_b. Let k(z) count the selected paths that use an internal a-coloured vertex z. Every such path requires two distinct neighbors of its own b label at z. Frozen z sees every one of the ten non-a labels, and it is not in N(v) or equal to v, so degree in G-v equals original degree. Hence the exact same-state original-vertex bound

    k(z) <= d_G(z)-10.

In particular an internal original degree11 vertex can relay at most ONE of the ten differently colored paths, a degree12 at most TWO; a high vertex pays original high excess plus two. The bound permits arbitrary length and repeated use of a relay in different paths; it is not obtained by summing capacities over unrelated deletion colourings.

There is also a sharper terminal obstruction: if u,w are original degree11 and share a low11 neighbor z other than v, this cannot occur. Both have exactly ten differently colored neighbors outside v (frozen), so z is their only neighbor of its own color b. If z adjacent to v, b is singleton at v, so z must be frozen (otherwise recolor it and extend at v); two neighbors u,w of color a among its ten neighbors outside v contradict that. If z not adjacent to v and has exactly two a neighbors, the component of u,w on a,b is exactly u-z-w and cannot contain r_b. If it has >=3 a neighbors, its degree11 leaves at most nine distinct other colors, so it can be recolored to some absent c!=a,b; u,w become separate in a-b without changing the anchor labels, again contradicting Section2. This deduction is from the actual same-class triple lock, not mere pair geometry.

## 4. Status

The genuinely global closure has now been strengthened to include arbitrary Kempe changes, and actual common exterior interactions force specific anchored colour connections. Arbitrarily many same-colour T neighborhoods with a common reached component are degree-list Gallai by the EXISTING repair theorem. A triple-lock state has the original-vertex relay charge above in ONE simultaneous colouring, avoiding the old multiplicity-of-colourings defect.

These do NOT yet settle the universally required repair: we have not forced a non-Gallai union or a two-T-contact triple lock to demand more relay capacity than available. The endpoint partner w may lie in S or B; even if both duplicate vertices lie in T, relay capacity d-10 includes degree11/12 baselines, not only high excess d-12. We cannot sum relay charges from independent initial colourings and call them an original-vertex charge. The next direct target must link THESE actual boundary interactions to a previous repair, or pivot to a different universal contradiction if the relay route stalls. No graph-order enumeration, lower-bound search, or positive-control work. Upper bound remains12.
