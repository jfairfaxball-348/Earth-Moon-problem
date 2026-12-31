# Global fixed-high list-critical cores, owned boundary, and exact block-palette shift cost

31 Dec 2026 ~22:38 UK. **Upper bound remains 12.** Direct all-order attempt to remove the singleton/matching residual and distinguish different roots' actual obstructions using an ORIGINAL list-critical support, rather than arbitrary coefficient slices. Arbitrary globally minimum-order edge-maximal biplanar non-11-colourable G. No order or high-degree cutoff. Most statements unconditional; the paired K6/K7 statements invoke the repository's no-low-K8 theorem (label this dependency; no BK). Where a bare unrestricted colouring of the low graph is used it needs the owner's BK premise. No new finite graph enumeration.

## 1. Original core for EVERY deletion colouring

Write U=all original degree11/12 vertices, H=original degree>=13. Fix ANY degree11 root u and ANY proper G-u colouring f. Fix the colours of H and consider lists on U
    A_v = palette11 minus f(N(v) intersect H).
There is no A-colouring of U (otherwise extend to G), whereas U-u is A-colourable. Let C be ANY inclusion-minimal non-A-colourable induced subgraph of U. It contains u, is connected, and every proper induced subgraph of C is A-colourable. Put Z=U-C, k_v=|N(v) intersect H|, h_v=number distinct high-neighbor labels, r_v=k_v-h_v, z_v=|N(v) intersect Z|, delta_v=d_G(v)-11.

For v in C, by minimality d_C(v)>=|A_v|=11-h_v. In fact its exact internal slack is
    s_v=d_C(v)-|A_v|=delta_v-r_v-z_v in {0,1}.                (1)
Thus:
* each original degree11 vertex in C is tight, has no repeated high-neighbor labels and has ALL of its original low neighbors in C;
* every C-Z edge is owned by its endpoint v in C: v is original degree12, z_v=1, r_v=0, s_v=0, and has NO other neighbor in Z;
* original degree12 slack vertices have z_v=r_v=0 and all their original low neighbors inside C.

Let T={v in C:s_v=0}, S=C-T. Every component B of G[T] is a Gallai tree by degree-choosability: color C-B by minimality, obtaining lists of at least internal degree on B; if B is not Gallai the standard degree-list theorem extends. In fact for EVERY proper A-colouring of C-B the residual lists on B are exact internal degree and admit the usual uncolorable degree-list decomposition into disjoint block palettes at each vertex (clique block K_t palette t-1, odd cycle palette 2). Otherwise B extends. In particular all exterior neighbors in C-B of a vertex of B have distinct colors IN its A_v; all these colors and all its forbidden high colors are absent from its residual block palettes.

Consequently every list-critical support selected from a deletion state has a rigid one-sided star cut C-Z (C endpoints all distinct), and its entirety of original degree11 vertices and original low boundary vertices are tight Gallai vertices, irrespective of how many original high vertices exist. This is stronger than taking an arbitrary low region or a coefficient residual singleton. C can depend on f(H) and on u; we cannot count different C supports as disjoint.

## 2. Geometry of the actual core boundary

Complete each page to a spanning simple triangulation without changing union G, using edge maximality. Every facial triangle having an edge v-w with v in C, w in Z has third vertex in C or H: if third were a different Z vertex then v would have two Z neighbors, violating (1).

In a page link at w in Z, there is therefore no consecutive C,Z pair. If w has both C and Z neighbors in that page, it must have at least TWO distinct high neighbors on that page, to separate the runs in the cyclic link. In particular if w is high-free, then on any page on which it has a C neighbor, its entire page link lies in C (and all its neighbors on that link are T, uniquely owned by w as exterior neighbor).

A significant consequence for an original degree11 vertex w outside C with no original high neighbor and N_G(w) entirely in C: its whole neighborhood consists of tight original degree12 vertices. If G[N(w)] contains no K4, each of its two page-link cycles, lying in a Gallai block of T, must be odd (triangle allowed). If the links intersect, choose a shared spoke wv in a link of length >=5 (one such link is necessary since d(w)=11). Its two cyclic tips are nonadjacent in G: a chord in that odd Gallai block is impossible, since a clique would contain K4. Flipping the shared spoke in that page to the absent tip edge preserves the original spoke in the other page and adds an edge to the union, contrary to maximality. Thus the page links cannot intersect, but two disjoint odd link lengths sum to even, contradicting d(w)=11. Therefore
    any such entirely surrounded high-free excluded d11 root has a K4 rim clique (hence forms K5 with w).
This implication uses neither BK nor the no-low-K8 bound. Similarly a high-free outside root having a C neighbor on an even page with chordless link would be impossible: its entire page rim would lie in the tight Gallai forest. Thus inclusion of any even-rim vertex in C forces such a root itself into C. These are actual all-order core membership/propagation restrictions, not just conditional wheel repairs.

## 3. Paired-clique roots inside the core: global count via completed faces

Call u in C paired if it is original degree11, has no high neighbors, and all its neighbors are tight (none in S). Then both its page wheels lie in the same tight Gallai component B containing u. Each wheel is 2-connected with triangles, so is contained in a clique block. By the repo's no-low-K8 constraint such a block has size <=7. The two blocks must be distinct because otherwise some block contains all 12 vertices of N[u]. Distinct Gallai blocks intersect only in u, so both page links are disjoint. Their degrees sum to11 and each is <=6, hence they are precisely the link cliques of sizes5 and6. Thus u is the articulation between blocks K6 and K7, its only blocks in B, and ORIGINAL G[N(u)] is the disjoint union K5+K6 (no cross edges between arms, since all these vertices lie in T of the same induced B).

**A block can have at most ONE such paired center.** If two centers assigned that block to different pages their connecting spoke would be shared between pages, contradicting the disjoint links of each center. If the block is assigned to the same page by both centers, write s=6 or7 for its size. Each center has all s-1 other block vertices as exactly its neighbors on that page, so their actual incident faces are entirely in the block. The total distinct faces at the two centers is 2(s-1)-2=2s-4 (two faces at their mutual edge). These are already faces of the induced plane graph on the s block vertices. That graph has at most 2s-4 faces by Euler (simple connected; s>=3). Hence ALL its faces are the actual full-page faces around the two centers. There is no region left for any other vertex of the spanning triangulation, contradicting |G|>s. QED. This eliminates a potential multiple counting of large clique blocks; no assumption on the number of different roots or clique components.

Define g_T as the Gallai deficit
    g_T=7(|T|-c_T)-2e(G[T]),    c_T=#components.
Then g_T>=0: every clique block order <=7 contributes (7-s)(s-1), bridges K2 included; an odd cycle block length r>=5 contributes 7(r-1)-2r>=0. In particular each K6 block contributes5. If R is the set of paired roots, their K6 blocks are all distinct by the unique-center theorem, so g_T>=5|R|.

Sum exact degrees of T in C (all tight):
    sum_{v in T} (11-h_v)=2e(T)+e(T,S).
Rearrange exactly
    sum_{v in T} h_v+e(T,S)=4|T|+7c_T+g_T.
As sum h_v<=e(T,H), bipartite biplanar bound on cross edges T versus H union S gives
    7c_T+g_T <= 4(|H|+|S|)-8,
    5|R|+7c_T <=4(|H|+|S|)-8.                         (2)
Here T nonempty (u). Both sides of the bipartition have enough total vertices in a nontrivial critical situation; if H union S empty the equality already contradicts positive RHS 4|T|+7c_T; if total vertices <3 use trivial small count.

This is a GLOBAL capacity for paired roots in ONE actual list-critical support; not a sum over different deletion colourings. Every high-free original degree11 in C either is paired or has a slack neighbor in C (all its low neighbors must be present by (1)). If S is empty, (2) gives |R|<=(4|H|-15)/5, strictly below Q=sum_H(d-12) whenever there is any H. In general S can be arbitrarily large; L-Q>=24 does not prove |R|>this bound. Also C need not contain all original L. These are real gaps, not a completed reducibility theorem.

## 4. Exact all-order block-palette shift cost, and implication for slack contacts at paired arms

This uses the same actual tight component B of a list-critical C, not an arbitrary simulated list assignment. Take slack vertex w in C-B with t=|N_C(w) intersect B|>=3. Fix an actual proper A-colouring of C-B. Vertex w has at least t-1 available colors, since |A_w|=d_C(w)-1 and at most d_C(w)-t neighbors are currently colored. Thus it has at least two choices, and any change preserves proper A-colouring of C-B. Let its old and alternative colors be a,b. At every T-w contact inside B, residual lists are exact before and after (else B extends), so the only change is replace b by a. In particular old a was absent from that residual list and b was present. Untouched lists remain identical.

For label a compare its block-palette membership before and after. Each block has a change indicator +1 (a entered), -1 (a left), or0. Every vertex touched by w belongs to exactly one + changed block and no - block; at an untouched vertex either no changed block or exactly one + and one - meet (block palettes disjoint at each vertex). Thus build a forest F of changed blocks, with an edge joining + and - for each unchanged vertex at which those two meet; acyclicity follows from the original block-cut tree, and two blocks share at most one vertex. Every negative block of order s has degree EXACTLY s in F (every vertex must have its lost a replaced by a positive block); a positive block's order minus its F-degree is exactly its number of contacts with w. All t contacts covered once.

Writing c_F=#components, sum of degrees of negative blocks is |E(F)|=n_++n_--c_F. Therefore
    t=sum_+ |D| - sum_- |D|
     = 2 c_F + sum_{ALL changed blocks D} (|D|-2).       (3)
This identity is exact for arbitrarily long block trees, with bridges contributing zero, and needs no independent coloring choices among blocks. It gives a precise cost to changing palettes across articulations.

Suppose B has a paired original root u as in Section3. In ANY proper A-colouring of C-B, the K6/K7 block palettes partition all 11 colors at u, because u has no H neighbors and all its neighbors in B. No exterior slack vertex w or fixed high vertex h can touch vertices of BOTH arms: its one actual color must be absent from both residual block palettes, impossible. (This assertion does not include Z outside C, whose colors were not fixed for the A-list problem.)

If slack w has t>=3 contacts to B, it cannot touch a NONCUT vertex v of either paired arm block D. Indeed v has residual list exactly P_D, |P_D|=s-1 with s=6 or7. Other than w's old a, every available w color must lie in P_D, because otherwise switching w would leave an extra list color at v and color B. Thus number of available w colors <=s and t-1<=s, or t<=s+1<=8. For any alternative b, entering color a must change its membership in D at the noncut contact v. Paired u is untouched by w (all neighbors of u in B), so its other block must lose a to compensate. Both paired blocks therefore changed. Identity (3) forces t>=2+(6-2)+(7-2)=11, contradiction. More generally for ANY large block D with noncut contact and t>=3, t<=|D|+1, while a shift involving another changed block of order >=4 would by (3) require t>=|D|+2. Thus the local available-color bound prevents propagation of a single slack shift through two large blocks when the shift is anchored at a noncut vertex.

This is a restriction on every actual slack contact in every such original core. It is NOT a proof that every root is in such a component or that all arm vertices are noncuts. Articulation contacts can route the palette elsewhere; slack-only cores and isolated roots still need the universal bridge.

## 5. Robust unique-list obstruction from the actual core (not a generic uniqueness theorem)

One can apply the previous list-moment argument directly to the list-critical C, avoiding unused Z material entirely. Form the ordinary grid polynomial
    P_C^A=P_C * product_{v in C} product_{c NOT IN A_v}(x_v-c).
It is zero on the entire 11-color grid, by its unary forbidden-label factors and C not A-colourable. The degree in own variable v is exactly d_C(v)+11-|A_v|=11+s_v (0/1 slack). On the actual allowed list grid, unary derivative terms vanish since P_C=0 there; cancellation of internal edge derivatives gives sum of vertex derivatives D_v^A=0 (D_v^A=(1/11)R(x_v partial_v P_C^A)). At a target tight vertex v, D_v^A is independent of v, and nonzero on any proper A-colouring of C-v: omitted star including unary factors has exactly the full palette once, so derivative grid factor 11 supplies the nonzero exterior polynomial. For any vertex w, self-variable degree of D_w^A<=s_w: on a proper list deletion assignment the star with unary factors has the full palette plus s_w extra occurrences. On an improper deletion assignment it is zero.

Consequently if v tight and A_v is nonempty, choose arbitrary sublists B_w subset A_w of size s_w+2=2 for tight vertices,3 for slack vertices (w != v), and assume every such chosen sublist exists. Then C-v CANNOT have exactly one proper coloring from these sublists. Proof: use the tensor divided-difference functional on each B_w,
    ell_w(p)=sum_{a in B_w} p(a)/product_{b in B_w, b!=a}(a-b),
where the product is over b in B_w distinct from a. It annihilates polynomials of degree <=s_w and every evaluation weight is nonzero. Evaluate x_v at any allowed color. Sum D=0, every other term killed by its own functional, so product ell_w applied to D_v^A=0. If just one proper B-colouring of C-v, only its D_v^A value is nonzero and all product weights nonzero, contradiction. In fact the signed weighted sum of every proper colouring is exactly zero. This is a genuine robust non-uniqueness necessity for EVERY list box in the actual list-critical support, including degree12 boundary vertices now tight (only two colors required). It does not follow just from the earlier unprojected full-low lists.

Known unique-2-list-colorability characterization (Mahdian & Mahmoodian, Ars Combinatoria 51, 1999, [primary paper](https://combinatorialpress.com/article/ars/Volume%2051/volume-51-paper-28.pdf)) involves unrestricted lists and block types; cannot simply apply it to the mixed two/three sublists within the actual allowed palettes, and U3LC is much harder. No claim of density forcing uniqueness. The direct remaining target would be to prove such a uniquely sublist-colourable deletion unavoidably occurs in one actual core, or eliminate the tight/slack/interface structure of (1)–(3) by the original degree budget.

## 6. Status

Actual all-order deductions in this wake: for every root and every high coloring induced by its deletion there is a connected original list-critical core containing that root, with uniquely owned tight boundary and exact low-degree slack. Page topology constrains all its omitted high-free neighbors; an entirely surrounded high-free outside d11 root requires K4 rim. Inside a core, high-free roots with all tight neighbors are forced paired K6/K7 (using repo no-low-K8), each has a globally unique block center within the tight forest, with simultaneous count (2) and exact all-order palette-shift support cost (3) restricting exterior slack contacts. The robust non-unique mixed sublist condition on every tight-root deletion is an additional actual global obligation.

No argument yet forces one core to contain all the required original roots with sufficiently few slack vertices; different high states can yield different supports, and an all-size high-excess bound on their simultaneous obstruction is missing. Do not sum incompatible cores. In particular (2) has |S| not just Q, and isolated roots with slack neighbors are not excluded. These deductions do not yield a universal 11-coloring. Continue only on this all-order bridge or pivot, no graph-order enumeration or more independent local repair catalogues.
