# Order22: complete K7-free exclusion

29 Dec 2026, 03:25 UTC. **Finite theorem with independent case generation and 8,392 independently checked DRATs.** Completes the K7-free branch of order22. Combined with prior ORDER22_ALPHA3_CERTIFICATE, ORDER22_PARTIAL_EXTERIOR, ORDER22_J15_EXCLUSION, ORDER22_J41_EXCLUSION, ORDER22_J42_R5_EXCLUSION, every unknown order22 maxdegree8 vertex-8-critical graph must contain K7. The K7 branches are separate, and there is no universal bound improvement yet.

## 1. Exact remaining exterior case generation

By those notes, take E83..87, independent T4 maximizing degree-eight count g, and J7critical in F−T of order13. Remaining profiles j=e(J)>=43, or j42 with r>=6. U5 and T4 span K5 join I4 minus r of its 30 edges, z additional J edges. For each missing-edge pattern and each high flag vector H on the nine exterior vertices, h=|H|, g=|H∩T|, missing degrees m_v. Necessary:
- g>=1, no U vertex of degree7 with m=0, no independent four-set of exterior with >g degree-eight vertices.
- Number of highs in J is HJ=2E−154−h in 0..13. z=E−33−j−r−h>=0.
- For g<=2 let X=max(0,HJ−sum_{t high T}(3+m_t)); at least X high J vertices miss all high T, and each requires two low T neighbours. Hence 2X<=sum_{t low T}(2+m_t). For g=3 require X=0 directly; for g=4 no such restriction.
- g=2,E+j=129 impossible by nonadjacent twins, as proved in ORDER22_J13_NEXT_CONSTRAINTS.
These are equivalent to its aggregate inequality and stronger g3 bound. They do not presume realizability. r<=7 for j>=43, r<=8 for j42 by h>=g and HJ<=13. (Maximum j from maxdegree8 is52; j52 cannot satisfy budgets, included in alternate and omitted primary.)

[j13cases.cpp](j13cases.cpp) enumerates ALL r-missing masks under S5×S4, records canonical orbit of each high flag vector under the missing-graph stabilizer, checks constraints for every E,j,z. Independently [j13casealt.cpp](j13casealt.cpp) enumerates canonical missing U-U graphs and sorted 4-column 5-bit T adjacency multisets under U-U automorphisms, then maps to primary full-mask labels, and tests direct X inequalities. The exact canonical output lines with all admissible E:j:z profiles agree byte-for-byte after sorting. Counts:
    j>=43: r0..7 base graphs 1,2,7,23,75,221,625,1626
    high-flag profiles 4,23,136,538,1483,1754,546,0 = 4484.
    j42 r6..8 base graphs 625,1626,3860
    high-flag profiles 13248,4541,0 =17789.
Primary labelled missing masks counted exactly C(30,r) at each size. Independent generation checks the same base counts and exact flags. Case files and logs archived in j13_cases.tar.gz.b64.

## 2. j>=43: all nonempty lists extend; one empty T list repaired

Choose arbitrary proper seven-colouring of F[J] (criticality). Exterior U lists forbid at most h_u+m_u−1 colours, T at most 2+h_t+m_t. [j13rawlist.py](j13rawlist.py) applies exact list-assignment CEGAR, fixing one row's forbidden colours by palette permutation, and for discovered proper colour-class partitions adding all injective palette-assignment clauses in which an uncolourable list assignment must forbid at least one selected colour. Of4484 exact cases,4296 all-list-colourable and188 have an empty bound, no other bad assignments. Every empty bound is exactly one T vertex t=5 in canonical labelling, m_t=4 high or m_t=5 (high/low), with seven or eight J neighbours. All corresponding j,z profiles are j43,z0 or1, or j44,z0. [j13repairlist.py](j13repairlist.py) tests these188 after replacing the empty t list by a singleton (forbidden cap6). All 188 all-list-colourable. We justify the improved list below.

### J44 classification and J43/J44 neighbourhood repair

A K6-free 7-critical J13 of maximum degree8 with e=44 or45 cannot exist. If alpha<=2, complement triangle-free with maxdegree<=5 (neighbourhood is clique in J, no K6), hence J min degree>=7 and e>=46. Otherwise remove independent triple and choose 6-critical L on<=10 vertices. Gallai join decomposition: if no universal vertex, two noncomplete 3-critical factors C5 join C5 (order10,e35), plus18 triple incidences >=53. If universal, L order<=9, no K6, and noncomplete factor excess order over clique is2 or3, hence L=K3 join C5 (order8,e23) or K2 join 4-critical order7 (order9,e>=26). Their exteriors include independent triple: size5 degree sum>=30, internal<=7, total e(J)>=46; or size4 sum>=24/internal<=3 gives>=47. Contradiction. Thus J has K6.

Adapt exact earlier J13 attachment search to e44/45 ([j13e44_45.cpp](j13e44_45.cpp)); second implementation ([j13e44alt.cpp](j13e44alt.cpp)) uses Tarjan Gallai blocks, recursively generated partitions and colour-class-cover DP. Both geng -q -D5 7 0:9 runs exactly:
    graphs365 profiles22120 gallai_bad9551 hall_safe10685
    survivors1884 attachments695929 colorable596773 K7=95970
    notcritical3163 critical23
Canonical output after shortg agrees: two e44 and ten e45 graphs. e45 not needed here. Earlier e43 classification one graph A K4, B K3,C K3,D K2,w with joins A-D,A-w,B-C,B-w,C-D.

[j13repair.py](j13repair.py) enumerates J43, every one-edge augmentation of J43 preserving maximum degree8 (27 such), and two J44 graphs. All30 are seven-colourable and K7-free. For every subset S of size7 or8 of vertices having degree<=7 in F[J], and containing no K6, find proper seven-colouring of F[J] with at most6 different colours on S, by canonical colour-class enumeration. All11,810 admissible neighbourhoods succeed. Independently [j13repairalt.py](j13repairalt.py) computes exact chromatic number of each induced subset by independent-class DP, then asks if some independent seventh class disjoint from S leaves a 6-colourable remainder. The exact neighbourhood counts agree, all succeed. The empty T vertex's actual J neighbour set qualifies (degree<=7 within F[J] since t adds an edge; if S contains K6, t yields K7 in F). Thus choose colouring avoiding some colour on that S. The repaired singleton bound is justified; all 4484 exterior cases extend.

## 3. j42 with r>=6

Exact profiles have r6/7 only; z<=2 by budgets. Use classified two-outer-K4/middle-K4/apex shape and choose colour p on saturated apex and one middle vertex m (none other). All T except at most one t* adjacent m get p. U non-p lists forbid <=h_u+m_u−1 of six colours, t* non-p list forbids <=1+h_t*+m_t*. If some t could have an empty list, its m_t>=4; at most one such T (r<=7). Choose m avoiding it if possible; otherwise all four middle vertices adjacent to t, no extra J edges incident to them, so only z<=2 cross-outer edges. At most four t-neighbours in outer cliques. Choose m so the four-colour base outer clique has at most three such neighbours; place a non-middle colour q on a vertex missing t, use other four colours on five-palette outer clique (Hall for at most two extra cross forbiddances). Then t* has at least one non-p colour. This is the same repair as earlier j42 proof, now with z<=2.

[j42gen.py](j42gen.py) constructs for each of17,789 exterior flag cases the U-only list problem and four U+t* problems (one per T choice), using exact high flags, repaired nonempty bound for t*. Reduces by permutations of U preserving list lengths/t* adjacency to3911 distinct small graph/list-size problems. [j42rawsolve.py](j42rawsolve.py) checks all3911, of which3908 all-list-colourable, three empty-U exceptions. [j13verify.py](j13verify.py) map mode independently verifies all 88,945 case-map entries are isomorphic to their listed problem respecting list lengths and t* fixed; 12,425 distinct mapping checks (cache on literal patterns). The three empty-U signature cases occur in only one original exterior flag profile, R=63, H=481, E86,j42,z0. In this case U0 high has all six missing incidences (four U-U and two T-U), the other four U low have no J neighbours, all T high. U0 has six J neighbours. If it sees any middle vertex, choose that m to share p with apex, giving U0 at most five non-p colours forbidden. If it sees no middle, its six J neighbours occupy both outer cliques; choose one from each to share non-p colour (their base palettes have >=3 common colours, z0), again leaving a non-p colour q at U0. U0 nonadjacent all other U; colour q, t* if present avoids q as needed and has >=3 choices, then other four U with full six-colour lists choose distinct colours avoiding t*. This extends. Hence all j42 profiles excluded too.

## 4. Independent proof certificates and reproduction

[j13verify.py](j13verify.py) reconstructs every proof CNF from recorded partitions; validates partition propriety, exact forbidden-list lengths, graph/case correspondence and full palette permutations, and encodes exact list cardinalities by elementary subset clauses rather than primary PySAT counters. Pinned CaDiCaL1.7.4 gave UNSAT ASCII DRAT on ALL4484 raw/repaired and3908 special list problems. drat-trim independently VERIFIED all8392 proofs. Three direct empty-U signatures skipped with explicit structural proof above. Each replay hash logged, along with proof sizes; actual DRATs reproducible rather than committed (many hundreds MB). Case and partition archives are base64-encoded gzip tar to fit GitHub text connector. From this directory:
    for f in j13_*.tar.gz.b64; do base64 -d "$f" | tar -xz -C /tmp; done
This restores exact case files, primary result directories and proof hashes. Code uses /tmp as documented. Rebuild pinned solver/drat-trim paths as prior certificate notes; PySAT only needed for primary. Reproduce:
    g++ -O3 -std=c++17 j13cases.cpp -o /tmp/j13cases
    g++ -O3 -std=c++17 j13casealt.cpp -o /tmp/j13casealt
    /tmp/j13cases 43 > /tmp/j13cases43.txt
    /tmp/j13cases 42 > /tmp/j13cases42.txt
    /tmp/j13casealt 43 > /tmp/j13alt43.txt
    /tmp/j13casealt 42 > /tmp/j13alt42.txt
    # compare sorted lines; then replay stored partition certificates
    python j13verify.py map
    python j13verify.py raw 0 4484
    python j13verify.py special 0 3911
Primary list discovery is reproducible with j13rawlist.py, j13repairlist.py, j42gen.py, j42rawsolve.py, sharded by start/end args, output directories as in archive. J44 classifiers as section2, copy j13e44_45.unique to /tmp when replaying repair scripts. Replay of each DRAT proof is individually verified; full run takes several minutes with eight workers. The code/proofs have not been externally refereed.

This completes the K7-free order22 graph classification. Universal upper bound still12; K7-containing order22 and genuinely all-order branches remain.