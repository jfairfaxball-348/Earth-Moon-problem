# Asymmetric anchored page contractions: all-order restrictions on original Gallai blocks

2 January 2027, 08:25 UK cycle. **Universal upper bound remains 12.** Direct arbitrary-order obligation: for ANY globally order-minimal edge-maximal biplanar non11 graph G and arbitrary high-induced H, exploit the simultaneous completed embeddings of original G to compress an original degree11 Gallai region without losing the actual exterior palette obstruction. The new necessary conditions concern EVERY original low-tight block and articulation, not fixed-size graph enumeration. No BK, no no-low-K8. This route is complementary to the previous minimum-palette/45-core arguments; it does not assume small H or small minimum colour class.

## 1. General asymmetric compression theorem in actual original geometry

Let R be any nonempty connected induced set of original degree11 vertices. By minimality G-R has proper 11-colourings, and for EVERY such colouring f its missing-colour lists on R are an uncolourable degree-list assignment: |L_f(v)|=d_R(v), with the exact Gallai block palette description (clique B has |B|-1 labels, nonclique odd cycle B has two; at a vertex the incident palettes are disjoint and their union its list). Singleton R has empty list. Use both original planar pages T_i; do not assume their vertex sets in R are connected.

Choose t with 1<=t<|R|. For EACH page i=1,2 independently choose nonempty, pairwise disjoint subsets C_{i,1},...,C_{i,t} of R, each inducing a connected subgraph in T_i. The two page partitions need NOT agree. Contract each C_{i,j} in its own page to a vertex z_{i,j}, delete all originally R vertices not used in those subsets, and simplify loops/parallel edges. Every exterior vertex and exterior edge is retained. Identify the NAMES of z_{1,j}, z_{2,j} as one virtual vertex z_j across the two pages. This identification is between different planar layers, not a forbidden identification of two vertices within the same planar layer. The union is biplanar on |G|-|R|+t<|G| vertices. Hence it has an actual 11-colouring.

Let K on {1,...,t} have each edge jk for which SOME page contains an original edge between C_{i,j} and C_{i,k}; that quotient edge is retained. Define anchors A_j=C_{1,j} intersect C_{2,j}. For each r in A_j, z_j has EVERY original exterior neighbour of r, because the edge survives the contraction in its own original page. Thus its colour is in L_f(r). The SAME actual exterior colouring f of G-R and virtual colouring g therefore satisfy
    **g is proper on K, and g(j) in intersection_{r in A_j} L_f(r)**.
For empty A_j there is no anchor restriction; no conclusion is asserted for such colours.

This is a universal necessary assertion for EVERY allowed family of sets, not a recolouring hypothesis: all colours occur in ONE actual colouring of ONE smaller biplanar graph. In particular one virtual vertex suffices to impose a common available label across its whole anchor intersection. The general form also preserves constraints between many virtual vertices simultaneously. This differs from matching/identifying exterior vertices or adding a star in the holes: the contracted regions may be DIFFERENT in the two pages and need not remain connected across both pages.

## 2. All odd-cycle blocks of original degree11 vertices are almost exactly alternating across the two pages

Take R to be the vertex set of ANY nonclique odd-cycle block of G[L], where L=original degree11. It is an induced chordless odd cycle of length n>=5 (block decomposition of G[L]); even if there are attached low blocks outside R, all vertices of R still have original degree11 and G-R colouring induces exactly the same TWO-label list P at each r.

Assign each cycle edge to EITHER page in which it is present, arbitrarily if shared. Delete its duplicate copy, if any, from the other page (only internal R edges are deleted; all original exterior edges retained). Obtain a cyclic binary word of edge page labels. Let s be the number of positions where the cyclically adjacent edge labels AGREE. Since n is odd and number of changes even, s is positive odd.

**Claim s=1 for EVERY assignment of the shared edges.** Suppose s>=3. If both labels occur, each monochromatic run of length l permits contraction of any prefix of at most l-1 of its edges. Choices leave at least the last edge of every run uncontracted. Total available contractions sum(l-1)=s>=3, so choose exactly two contractions distributed among the runs, taking prefixes. Each nontrivial contracted interval has its edges all in ONE page; its preceding boundary edge is in the other page and its following boundary edge is in the same page (because last edge of run kept). Intervals cannot overlap across runs because last edges are uncontracted. For each such interval create one virtual vertex: in its contraction page take the entire interval as C_{i,j}; in the other page take only its first vertex (the anchor adjacent to the preceding boundary edge). This retains BOTH boundary edges: the preceding one through the anchor in the other page, the following one through the contracted interval in its own page. For every vertex not in a nontrivial interval use a singleton in both pages. These sets are disjoint in each page; the virtual vertex for each interval has a nonempty anchor. If all edges have the same page label, contract any two consecutive edges in that one page, keep any one vertex of the interval as anchor in the other page; all cycle boundary edges in the contraction page survive.

In either case t=n-2<n, and the virtual graph contains a cycle of length n-2>=3 (three is a triangle), an ODD cycle, with every virtual vertex having a nonempty anchor in R. Section1 makes all its colours belong to the SAME two-label list P, impossible. This uses exact original minimality and list criticality, not assuming anything about exterior colouring, the cycle length or the high vertices.

Consequently:
* Each nonclique odd block, of any order, has edge-page word alternating except **one consecutive same-page pair**, for EVERY partition of shared block edges.
* **At most one edge of such a block is shared.** Fix any assigned word with s=1. If an edge is shared and its two cyclic neighbouring edge labels are both opposite its own, flipping only this edge creates two additional agreements, contradiction. Its neighbours cannot both equal its own (s would be>=2). Hence any shared edge must be one of the two edges participating in the unique agreement. If BOTH these edges were shared, flip both: the internal agreement persists and each external boundary, formerly a change, is now an agreement, giving s=3. Thus at most one, necessarily in the agreed pair.
* The number of edges of the two page labels must be (n+1)/2 and (n-1)/2; if a shared edge is reassigned the unique agreement relocates but one-agreement structure persists.

This is stronger than excluding large odd cycles of one page alone. It constrains an arbitrary block's ENTIRE page pattern, simultaneously for all assignments, and uses asymmetric contractions: in the edge-disjoint case no ordinary contraction of an R-edge in both layers is available, but the above reduction still applies. It does NOT exclude the strictly almost-alternating word; the elementary prefix contraction scheme has only one removable edge there, so cannot preserve an odd quotient by contracting two. Do not claim a universal proof or assume all low blocks are cycles.

## 3. Universal incidence restriction across ALL original tight Gallai blocks

For a block B of original L (bridge, clique or odd cycle) and r∈B, let U_i(B,r) be the component of T_i[B] containing r, computed in the ORIGINAL pages (including shared edges in both). Call r active in B if
    (U_1(B,r) intersect U_2(B,r)) - {r} is nonempty.
This is purely structural, depends on connectivity in each original page, not a root colouring or chosen exterior assignment.

**Every original degree11 vertex r is active in at most ONE of its incident Gallai blocks.** Suppose active in two distinct blocks B,D incident to r. Choose R=V(B) union V(D); induced G[R] has exactly these two blocks (all vertices original11, their only intersection is r and no cross edges by original Gallai tree). In each page take the connected set C_{i,1}=U_i(B,r) union U_i(D,r), joined at r. Each page set contains r, and by activity their common intersection contains a vertex b∈B-r and a vertex d∈D-r. Use one virtual vertex in Section1, with R as above. Its colour must be in BOTH L_f(b)=P_B and L_f(d)=P_D, disjoint because palettes incident at r are disjoint. Impossible. This holds for every articulation independently of low-component size, all page embeddings, and all high vertices.

Let a(B) count active vertices of a block B. Summing across all blocks of ANY collection of entire original L components gives the **single actual incidence capacity**
    sum_B a(B) <= |L in those components|.
In particular each shared original bridge in L has both endpoints active, so no vertex can have two different incident blocks containing shared edges touching it. More generally all consecutive shared-edge paths within an original L component stay within one block: at a transition between blocks their shared-edge common endpoint would be active in both. Within an odd block there is at most one shared edge by Section2.

## 4. Quantitative clique and cycle incidence capacities without any graph order assumption

For clique B of size k, at least one of T_1[B],T_2[B] is connected (if one has two or more components, every cross pair is an edge of the other, making the other connected). If both are connected, a(B)=k. Otherwise active vertices are precisely the nonisolated vertices of the disconnected page because the other is connected.

For k>=5 neither page can be edgeless on B (K5 nonplanar), so a(B)>=2. For k>=6, a(B)>=k-2: if disconnected-page isolated count is >=3 and nonisolated count >=3, the other page has K3,3 across them, impossible. If nonisolated count is 2 and isolated count k-2>=4, four of the isolates plus one nonisolated vertex form K5 in the other page, impossible. Count 1 is not possible and 0 already excluded. These are elementary planar restrictions and apply to the actual completed pages. Thus large clique blocks contribute almost their full orders to the one global activity budget, not independent hypothetical root configurations.

For a nonclique odd-cycle block, a(B)=0 when no edge shared and exactly2 when one shared. Indeed if distinct u,v connected through both induced pages, either their page paths use the same u-v cycle arc (then EVERY edge of that arc is shared), or they use complementary cycle arcs, one wholly in each page. In the latter case assign shared edges so those two arcs use just their designated labels, yielding at most two runs, and s>=n-2>=3, contradiction to Section2. In the former case at most one edge is shared, so u,v are exactly its endpoints. Each shared-edge endpoint pair plainly is active.

Combining gives explicit GLOBAL constraints on arbitrary original Gallai forests. For example
    sum_{B clique,k>=6}(k-2)
      + 2*#K5 blocks
      + 2*#odd blocks with a shared edge
      + 2*#shared bridges
      <= |L|
(with improvements to k for both-page-connected clique blocks, including small ones; count bridges separately, not as large clique terms). More locally, for a connected L component R with blocks B, let a(B) as above. Since sum_B(|B|-1)=|R|-1, the activity capacity can be rewritten exactly as
    #blocks with a(B)=|B| <= 1 + sum_{B:a(B)<=|B|-2} (|B|-1-a(B)).
Every block connected in both pages consumes one extra unit; blocks with many inactive vertices are the only source of units beyond the single component seed. Also the per-articulation constraint is stronger than this sum. A component made entirely of both-page-connected blocks must consist of just one block.

## 5. Limitation and next all-order obligation

The general asymmetric compression principle works at arbitrary graph size and includes arbitrary many simultaneously paired connected regions. The odd-block parity theorem and per-articulation activity bound are necessary in EVERY minimum counterexample, and exclude entire infinite families of page arrangements, even when no shared edge is present. They do NOT force the actual original low graph to violate these conditions: one-agreement odd blocks, page-private cliques, bridges, and isolated degree11 roots may still occur. Euler |L|=Q+24+2b alone does not force many both-page-active blocks. A direct next obligation is to exploit original page face geometry and actual criticality to turn inactive articulations/near-alternating runs into a *global* high-excess charge or a simultaneous compression involving neighbouring degree12 vertices. Alternatively use matched virtual regions on an actual critical residual rather than original L only, with a rigorous replacement for the degree-list palette argument. Do not count arbitrary contractions of shared-edge copies as allowed in both pages, do not merge arbitrary exterior anchors, and do not assume all Gallai components have nontrivial blocks. Universal bound remains12.
