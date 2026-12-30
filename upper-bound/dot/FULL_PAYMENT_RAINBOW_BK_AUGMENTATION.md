# Full-payment rainbow augmentation, general high-cover condition

30 Dec 2026. Conditional on BK9; uses actual full-payment property and, for certain applications, Theorem16. No dependence on overall order. Complements BK_AUGMENTED_BOUNDARY_RANK and FREE_REGION_EULER_POTENTIAL.

Let G be minimum biplanar non-11-colorable, D a full-payment region, H=G−D. In EVERY proper 11-coloring H, each N_H(v) for v in D is rainbow (if duplicate, list has surplus and pays region). Fix v with cut degree c=|N_H(v)|<=11.

## General clique-clone obstruction

Set t=12−c. Form auxiliary graph J from H by adding t new vertices inducing K_t, each adjacent to every vertex of N=N_H(v). Any proper 11-coloring of J restricts to H, where N is rainbow and thus c labels are occupied. New clique requires t further distinct labels, 12 in total: impossible.

Each new clone has degree c+t−1=11. Outside N degrees unchanged; in N degrees increase by t. Define the boosted exceptional graph on the vertices u of H with d_H(u)+t*[u in N]>=13. If this graph is 3-colorable and J has NO K9, then remove three maximal independent sets seeded by its three classes. All remaining vertices were degree<=12 in J and lose one per set, so max degree<=9. BK9 gives 8 colors on residue, yielding 11-coloring J, contradiction.

K9-free test: H is K9-free; any new clique can use at most t clones and old vertices only from N. Thus exactly the sufficient condition omega(H[N])+t<=8 (if t>8 such clone test cannot work). In particular for c=10,t=2 the obstruction only needs N to be K7-free and boosted exceptional graph 3-colorable. This condition is true for **all sizes of H**, and J need not itself be biplanar.

So in any counterexample, for EVERY vertex v of any full-payment region having c=10:
* either its cut neighborhood contains K7;
* or boosting each N neighbor by 2 produces a non-3-colorable exceptional induced graph.

If v and its entire exterior neighborhood are original low vertices, the first alternative is excluded by Theorem16: v together with K7 would be all-low K8. If all N neighbors current degree<=10, none become new high at all, so a 3-colorable current high exterior then suffices to pay D! In particular a low cut10 vertex with exclusively low exterior neighbors cannot survive if all those neighbors have at least two D contacts or original degree11. This applies to tight-grown regions after arbitrary length, including regions with all profiles neutral.

For c=9,t=3, require N K6-free and boosted exceptional graph 3-colorable; ordinary N neighbors of current degree<=9 do not become exceptional. Analogous statements at lower cut degrees when clone clique size allows. Upper bound on clique number of N can be tightened by known low-clique geometric exclusions, rather than assuming an arbitrary colorability bound of H.

For exterior high triangle (exactly four original highs in K4, D absorbs one), new high set in the c10 case consists of original surviving current highs and loose ordinary cut-neighbors with d_H=11. All old original highs in N may be included too if boosted. If remaining triangle intact, the new low exceptions must be assigned one of the three missed-high labels. In particular any low new exception already adjacent to all three highs obstructs; otherwise the question is only list-3-colorability of the loose-neighbor graph with lists given by missed highs. It is enough to exhibit such a coloring, not to remove every loose boundary vertex. For an internal vertex with no exterior high neighbor, original low v, the K7 test is automatic. Therefore every such cut10 v must have a loose low neighbor, and in fact its loose-neighbor graph must be uncolorable using missing-high lists. This is a genuine arbitrary-order necessary interaction, not simply a degree count.

## Residual rainbow strengthening

Let the exterior high graph be 3-colorable, and choose ANY three successive maximal independent sets seeded by its high classes as in EXACT_BOUNDARY_CLASS_BK. Residual R has max degree<=9, no K8 if all remaining vertices original low. Every ordinary cut-neighbor of D surviving R has degree<=8: it started in H at <=11 and lost one neighbor to each of the three sets.

For any internal v of D, its surviving exterior neighbors B=N_H(v) intersect R must be rainbow in EVERY proper 8-coloring R (combine with the three reserved sets). Therefore |B|<=7, NOT merely <=8: if eight members, add an apex adjacent to those eight. Degrees remain <=9; no K9 since R has no K8. BK gives an 8-coloring avoiding their colors on apex, impossible because all eight must be distinct. Generalization: any forced-rainbow set of degree<=8 vertices in a K8-free Delta9 8-colorable graph has at most seven vertices (under BK9).

Thus each cut10 internal vertex must have **exactly one neighbor in each of the three selected independent sets**, for EVERY such choice (otherwise at least8 remain), and at most7 residual neighbors; each cut9 vertex must meet at least two sets. If an internal v has eight or more active ordinary neighbors in any full-payment region leaving high3colorable low-only residue, region pays, since all active ordinary neighbors survive every seeded three-set sequence by EXACT_BOUNDARY_CLASS_BK. This is a new per-vertex **upper** active-incidence bound to combine with boundary-rank lower bounds.

If for cut10 v some high class C_j has no neighbor of v, use exact first class excluding all ordinary N_H(v) (which started at <=11). If every such excluded vertex had current degree<=10, each remaining cut-neighbor loses the later two maximal-set neighbors and therefore still has degree<=8. At most two neighbors receive reserved colors, leaving at least eight cut-neighbors of degree<=8 in R. The same apex contradiction applies. Consequently a cut10 v with all exterior ordinary neighbors current<=10 must touch each high color class, even when K7 test in clique-clone obstruction is not available. More generally if the exact first class can be chosen so that each surviving cut-neighbor originally degree11 loses one extra neighbor to that class (or the later two), the same argument works. Do not assume this loss automatically for excluded vertices.

## Combined rank/incoming incidence

For the high K3 case and a retained nonzero-total profile space of rank r, prior BK_AUGMENTED_BOUNDARY_RANK requires n_A>=11 (or >=r+11 if r>=2). The rainbow strengthening yields at most seven ordinary active neighbors per internal vertex (for every vertex, regardless of its weight). Active ordinary neighbors touch at most two D vertices, so if any retained profile is supported on a single internal vertex then |A|<=7, impossible. For a profile with positive/negative mass restricted to small internal subset S, at most 7|S| active ordinary neighbors can receive that sign. Combining apex avoidance of nine same-sign vertices with mass requirements gives quantitative tests for low-support signed profiles.

The main point is the joint lower demand on the high triangle and local upper clearance on each retained support vertex, plus non-3-colorable boosted exceptional subgraph at each cut10 low vertex. Need global packing/occurrence or explicit growth to exploit these; no universal 11-color theorem yet.
