# All-order minimal unknown Δ8 critical graph has no nontrivial cut ≤11

29 Dec 2026 20:56 UTC. **General (arbitrary-order) structural theorem, computer-assisted by a local boundary lemma on at most eleven cut endpoints.** This is an example of the research direction John requested: the finite check follows from an all-order reduction and does NOT grow with the order of the candidate graph. It is NOT the universal 11-colour bound and does not assume every actual Earth–Moon residual member is a globally smallest abstract unknown.

## Result

Let J be a globally minimum-order vertex-8-critical graph with maximum degree≤8 other than K8 or Catlin C5[K3], if any exist. Then **every nontrivial edge cut (both shores have at least two vertices) has at least 12 edges**. The same conclusion holds for unknown J of order≤29 under already established finite abstract classification through22 and disjoint-K7 property through30 (in fact this finite application is ancillary). Thus every low pair degree7+7 adjacent has cut12 exactly, the first possible nontrivial cut. The new local lemma applies regardless of J's order.

Previous [SMALL_CUT_AUGMENTATION.md](SMALL_CUT_AUGMENTATION.md) proved exclusion through9, and for r10/11 unweighted dominant boundary. Here finish *all weighted dominant boundary patterns* for r10/11, with two independent exact implementations. The degree-7/8 abstract obstruction still not eliminated; nontrivial cuts of size≥12 and arbitrary actual residuals remain.

## Why a bounded local lemma is sufficient at ANY graph order

Given a nontrivial cut of size r≤11, standard Hall applied to palette permutations forces fixed rainbow and dominant shores across all proper 7-colourings. Dominant shore T requires some colour to account for ≥7 of its cut-incidence tokens. Choose a connected component T0 of T that itself always has such a dominant colour. Existence: if each component admits a proper colouring with at most6 tokens in each colour, permute their palettes iteratively using opposite-sorted token histograms. Since total≤11, no sum of an entry pair can reach7 without total≥13, so align all components avoiding dominance. Contradiction.

Let r0 be the cut tokens incident to T0, 7≤r0≤11. T0 cannot be a singleton: in the original nontrivial r≤11 cut, moving any endpoint of cut-degree m to other shore gives cut size≤r+8−2m, hence m≤floor((r+1)/2)≤6 from 7-edge connectivity. Cut T0-vs-rest is itself nontrivial. If r0≤9, prior theorem contradiction. At r0=10/11, each boundary vertex v of T0 gets positive weight w_v equal its cut degree, sum r0, max≤floor((r0+1)/2), and degree within T0≤8−w_v. Let B be graph induced by the boundary vertices (≤11 of them). B has a weighted independent set of weight≥7, because every proper 7-colouring of T0 has that dominant colour. This is the only property of T0 colourings needed in the finite lemma. 

Seek augmentation A of ≤r0−6 missing edges among B, at most w_v incident at v, such that B+A has no independent set of weight≥7. Then T0+A is non-7-colourable (any proper colouring of it is of original T0, whose dominant colour now impossible), Δ≤8, and strictly smaller than J. Hence contains an 8-critical member K8 or Catlin under globally-minimal premise. Catlin impossible by saturation: each original cut token incident to a vertex of resulting Catlin must have been replaced by an added edge, because Catlin degree8 and total additions per vertex never exceed missing cut edges; also no original T0 edge leaves Catlin. Removing ≤r0−6≤5 added edges keeps Catlin connected, so Catlin minus added edges is entire connected T0. Its total original cut weight then equals twice the number of added edges, at most2(r0−6)<r0, contradiction. K8 cannot use no new edges (J no K8) or just one (undo it gives two overlapping K7s of J, excluded for globally smallest unknown). For a K8 using ≥2 added edges, let P be the union of endpoints of its used augmentation edges. Necessarily:
1. 3≤|P|≤8, P is a clique in B+A;
2. at least two edges of A inside P;
3. every v∈P has at least w_v−1 added neighbours within P, since its original T0 degree≤8−w_v while it now has degree7 in K8 and all its K8-new neighbours are represented in P.
Thus a safe local augmentation eliminates every such potential clique P. These are **necessary** tests only, so eliminating P this way is safe even though real K8 completion outside B is not enumerated.

## Exact local boundary lemma
For r0=10,11 weighted endpoint patterns (positive integer w summing r0, max≤floor((r0+1)/2), some w>1), and ANY graph B on these endpoints with weighted independence number≥7, there exists safe augmentation as above except just one isomorphism type:
    r0=11, weights (6,1,1,1,1,1), B = isolated weight6 vertex joined to nobody, five weight1 vertices inducing K5.
This sole residual cannot occur in a J with no nontrivial cuts through9: move its weight6 endpoint h to the other shore of the r0=11 cut. New nontrivial cut ≤11−6+(8−6)=7. Both new shores size≥2 (at least five others on T0; original opposite contains ≥7 rainbow endpoints). Contradicts prior cut result. Unweighted cases handled by section5 of SMALL_CUT_AUGMENTATION.

### Coverage and primary exact solver
[cut_boundary_exact.cpp](cut_boundary_exact.cpp). Choose a **maximum-weight independent set D** of B, total W≥7, remaining O weight r0−W≤4. All weight partitions of each side (positive integers, cap), skip all weight1 (handled analytically). D independent. Enumerate every outside graph O up to permutations preserving equal weights; then every cross row neighbour mask to O, sorted within equal-weight D row groups. This covers all weighted B with chosen maximum D, up to relabelling; overcount harmless. A D is maximum iff for every independent R⊆O, w(R)≤w(N_D(R)), since a weighted-independent set with outside R can add every D vertex not neighbouring R. This is tested exactly. 
For any such R and every inclusion-minimal I⊆D−N_D(R) of weight≥7−w(R), augmentation must contain some edge inside R∪I. Build these constraints as bitmasks of permissible missing edges; remove supersets. Every original dangerous weighted independent set contains one of these. Backtrack: take uncovered constraint, branch on every currently permissible edge in it, obey edge count and endpoint degree caps. Prune whenever any endpoint union of ≥2 chosen edges satisfies the three K8 necessary conditions above. Monotone prune: a violating clique P remains a clique with all its added degree lower bounds satisfied under further additions. If branch hits all constraints and no unsafe clique, success. Exhaustion returns failed; node cap200,000 per query separately counted LIMIT, none hit. 

### Independent second implementation
[cut_boundary_exact_alt.cpp](cut_boundary_exact_alt.cpp). Reverse-weight-equivalent cross-row mask traversal and choose lexicographically maximum rather than minimum canonical outside graph. Checks maximum weighted independent set and generates every inclusion-minimal weight≥7 independent set by full independent-subset recursion on entire B rather than D/outer constraints. Clique hazard tests all subsets of augmentation-incident vertices (3..8), independent of primary's enumeration of endpoint-unions of subsets of added edges. Different edge branch tie-breaks. Both retained exactly same canonical graph counts per weight partition, eligible counts, solved/failed/limit counts, and same only residual B above.
380 weighted partition tasks:
| Quantity | Count |
|---|---:|
| Candidate boundary graphs (symmetry reduced) |5,890,226|
| D maximum / eligible |4,977,409|
| safe augmentations found |4,977,408|
| residual type |1|
| LIMIT |0|
All task summaries independently identical. Reproduce g++ -O3 -std=c++17 on both, CLI inclusive task range 1 380, or eight ranges of48. [Archive](cut_boundary_exact_replay.tar.gz.b64) decoded SHA256 97681ccfc636c9b19df3c4e38ed96821d20aacac6ddcea94e7470874b1aa5c69, primary and alternate eight shard logs, exploratory probe (20k samples earlier, not proof).

## Next all-order proof obligation

A minimal abstract unknown Δ8 graph has no nontrivial cut below12; this is a significant structural narrowing that cannot be obtained solely by ruling out bounded graph orders. Need leverage it to force contradiction (e.g. constraints on Gallai forest of degree7 vertices, density/edge cuts, or degree7-neighbour exchange mechanisms). For actual Earth–Moon F not globally smallest, augmentation produces a smaller *abstract* unknown, but does not imply it is an induced member of G; cannot silently assume global minimality. Independently, WEIGHTED_DEFECT_LOW_LOW provides an arbitrary-H all-order low-low defect localization, still requires repair. No universal bound change.
