# Targeted harmonic slack creates guaranteed save donors for any chosen root

30 Dec 2026. Combines AMPLIFIED_HARMONIC_SLACK_FORCED_RANK_SEEDS with HARMONIC_ORDER_WEAK_SAVE_MATCHING; actual arbitrary-order local guarantee. No BK; not guarantee all tight vertices paid simultaneously.

## 1. Mark all neighbors of one original degree11 root

For ANY chosen original degree11 root x, prescribe m_u=2 for every one of its 11 neighbors. Total22<=23, per vertex/pair strict, hence targeted harmonic realization L(u)<5 for all neighbors and L<6 everywhere. In any order descending those harmonic weights, every neighbor u of x has at most NINE earlier neighbors (p(u)<=9 because ten nonlower neighbors would contribute>=5). x itself has p(x)<=11. If p(x)<=10, no save needed. If p(x)=11, choose its LAST earlier neighbor u; at that moment x has ten predecessor contacts before u (i(u,x)=10), donor u p<=9, so eligible. Thus one can always pay the sole possible rank-tightness of ANY specified root in a rank order, independently of arbitrary high degrees/graph order. This is stronger than trying fixed canonical weight orders where the one unmatched root may have zero donors (as in tbA/p78bar calibration).

This uses target-adapted weights, not fixed canonical. Other vertices' rank and tightness may change. It guarantees some donor for x, NOT the matching for all tight vertices. In particular cannot iteratively mark every bad root while retaining cumulative budget (24+shared slack). Need genuine global choice/augmenting strategy.

## 2. Prescribed donor capacities

For any v with assigned strict slack m_v, L(v)<6−m_v/2 gives p(v)<=11−m_v (integer m_v). Hence budget at its deletion >=m_v−1 (with no incoming saves). If v is last earlier neighbor of k vertices needing exactly one save and all otherwise already at budget0, assigning m_v>=k+1 guarantees budget>=k, enough to save all k via MultiSave union bound. For ordinary one-save donors m=2 as above. For a target x with p(x)=11, a marked neighbor u not necessarily last is eligible if its actual predecessor index i(u,x)>11−m_u. Thus marking increasingly high-cap units on some candidate set guarantees donation if one of them occurs sufficiently late among x's earlier neighbors. All target prescriptions subject to strict cut budget from amplified slack theorem.

## 3. Potentially choose several overlapping neighborhoods, not generic scanning

If a set X of root candidates has union of neighborhoods size<=11 (or other weighted local target cover within slack budget23), marking their union with m=2 guarantees each tight x∈X has at least an eligible last donor. Matching collisions still need handle; if same u serves several last-neighbor targets, increase its prescribed capacity as §2 if total/cut budget permits. Such local configurations could occur in low Gallai tree cliques or overlapping roots, but not assumed universal. Marking donor sets instead of vacancy endpoints is a new way to use harmonic slack toward actual legal color-save operations, rather than just supplying one-edge deletion paths.

## 4. Generic union warning

The fact each planar layer is weakly4-degenerate does NOT imply union weakly10-degenerate for arbitrary such layer graphs. Counterexample K13 as union of two 4-DEGENERATE graphs: split vertices into A=5, X=4, Y=4. First graph includes K5 on A, K4 on X, each x_i attached to a_i (i=1..4), each y_i attached to all A except a_i, no other edges. All X/Y degrees4, then A K5 degeneracy4. Complement inside K13 has each A degree4, remove A then X independent each complete to four Y, then Y K4; again 4-degenerate. K13 needs13 colors. Layers not planar; thus genuine geometry or joint order mandatory, no generic subadditivity shortcut.

Universal bound remains12. Main goal find global save assignment/relay or actual unavoidability of a reducible root/patch, not merely mark a single candidate and call complete.
