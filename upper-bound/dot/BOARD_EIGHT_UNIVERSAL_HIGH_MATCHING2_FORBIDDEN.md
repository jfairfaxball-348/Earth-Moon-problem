# Eight common degree-eight candidates: matching-two complement also impossible

30 Dec 2026. **All-order reduction with independently replayed tiny local interface verification**, not generic board-order enumeration. Setup K maxdegree8, chi8, no K8; J common deletion set, M=degree8(J) of size8 with universal v in M, L=degree7(J). Q=complement M on seven non-v sites (v isolate). Here matching number exactly2. Complements with matching3 excluded analytically in BOARD_EIGHT_UNIVERSAL_HIGH_MATCHING3_FORBIDDEN. We prove matching2 impossible at arbitrary K order.

## 1. Matching colorings and rigorous scope of the finite check

Every size2 missing-edge matching of Q gives two pairs, four singleton groups including v, hence six distinct labels for M. Lists after freezing W=K−J are >=5; pair common lists>=3, assign pairs first then three nonglobal-v singletons (positions3..5); v list>=6 (M-degree7), assign last. Thus EVERY such grouping works on M for ANY actual outside coloring. All defect checks depend on equality groups, not their actual labels.

Erdős–Gallai matching bound on Q (7 vertices, matching2) gives f<=11 (e.g. [Alon and Frankl](https://web.math.princeton.edu/PDFS/teg3.pdf#page=2)); therefore total L-M contacts <=8+2f<=30. As before C Gallai, bad lists exact; all private vertices of leaf block or single block must see their required number r distinct exterior colors and IDENTICAL sets. v singleton with cap1 cannot appear in any such leaf-private set of size>=2. Bad components min internal degree>=1 (six M colors, isolated L needs7). Single K2 needs r6 with v full on two, impossible. Single K3 r5 (b=15) is possible; larger single clique only K4 could use partial pair (cost16), others all-full excluded. Single odd cycle r5 needs at least5 full sites, size l<=7 by M-site cap; check l5,7. For multiblock, leaf-private size t1 needs all six colors INCLUDING v; hence at most ONE leaf t1 across any bad component, as cap1. Other leaves: clique t2..6 requires r=7−t; t>=3 all-full excluded, partial pair covers<=4 so t>=5 can't fail. Odd-cycle leaf private t even >=4, requires r5; check4,6, larger impossible cap7 and partial pair size<=4. Every relevant multiblock has >=2 private leaves with one t>=2, and cost b>=20 (base7 + leaf t1 cost5 + t2/3/4 cost>=8; others at least as large, any t>=5 all impossible). Thus if any multiblock at risk, no other relevant component can exist with total budget30 (single risk min15, multi >=20). If only singles, at most two K3, or one K4/other.

This establishes why the finite interface check below suffices at UNBOUNDED K order: at most seven non-v high positions, one private leaf test at a time, plus comparison of two local tests sharing contact budget. No need enumerate C size, actual K, or arbitrary order witnesses.

## 2. Exact local profile enumeration

For a private set of t>=2 vertices, each of r required exterior colors must occur exactly once at every private vertex. Each group (pair or singleton) that is used is either a single FULL site (touching all t) with any paired partner absent, or a pair of PARTIAL sites whose nonempty contact masks partition private set, each partial size<=2 by prior local lemma. A double partial (size2 when not full) must MISS every full site with t>=3 in K (i.e. adjacent it in Q): full has >=3 C contacts, double frozen. Every site x among seven non-v positions has capacity for low contacts <=1+d_Q(x) (M degree7−d_Q). We impose only these necessary local conditions; extra graph edges/block constraints omitted safely.

For each Q, private t,r, generate all profiles compatible with ANY size2 matching under these conditions, and compute exactly which matchings fail the local test (all rows r distinct and SAME group set). Full-only profiles skipped only in cases with proven all-full exclusion. For two profiles, combined per-site private contacts <= capacity necessary if distinct components/leaves. Whole-row indices are fixed labels; no unproved symmetries in attachment pattern generation.

Primary [verify_m8_match2_leaf_profiles.js](verify_m8_match2_leaf_profiles.js) generates all unlabeled Q order7 by canonical degree-class permutation recursion, filters matching2, and enumerates contacts by assigning each matched/single group full, partial or absent. **73 Q** canonical graphs with matching exactly2 out of1044 unlabeled order7. Independent [verify_m8_match2_leaf_profiles_alt.js](verify_m8_match2_leaf_profiles_alt.js) covers all Q using FOUR explicit host graphs from Tutte–Berge, generates attachment patterns by selecting partial sites/pairs FIRST and then full sites, and independently replays local failing matchings by equality masks. The hosts are:
- X empty in Tutte-Berge with >=3 odd comps on7: Q subgraph of K5+I2 or K3+K3+I1 (component-size partitions fit one of these);
- |X|=1 with >=4 odd comps on6: subgraph of K1 joined to (K3+I3);
- |X|=2 with >=5 odd comps on5: K2 joined to I5.
Berge set size<=2 because 7−|X|>=|X|+3. Enumerating subgraphs of hosts yields3184 distinct labeled Q (duplicates among hosts merged), 3002 with matching2. This is independent coverage of every Q up to labels; no reliance on primary isomorphism canonicalizer. Exact counts and failure examples in [m8_match2_leaf_profile_audit.json](m8_match2_leaf_profile_audit.json). Both completed in seconds in V8.

### Results

| profile | primary count | primary fails ALL matchings | independent labeled count | independent fails all |
|--|--:|--:|--:|--:|
| single K3 |660|2|2162|2|
| single K4 or larger clique |0|0|0|0|
| leaf t2 |2646|30|49696|634|
| leaf t3 |2682|0|22800|0|
| leaf t4 |1242|0|11268|0|
| leaf t5/6, odd leaf t4/6, odd single5/7 |0|0|0|0|

Both verify:
1. NO two single-K3 profiles respecting summed site capacities have failure masks whose union covers all size2 matchings.
2. Each single-K3 all-fail profile is Q=K2,5 (optionally added center-center edge), all five leaf-side sites FULL. Those five are a clique in M; C triangle joins them -> K8, excluded.
3. NO two all-fail leaf-t2 profiles respect summed site capacities.
4. Pair an all-fail t2 leaf with any all-fail t1 leaf (v full plus five of seven other sites; every matching must hit the two OMITTED non-v sites in distinct pairs). Exactly TWO compatible cases in each implementation: Q=K2,5 optional center edge, five leaf-side sites A all FULL on t2 and all five on t1; the omitted t1 sites are exactly the two centers. In independent script every other structural exception count zero.

The independent proof loops every capacity-compatible pair of single-K3 masks, and every all-fail t2 pair and t1 omission, checking these exact structural outputs. The raw all-fail leaf2 cases are not declared excluded until component-level argument next.

## 3. Apply to arbitrary C

If only single-block risks, all individually repaired (single3 allfail invalid K8; other single types no admissible profile) and two K3 have common repairing matching. If multiblock C at risk, no other relevant component by contact budget. If ANY leaf t>=2 has a repairing matching, that suffices to color C (local canonical condition fails). Since at most one t1 leaf in a failing pattern (v cap1), and no two t2 all-fail compatible, the sole possible remaining multi case is exactly two leaves: t1 and t2 both allfail, with the K2,5 center configuration above. Any additional leaf would give either another t1 (impossible), another t2 (capacity), or a repairable leaf.

In this configuration five sites A form K5 in M, v universal joins them, and two centers B={b1,b2} have no edges to A in K. Each A site has cap3 and uses ALL3 contacts on the private vertices of the two leaves (one t1 private vertex, two t2 private vertices). v uses its sole capacity on t1 private. Thus EVERY other low vertex of C can contact ONLY the two center sites in M, so its internal C degree>=5.

Block tree of C is a path (exactly2 leaves). The t2 leaf triangle cutpoint has internal degree2 from that block. It cannot coincide with other leaf cutpoint (would have degree3<5). Its adjacent block cannot be edge (degree3<5), odd cycle (degree4, plus private low degree2<5), clique size<=5 (has private vertices of degree<=4), or K7 (cut vertex degree2+6=8>7). It must be K6. This block has two cutpoints and FOUR private vertices, each degree5 internally and hence adjacent to BOTH centers B. Its articulation with t2 leaf has degree7, full seven-list.

For any size2 matching in Q, each center paired to distinct A site, all A sites have FIVE distinct labels, v sixth, one unused c. The two private vertices of the t2 leaf have identical lists {label(v), c}, forcing that triangle's canonical block palette to these two. At shared cutpoint with K6, K6 block palette must be the other FIVE labels (all A colors). But each private K6 vertex sees both B centers, whose two distinct labels are A colors; its list includes BOTH label(v) and c, contrary to canonical block palette! Therefore C colors under any such grouping in this remaining configuration. This finishes the last possible multi case.

## 4. Consequence and scope

For m=8 universal high candidate, matching number3 already impossible; matching number2 now impossible, using small mandatory leaf-interface verification at arbitrary order. Remaining Q matching<=1 (star/triangle/empty). Since no K8, empty Q impossible. Main arithmetic proof no external referee; two independent enumerators of explicit local constraints with all exceptions resolved. This is NOT a classification of boards up to some order or a full Earth–Moon proof. Universal bound remains12.
