# Common-state Gallai block coverage and aggregate exterior contact deficit

1 January 2027, 08:36 UK. **Universal upper bound remains 12.** Direct arbitrary-size attempt to overcome the earlier inability to sum separately chosen low-region charges around a common high vertex. The block-contact theorem is unconditional, applies to one common deletion colouring at each outside vertex, and charges a genuinely structural parameter of ALL its original degree11 components. No BK or finite-order work. Last section extends actual residual-palette forcing to high vacancies.

## 1. Missing exterior labels must be guaranteed by blocks, in every rooted orientation

Let G be arbitrary vertex-critical 12-chromatic (in application arbitrary minimum biplanar), R a connected set of original degree11 vertices, w outside R with Y=N(w) intersect R nonempty, t=|Y|. Fix the exterior colouring from ANY proper G-x colouring with x in R. It induces exact degree_R lists on R: any surplus would extend connected R greedily. R has its unique degree-list obstruction block palettes P_B (size b-1 for clique K_b; size 2 for odd cycle). They are pairwise disjoint at each shared cutvertex.

Let M_w be the labels absent from the fixed exterior neighbours of w outside R, excluding w's own fixed label. For EVERY possible vacancy y in Y, generate proper R-y colourings using the rooted block-cut tree. In each block B let p_B(y) be its entrance vertex towards y (y itself if in B). In a clique block assign its palette bijectively in arbitrary order to B-{p_B}; for an odd cycle use either alternating assignment of its palette on the even-vertex path B-{p_B}. The entrance is omitted at root or coloured from a different incident block palette, so these choices are proper and independently variable across all blocks. Every v receives a colour from its own list. This constructs actual full G-y colourings with the SAME exterior.

Because y original degree11, the colour of w in G-y is singleton among N(y), so we can transfer w's colour to y, leaving vacancy w. If w missed ANY label other than its own among the already coloured neighbours in G-y, the transferred state still misses that other label and G would colour. Therefore ALL labels in M_w must occur on Y-{y} in EVERY independently chosen rooted block colouring.

For a rooted block put t_B(y)=|Y intersect (B-{p_B(y)})|, and define a structural guaranteed-colour count g_B(y):
- clique: g_B=t_B if t_B=|B|-1 (every outward vertex touched), otherwise g_B=0;
- odd cycle: g_B=2 if Y meets both parity classes of its outward even path, otherwise g_B=0.
The guaranteed-label set P_B^{guar} is P_B if g_B>0, empty otherwise. This exactly describes guaranteed occurrence of any one label in this block's independent local choices. Consequently for EACH y in Y,
    M_w subset union_B P_B^{guar}(y).
If some missing label were outside that union, choose the independent block assignments avoiding that label at every touched vertex, violating the actual vacancy transfer.

The outward block vertex sets partition R-{y}, so sum_B t_B=t-1. In fact the exact nonnegative slack decomposition is
    (t-1)-|M_w|
      = sum_B(t_B-g_B)
        + [sum_B g_B-|union_B P_B^{guar}|]
        + |(union_B P_B^{guar})-M_w|.
In particular define the purely structural quantity (independent of exterior colouring)
    eta(R,Y)= max_{y in Y} sum_B (t_B(y)-g_B(y)).
Then eta(R,Y) <= t-1-|M_w| <= d_G(w)-11, since at most d_G(w)-t different other colours are on its exterior neighbours. Singleton R or t=1 has eta=0 as usual. This is an all-order bound on partial clique contacts, odd-cycle parity failures, and redundant contacts in its rooted blocks. It has explicit additional losses for duplicated guaranteed palettes or colours already present outside.

For a clique block B partially touched in r=|Y∩B| vertices (1<=r<|B|), root in one of these contacts gives t_B=r-1 and g_B=0. Hence eta>=r-1. More globally clique blocks with 1<=r<=|B|-2 contribute at least r-1 in EVERY root orientation, so their sum also <=eta. Example low12 exterior w may touch a clique block of order>=4 in at most2 vertices unless it touches the ENTIRE block (and no-low-K8 may further restrict full contacts to a 7-clique). This is a consequence of the all-root guarantee, not an independent local repair added to the catalogue.

## 2. One common actual outside deletion state supports the aggregate bound

The key issue: summing the previous bound separately over original L components would multiply the degree allowance. Instead take ANY original outside vertex w, degree d>=12, and ONE actual proper colouring f of G-w. Every 11 labels occurs on N(w); write m_c for these multiplicities, ∑(m_c-1)=d-11. Let R_j range over ALL connected components of original L touched by w, Y_j=N(w)∩R_j, t_j=|Y_j|. The R_j are fixed, disjoint, not selectable with root or palette.

Call j active if some vertex y in Y_j has singleton label on N(w) in f. For each active j choose ANY such y, transfer its colour to w, obtaining a proper G-y colouring. Now fix the exterior of R_j from that state and apply Section1 for EVERY possible root y' in Y_j. In this exterior the only missing labels of w other than its newly assigned own label are precisely those labels whose ENTIRE original neighbourhood colour class on N(w) in f lay in Y_j, except the moved singleton. Let c_j count original f labels wholly represented in Y_j (no occurrences outside Y_j). Then |M_w|=c_j-1 exactly, and
    eta(R_j,Y_j) <= t_j-c_j                         (active j).
No need for those different vacancy states to agree on a colouring of w: the size of their missing set is determined by the SAME f of G-w. Every change of vacancy within R_j is covered by the fixed-exterior construction.

For inactive j (no singleton label on Y_j) simply eta<=t_j-1<=t_j. Charge t_j for such j. Each singleton label on N(w) contributes ZERO to the total of all these charges (if in R_j, j is active and its singleton is subtracted in c_j). For a repeated label of multiplicity m>=2, every occurrence in L is counted at most once, with possibly one subtraction if wholly within an active R_j. Therefore this label contributes at most m<=2(m-1). Summing with the actual single f yields the structural all-order theorem:

    **sum_{R component of original L} eta(R,N(w)∩R)
         <= 2(d_G(w)-11).**                              (A)
(empty contacts omitted).

This removes the independent-root/independent-core multiplication of this block-contact resource, for arbitrary number of components touching the SAME original exterior vertex. A sharper exact allowance for every particular f is
    sum_active (t_j-c_j) + sum_inactive(t_j-1).
No aggregation over different outside vertices is required to justify (A), since eta is structural and (A) holds for each w. Consequently for original highs h, aggregate bound over H <=2Q+2|H|<=4Q. This is a genuine unweighted high-excess capacity for this contact-spread parameter. Low12 vertices can contribute up to 2 each, so Euler L-Q>=24 does not yet force contradiction.

### Exact low12 extreme

For d(w)=12 there is exactly one duplicated label pair in ANY G-w colouring. For each j, eta<=1: active j has t_j-c_j<=1 (only one repeat excess; if the pair split, at most one occurrence lies in a given j), and inactive j has t_j<=2 so eta<=1. If sum eta=2, there must be exactly two different FIXED original L components having eta=1 each, and in EVERY actual G-w colouring the duplicate pair has one occurrence in each of these two components (otherwise at most one active charge plus possible inactive contribution of <=1 for within-component pair, and all singleton-only components have charge0). Each of these components has at least2 w contacts (otherwise eta=0) and hence an actual singleton neighbour in it. This yields an unavoidable colour lock between two fixed distinct original L components, not merely that some duplicate somewhere pays. If sum eta>2, contradiction already.

This still does not charge isolated L roots or components touched only once by an outside vertex, where eta=0. A counterexample with many geometrically distant low roots can evade this particular parameter; must combine with a nonseparator/isolated-root mechanism to resolve the user's universal goal.

## 3. Extension of all-palette force to arbitrary original vacancy, including high w

Fix ANY proper G-w colouring f for ANY original vertex w, not necessarily degree11. Let D_w be the set of duplicated labels among N(w), every label present, with total repeat excess d(w)-11. Pick ANY selected set T containing D_w, but |T|<=10. (If all 11 labels duplicated, this route cannot choose T.) Extend those original classes successively as maximal independent sets preserving future original classes, as in GLOBAL_ALL_PALETTE_RESIDUAL_SUPPORTS. w remains: each selected label already has neighbours at w. All original neighbours of w whose colours are not in T are singleton in f. Since T captures ALL repeat excess,
    p_T(w)=b_T(w)=11-|T|=k',
so w is now a tight root in EVERY actual critical core K_T.

The deterministic closure from that note works unchanged. Additional important strengthening: EVERY forced vertex v (tight OR NOT) sees EACH selected colour in the ORIGINAL f. If any i in T absent at v, choose i FIRST and include v in the maximal independent extension of its original class, while preserving other original selected classes. Then v removed, contrary to being forced in every actual choice. This is stronger than just b_T(v)>=k'. In particular any connected component of original L after excluding originally selected labels that is touched by a forced tight root w is wholly forced and tight: at a forced L vertex, b_T>=k' and no selected colour missing imply all selected counts exactly1. It forces its unselected neighbours, etc. The resulting original L components plus w form an induced Gallai subgraph of EVERY actual K_T, and all their unselected original boundary vertices see every selected colour in f. Any selected-label excess at a forced vertex is <=d_G(v)-11. In the original low-root case this gives exact palette domination across arbitrarily long L paths for EVERY T, not only through individually examined moves.

For d(w)<=14, |D_w|<=3, so we can always capture the repeat excess of an original d12/d13/d14 vacancy in three selected classes. Thus conditional on ordinary BK9/no-K9, in every such actual f and every triple T containing D_w, there must still be a root-connected surviving original high OTHER THAN w, with repeat-loss on T at most q_h-1. w is tight and cannot be that carrier. For larger degrees the same tight forcing works for any T containing D_w even if >3; BK9 carrier criterion only asserted when |T|<=3. This recasts high deletions as exact tight residual-root situations without assuming original H colourability or bounded graph order.

## 4. Next obligation

The structural eta capacity (A) is one successful removal of an independent-state accounting problem, but does not supply the unavoidable >4Q high-contact deficit required for a proof. Need force such spread or derive actual contradiction from the low12 two-component duplicate locks and/or the all-vacancy palette-root constraints, while explicitly handling isolated high-free roots. No universal proof yet; upper bound remains12.
