# Actual one-defect K5 trap: saturated blocker classification without pure-Phi assumption

30 Dec 2026. H4 with high-free S7, four singleton labels, q-first q=1 optimum. Assume the actual combined singleton-low component D hosting the flaw is isolated K5 with no same-four-palette high neighbors (each D vertex full residual degree4 and d_G12). This is one possible true Gallai trap from BIG_PALETTE_ORBIT_GALLAI_TRAPS, not claimed unavoidable. Overload S vertices cannot neighbor D: the entire K5 has all vertices reachable as sole defect by recoloring its four labels, maintaining Phi (S fixed, singleton label penalty constant, exactly one monochromatic edge). S may contain overloads elsewhere (unlike pure Lovasz min).

## 1. Rainbow constraints on saturated S vertices

Any saturated S low u (degree within S exactly7) must have >=1 neighbor in each of the four singleton labels, in EVERY such K5 relabeling. Otherwise moving u to an empty-neighbor singleton costs Phi−1 and creates no new defect while S−u remains proper, contradict min Phi at q=1. The total outside S degree of u is 4 if original root11 or5 if d12.

Every K5 near-coloring using4 labels has exactly one doubled label, any chosen pair of vertices and any choice of repeated label, remaining three labels distinct. Exterior outside D fixed. If u has k neighbors in D:
- root11 with k>=1 impossible: for k1..4 choose D repeated pair when possible and permute labels to duplicate at least one of four seen labels, leaving a missing singleton. For k1 just choose its D-neighbor label among the other 3; for k>=2 choose a pair of its D-neighbors to repeat (even k4).
- d12 k1: its other four outside-S neighbors MUST already have all four distinct labels; else choose the D-neighbor color among those already present and some singleton missing.
- d12 k2: assign its two D-neighbors the same label already present among other3 outside-S neighbors; missing label.
- d12 k3: use exactly2 labels on the three D-neighbors; choose to overlap other2 exterior colors as much as possible, union<=3.
- d12 k4: use3 labels on four D-neighbors, including label of the remaining outside neighbor, union3.
- d12 k5 allowed (complete to D, no other outside-S neighbors).

Thus saturated blockers have exactly ONE or ALL FIVE D contacts, and are d12. This derives the same reservoir contact dichotomy as pure-Phi argument but now for actual q1 optimum with possible overloads elsewhere.

## 2. Full blockers form clique even at q-first optimum

Suppose two nonadjacent saturated full blockers u,w. Choose any v,x in D as sole bad pair with repeated label c. Both u,w each see exactly those two vertices in c. Move v into S and u,w into singleton c. Individual Phi costs +1,+1,+1 minus4 corrections on cross uv,wv, hence −1. S−{u,w}+v proper7colorable greedily (v loses two of its eight S-neighbors, so <=6). In singleton c, old defect vx gone, new u,w both only neighbor x; deleting x covers both new bad edges since u,w nonadjacent. Thus q<=1 (cannot be0), contradict Phi minimum. Therefore full blockers form clique and at most TWO by no-low-K8 with D. Q=D plus full blockers is low clique order5..7.

For two saturated SINGLE blockers u,w of same v which are nonadjacent, their other four outside-S low neighborhoods cannot share a low z. Otherwise choose repeated label c of vx to be z's label. Both u,w have exactly one other c-neighbor z besides v. Same triple move makes singleton edges uz,wz, deletion z covers both, Phi−1 contradiction. Thus nonadjacent single blockers have disjoint exterior low contact sets (they may share highs).

## 3. Consequence / scope

Actual q1 K5 defects can activate every vertex of D and choose any labels on D, allowing stronger local classifications than arbitrary lex-Phi singleton case. Need use full-blocker reservoir / unsaturated apex supply to produce a 7-colorable S+v or an overload exchange moving defect to a more tractable component. We have not proved all saturated blockers of v form clique; nonadjacent single blockers with disjoint external low neighborhoods remain possible. Existing overloads elsewhere in S can still make S+v 8-critical. Universal bound remains12.
