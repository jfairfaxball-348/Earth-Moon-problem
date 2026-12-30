# K4 vacancy reservoirs: exact free rotations, exterior coverage, and Hall locks

30 Dec 2026. Continuation of PRECOLORED_VACANCY_GALLAI_WITNESS. Arbitrary H precolored with 11 by minimality, three high classes seeded. This reduces remaining non-high-attached dangerous vertices to modules of size4..7 for an arbitrary number of modules, with exact structural and palette constraints. No generic graph-order exclusion.

## 1. Entire clique reservoir rotates freely in an optimal partition

In optimal partition S maximizing assigned lows, minimizing e(R), let P=K3 ordinary assigned component of a K4 witness region, and B_P all dangerous lows touching P. Recall each touches all three P vertices, no other S-neighbor, B_P clique; Q=P∪B_P clique of size r+3≤7, r=|B_P| in1..4. All Q vertices original degree12. Since each u in P has d_S(u)=2 (ports) and each b∈B_P has exactly its three P neighbors in S, **NO vertex of Q has a neighbor in S outside P**. Thus choose ANY three vertices P' of Q, assign bijectively to 3 reserved colors in any order, keep all other memberships unchanged. Properness preserved, assigned number unchanged. Internal residual Q clique size r; each Q vertex external degree 12−(r+2)=10−r, all external neighbors in R outside Q. Hence external R-edge contribution from retained r always r(10−r), same for every choice. So e(R) unchanged, optimum remains, each unassigned Q vertex still dangerous (d_R=9). All rotations valid even with arbitrary high seed graph.

Distinct K4 reservoirs are disjoint: their ordinary P components disjoint; a bad vertex attached to one P uses all 3 blocked colors and cannot attach to other P. All cross edges between reservoirs lie between their initially unassigned B's, since P vertices have no S-neighbors outside P and B has no S-neighbor outside own P. Important: simultaneous arbitrary rotations of adjacent reservoirs need not preserve independence because former B may become reserved; only one reservoir arbitrary against fixed others, or anticomplete family simultaneous.

## 2. External ordinary vertices either have all three blockers outside Q or are complete to Q

Let w∈R−Q original low. If some reserved color j absent at w outside Q, then **w must be adjacent every vertex of Q**: any nonneighbor could be assigned j in a free rotation, leaving w with NO neighbor in reserved class j, contradict maximal assigned count. Thus if w not complete to Q, it already sees all3 reserved colors outside Q, independently of Q's choice. If complete, it loses exactly3 Q neighbors for every rotation and all colors covered by Q.

If w outside Q dangerous in initial partition and complete to Q, then all its seed neighbors are precisely P, so belongs B_P, contradiction. Hence every outside dangerous w touching Q is anticomplete P, may touch B_P only. This particularly confirms external B-B cross edge structure.

If optimize further to minimize total dangerous count, Q's chosen reserve triple P is a **maximum coverage 3-subset** of the following family: outside original d12 low vertices w with precisely three reserved neighbors outside Q (hence all three colors) and nonempty proper N_Q(w), not complete Q. Their danger status iff P∩N_Q(w)=empty. All other ordinary residual vertices have danger status invariant under rotating Q (original d11 never dangerous; d12 with >=4 outside seeds always safe; complete Q constant counts; no Q neighbor unchanged). Thus maximizing covered members of this family necessary at each Q. In particular for b∈B_P, any swap with p∈P must cover no more previously uncovered family vertices than it uncovers. Summing over p gives

    3 * #{outside dangerous neighbors of b}
        <= #family vertices uniquely hit by P AND not adjacent b.

Each such uniquely hit vertex is currently residual-degree8 (one extra seed contact), and becomes dangerous if its unique P hit is removed. This is an exact exchange/discharge inequality, not assume cross reservoirs anticomplete. Each external dangerous neighbor of b in other reservoir belongs to family. More generally summing b∈B_P bounds 3 times dangerous cross-incidence by r times count uniquely hit degree8 low neighbors of P. Could be used with choosing max-residual-slack/critical support objective.

## 3. Hall matching lock for a single reservoir with other colors fixed

Hold S outside Q fixed, precolor K by its eight residual labels, and assume remaining low graph outside Q already properly colored from eight residual labels. All external neighbors of Q in that residual set; no external reserved colors. Let L(v)⊆[8] be residual colors absent on its external neighbors. At most 10−r outside contacts, so |L(v)|>=r−2 (or >=0 if negative). We may choose ANY r of Q to receive distinct residual colors from L and give complementary 3 vertices reserved labels. This colors Q completely, no issue with S outside Q. Thus extension iff matching of size>=r between r+3 candidates and eight labels. By Hall/deficiency of bipartite matching, failure only when some subset W has |W|−|union L(W)|>=4. Using individual bound, for r=1,2,3,4, equivalently either:
* TYPE A: union of ALL Q lists <=r−1; OR
* TYPE B: at least r+2 candidates share union <=r−2 (impossible for r=1 when bound negative).
Proof any |W|<=r+1 gives difference<=3 since |union|>=max(0,r−2) (for nonempty W); remaining sizes r+2,r+3 yield stated cases. Conversely both fail matching.

Rephrase actual color palette locks:
* Type A: at least 9−r RESIDUAL colors present in every Q external neighborhood (one fewer than external degree10−r).
* Type B: at least r+2 candidates have exactly same 10−r forbidden residual colors, all their 10−r external neighbors rainbow (no extra). 
For r=1, all four candidates must see ALL8 residual colors among nine outside neighbors. For r=2, all5 see >=7 common among8 outside or at least4 external rainbow with same8. For r=3,4 analogous. This is a structurally bounded reservoir interface induced by arbitrary-size optimal vacancy partition, not enumeration of candidate graph orders. It mirrors no-low-K8 Hall obstruction at an entirely different scale: exterior fewer colors and ability to select residual part. Need force palette violation by contractions/augmentations, shared exterior pair repairs or affine arguments.

## 4. All-low exterior list closure if reservoirs deferred

Fix precoloring of K with 8 colors. Remove from low residual ALL dangerous B_P in K4 reservoirs, retain their P in S initially (deferred entire Q). If no nonreservoir dangerous B* remain, every remaining low vertex has list size>=its original residual low degree, and if it has neighbor in any removed B_P, strict surplus after removal. Thus every connected component of resulting low graph that touches a removed B vertex is automatically list-colorable (connected with degree-list surplus); others need be nonGallai or have actual list slack. This is an arbitrary-order decomposition: the only possible exterior list obstructions are low Gallai components of exact lists disjoint from the removed B sets. If some B* remain, their degree−1 deficits must be repaired separately.

Once outside colored, apply individual reservoir Hall condition. Pairwise anticomplete reservoirs can each rotate/restore independently, but adjacent reservoirs have B-B cross edges and may require coordinated restoration/reserved-color choices. Cannot infer whole coloring from individual Hall success in presence of these edges. This is the next global packing gap.

Universal Earth–Moon upper bound remains12. All claims are analytic and no generic graph-order enumeration.
