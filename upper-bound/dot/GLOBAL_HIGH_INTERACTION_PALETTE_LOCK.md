# Global actual high-interaction reduction to an exterior palette lock

31 Dec 2026, ~07:11 UK. Follow-up to GLOBAL_COMPATIBLE_BRANCH_AVOIDANCE and GLOBAL_LOW_VACANCY_HIGH_REACHABILITY. **Unavoidable actual same-state structure, including an existing degree-list repair applied on arbitrary-size boundary components. No universal 11-colouring proof.**

## 1. Quantified objective and full low orbit

Let G be arbitrary minimum-order edge-maximal biplanar non-11-colourable with arbitrary high-induced H (degree>=13). Fix ANY proper 11-colouring of G-x for low x. Consider the FULL finite family of states reachable by singleton vacancy moves with only low vacancy vertices (do not cross a high). Let S be its original low support; let B be the collection of high endpoints reached by a single last move from any state in that family, and T=V(G)-(S union B). Do not restrict to one recorded state per vertex in this argument. All colours outside S remain fixed in every such low state, including the original colours on B and T. For EVERY state at any v in S, EACH T-neighbor is nonsingleton, otherwise that neighbor would be in S or B. Such v has degree12 if it has a T-neighbor at all; exactly one duplicated label occurs on two nonadjacent neighbors. This assertion holds throughout the full orbit, not only at a selected state.

As before, no page facial triangle S,T,T exists; conditional BK gives at least two distinct highs in B and either an edge within B or a common T-neighbor of two B vertices with S and T neighbors in the same page.

The direct target here is to turn the latter unavoidable geometric interaction into a genuine degree-list repair, not to invent another local test.

## 2. Entire low common-neighbor regions have the established Gallai layout

For every u in T, put R_all=N_G(u) intersect S. Then **each connected component R of G[R_all] must be a Gallai tree**. This is unconditional from actual criticality and valid movements, at arbitrary size and arbitrary H.

Proof: fix one reachable state with vacancy at any vertex r of R (r in S). Let a be the fixed exterior colour of u. As u is a T-neighbor of r, r has original degree12 and the unique repeated label at the vacancy is a. ALL vertices of R are adjacent to u; in any proper state with a vacancy in R, every colored vertex of R consequently has a label different from a.

From any reached vacancy v in R, every neighbor in R has a non-a label, hence is singleton at v. So one can move the vacancy along ANY graph path in R from this state; u remains in T, blocked in every new state. In this restricted search all vertices outside R have FIXED colours. Every v in R can be vacant while keeping that same exterior coloring. At v the two a-colored neighbors consist of u and some other w, both OUTSIDE R (because all R vertices adjacent to u cannot have color a). Therefore in the fixed exterior coloring for R, EVERY vertex v of R has two distinct exterior neighbors of the same color. Its available list has size at least

    11 - (d_G(v)-d_R(v)-1) = d_R(v),

since d_G(v)=12. The full list-colouring of R cannot exist, or G colors. Apply the established degree-choosability theorem (Erdos–Rubin–Taylor/Borodin; already used in GALLAI_BOOTSTRAP_CLOSURE): a connected graph with lists at least degree is colourable unless every block is a clique or odd cycle. Thus R must be Gallai. In fact all these lists are exact degree lists and have the standard disjoint block palettes characterization, since any strict surplus also gives a coloring. QED.

This invokes an EXISTING repair theorem on a globally defined actual neighborhood, excluding every non-Gallai component of every T-neighbor set. It is not a new sufficient configuration. If an exterior vertex has a whole page wheel link contained in S, its link cycle is in one block of R, hence must be a clique or the entire block an odd cycle. In particular an even nonclique link is impossible. What remains to be shown is that the high-endpoint/two-page constraints force such a non-Gallai region (or another existing repair); this cycle did not prove that. 

## 3. Independent high endpoints force an actual induced high-to-high wire with exact degree-list lock

Suppose B is independent. By the earlier topological proof, there is a page, a vertex u in T, and a nonempty consecutive run of S-vertices in the cyclic link of u whose predecessor and successor are two DISTINCT high vertices p,q in B. In detail, page-B is connected (B independent), T has an internal edge (H not 3-colourable), so choose u in a nontrivial T-component meeting S. The link of u contains both S and T positions, and no consecutive S,T. Any maximal S-run must have B at both ends; they cannot coincide since T also appears in the cycle. Consequently p,q are nonadjacent in G, both touch the same connected R of G[N(u) intersect S], and each has color different from the fixed exterior color a of u.

Choose a shortest p-to-q path P with all interior vertices in R. It is an INDUCED path in G, has at least one interior vertex, all interiors originally degree12, and EVERY vertex of P adjacent to common u. Degree12 of interiors follows from Section1, not a new assumption.

There are genuine deletion states joining p to q along this very path, with all vertices outside P retaining a common fixed colouring. To see this, pick any reachable state at the first interior vertex. Backward move to p is legal: p adjacent to u so its color is not a, hence singleton. Forward through any interior vertex to the next is legal for the same reason; u remains blocked in EVERY reachable low state. Last move to q is also legal. Reversing the first move from its resulting p vacancy gives the full p-to-q sequence. Every internal vacancy on this path has its two path-neighbor labels singleton and distinct (all non-a). Each endpoint vacancy has its sole path-neighbor singleton by reversibility. The exterior coloring is the restriction of the chosen reachable state and remains fixed along the sequence.

More strongly, in THAT actual exterior assignment the available lists on G[P] are EXACTLY degree-size:
- at an interior vacancy both path neighbors give two distinct singleton labels, so its exterior neighbors use all other nine labels and neither of those two. Thus |L(v)|=2;
- at either endpoint, the sole path neighbor gives a singleton label, so exterior neighbors use precisely the ten others. Thus |L(p)|=|L(q)|=1, irrespective of how high their original degrees are.

All these assertions use the SAME exterior coloring, since the path sequence changes no vertex outside P. The path is list-uncolorable, else G colors. Therefore the standard Gallai list characterization (or elementary leaf peeling of a path) implies that each path edge has a singleton palette gamma_e, adjacent edge palettes are distinct, and each vertex's available list is exactly the palette(s) of its incident edge(s). The common exterior color a of u is in NONE of these edge palettes. Every interior vertex has one other exterior neighbor of color a besides u (its original d12 gives ten exterior neighbors using exactly nine distinct labels), and that other neighbor is not adjacent to u.

Thus the globally unavoidable high interaction has the following all-order form:
- either two genuinely reachable high endpoints are adjacent,
- or there is a genuine induced p-to-q vacancy path through original degree12 vertices, all adjacent to a common fixed-colored exterior u. The path is an exact Gallai list wire relative to one actual exterior coloring, not two independent hypothetical states. The whole low common-neighbor component R that contains it is Gallai by the existing repair in Section2.

The case B has an edge trivially also has an actual walk of vacancy states between adjacent high endpoints with low interior: reverse a path in the low orbit back toward a common initial state and take a second path. This does NOT guarantee an induced path in that case; do not conflate it with the independent-B wire argument.

## 4. Direct repair attempts and remaining obstruction

For the guaranteed independent-B induced wire, adding common u to the removed patch does not automatically pay the low interiors: each still loses a from its OTHER fixed same-a exterior neighbor, so removing u need not enlarge those lists. At a high endpoint the label a may or may not have been singleton in its vacancy state. In particular assigning u another label might shrink some internal degree-lists rather than supply a bonus. This is the exact obstruction to applying the existing even-cycle/degree-list or signed-transfer repair directly to the guaranteed wire.

A cyclic link consisting wholly of S and not clique/odd would give an immediate existing degree-list repair by Section2. The forced independent-B run is typically a path, and the proof just shows its genuine lock. Need now show a second actual interaction (another T-neighbor with same/different duplicated color, a second run through the high pair, or actual color variation) forces one of the known non-Gallai/paid-region repairs. Arbitrary high degrees permit both endpoints to have many exterior neighbors, so no automatic payment. Merely finding more such paths or analyzing their isolated list realizations is NOT the target.

No new graph-order search or positive control calibration. Universal upper bound remains12. Only the existence of high interaction (and consequently its dichotomy) uses the owner's conditional BK premise; the boundary Gallai lemma and exact actual-wire deduction when such run exists are elementary except standard established degree-list characterization.

## 5. Actual endpoint run cannot use shared separator spokes

For the independent-B interaction in Section3, choose an S-run in the cyclic link of u whose preceding and following B positions separate it from T-positions on the other side, if such positions are adjacent to T. More generally for ANY boundary B-neighbor p of u with a low S-neighbor v immediately on one side and a T-neighbor w immediately on the other side in u's link, the spoke up is EXCLUSIVE to that page. Indeed v has both u and w as T-neighbors and u-w is an edge in the page; this would violate the no S,T,T facial condition if v-w were present in G. Thus the opposite diagonal vw of the two triangles at up is absent in G. If up were shared, we could flip it to vw in this page while retaining up in the other page, increasing the number of distinct edges in G, contradiction to edge-maximality. This applies to the extremal interface transitions without any degree bound on p or u. In particular when the common u has exactly two B-neighbors in its page and both S and T runs, their separating spokes are page-exclusive.

Also, if a T vertex u has its entire link in S in BOTH pages, those two link vertex sets can intersect in at most ONE vertex. Otherwise their cycles lie inside a single biconnected block of G[N(u) intersect S], which is Gallai by Section2. If the block is clique, all d_G(u)>=11 neighbors (union of both links) lie in a clique, impossible by biplanar Euler (K11 already impossible). If it is odd cycle, the two cycles must coincide with that odd-cycle block, length d_G(u)>=11. All u spokes are then shared, and either page can flip one shared spoke to the diagonal between its two consecutive rim neighbors: those rim vertices are nonadjacent in G because their induced R-block is an odd cycle (and nonconsecutive). Flipping keeps the spoke in the other page and adds a new edge, contradiction. Hence no such overlapping full links. This removes an actual topology case for the otherwise-allowed Gallai locks. It does not eliminate disjoint full links or those intersecting once, nor force a successful repair.
