# Order22 fully excluded: unique K7 via local triangle/pair switches

29 Dec 2026, 03:36 UTC. **Finite theorem, independent CNF generation and all30 DRATs verified.** Together with ORDER22_NO_K7_FINAL and ORDER22_TWO_K7_EXCLUSION this completes order22. Every vertex-8-critical graph of maximum degree8 and order<=22 is K8 or Catlin C5[K3], using previous order classifications. Applying to remaining low critical members in Earth-Moon depends on existing no-low-K8 and no-low-Catlin results. No universal upper-bound improvement yet.

## 1. Mathematical reduction

Suppose exactly one K7 C in F22. By ORDER22_K7_MATCHING_PARTIAL and ORDER22_NICE_TRIANGLE (including corrected singleton c2 argument), S=F−C has 15 vertices, Q=complement F[S], and R compatible edge subgraph when C gets seven different colours. R has a triangle T whose deletion leaves a perfect matching (six pairs). Give each v its list of colours not used by C neighbours, forbidden set size c_v<=5 (otherwise overlapping K7), total csum13/14. Each clique colour is forbidden at one or two vertices of S. Every Q degree is 7+c_v or 6+c_v (F degree7/8), and Q has no independent7 (would be another K7).

Label T=0,1,2, pairs (3,4),(5,6),...,(13,14). Pairwise compatibility means each pair has a common available colour and is Q-edge; T Q-triangle with pairwise compatible edges. A group (Q-clique) is good if there is at least one common available colour. Consider a partition of S into one triple and six pairs. If all groups are good, seven distinct colours can be assigned unless two different groups have the SAME singleton common list. Proof by Hall: for any subset of >=3 groups, every colour is available at some group because that colour is forbidden at at most two vertices in S and therefore at most two disjoint groups. Thus union has all seven; for subset of size2 failure only if singleton lists equal.

The original partition is not safely colourable (else F seven-colourable). Hence exactly one of these classes of cases applies:
1. T good; two matched pairs share singleton colour. Relabel them as first two pairs and palette colour0.
2. T good; T and one pair share singleton colour. Relabel pair first and palette colour0.
3. T no common colour: every clique colour forbidden at least once in T, at most twice (row capacity). Each pair of T has some available colour shared, hence among T colours at least one is forbidden by ONLY each of the three individual vertices (private to that forbidden set). Colour-incidence types are the six nonempty proper subsets of T, multiplicities summing7, all three singleton types positive. Each T weight<=5. Up to permuting T vertices and palette colours there are28 types, exactly independently reproduced by two generators. One generator distributes four remaining colours after one of each required singleton; second loops all three forbidden masks, checks pairwise compatibility, no triple-common colour, row capacity, and takes S3 canonical incidence counts. Type lists agree in order.

Thus 30 Boolean cases suffice, without choosing weight-profile order or enumerating all Q graphs.

## 2. Local switch CNF
For each case encode Q edges, forbidden incidences with constraints:
- c(v)<=5, per-colour forbiddances 1..2 and total13..14;
- Q degree minus c in [6,7] via signed literal cardinality;
- no independent7 of Q (all 6435 subsets);
- T edges present, original six pairs good, original case constraint as above.

For each Q group U used in a potential partition, compute its boolean common available-colour indicators and a good indicator exactly, as well as sole-list colour indicators. For any two disjoint groups compute collision indicator iff there is a colour that is the sole common colour of both. For each subset of at most TWO of the six original matching pairs, repartition those vertices plus T into one triple and the corresponding number of pairs, retain all other pairs. Forbid a good partition without collision by clause
    (some group not good) OR (some two groups have same sole colour).
There are 1 original, 6*10 partitions on five vertices, and 15*105 partitions on seven vertices (duplicates harmless), and all are necessary if F not 7-colourable. No longer switches, Gallai cuts or global chromatic solver needed. This is a local necessary-condition refutation, not heuristic SAT search.

[safeSAT.py](safeSAT.py) primary uses PySAT cardinalities, group common-colour indicators independent of Q edges then AND for good, lex ordering of matching pairs/vertices. All30 formulas UNSAT with CaDiCaL195.

[safeSATalt.py](safeSATalt.py) independently regenerates exact same30 T types via mask enumeration, uses NO symmetry-breaking constraints in the verified runs, independent unary prefix cardinality (as earlier certificates), and for each group+colour directly ANDs all Q edges and all vertex-colour availabilities, then OR for good. Sole indicators and collision computed from these exact eligible-colour booleans. Local partitions generated by independent bitmask pairing recursion. All30 independently generated formulas UNSAT with pinned CaDiCaL1.7.4; ASCII DRAT proofs replayed VERIFIED by drat-trim for every one. Thus even weaker no-symmetry formulas impossible. Exact hashes and lengths in safeSAT_proofhashes.txt, type list safeSAT_types.json. Dependencies as prior notes. Replay:
    python safeSAT.py list
    python safeSATalt.py list
    python safeSAT.py CASE 2 # each 0..29, first implementation
    python safeSATalt.py 0 30 0 # independent all cases, last 0=no symmetry
Proof files reproducible; several MB each, not stored in bulk. No external mathematical referee yet.

This contradiction excludes exactly-one-K7 F22. Together with the no-K7 and multiple-K7 proofs, order22 complete.

## 3. Consequences
Remaining unknown low 8-critical members have order>=23 (conditional on prior no-low-K8/Catlin exclusions). Non-Ore KY gives e−2n>=ceil((13n−13)/7) >=41 for n23. Fully-supported colour carrier must have q(B)>=53 and every three-class union q(T)>=30. Previously surviving carrier12 profiles reduced to only E87/E88 order23 on carrier KCOcaOccaQCc (three disjoint K4s); all order22 carriers removed. Singleton-triple q bound improves to <=92 (two fully-supported components require q>=94; preserve witness margin). The universal interval stays 9<=chi2<=12; arbitrary larger critical graphs, larger overlap families and non-four-colourable H remain open.