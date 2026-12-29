# Order twenty regular case: four independently checked DRAT proofs

29 December 2026, 01:58 UTC. **Computer-assisted finite exclusion with proof certificates independently replayed.** Completes the remaining case in [ORDER20_REMAINING_REDUCTION.md](ORDER20_REMAINING_REDUCTION.md). Combined with [ORDER20_K7_HALL_MATCHING.md](ORDER20_K7_HALL_MATCHING.md), [ORDER20_76_NO_K7.md](ORDER20_76_NO_K7.md), and [ORDER_15_17_EXCLUSION.md](ORDER_15_17_EXCLUSION.md) / ORDER_18_EXCLUSION / ORDER19_REGULAR_CERTIFICATE, the finite critical-member classification now extends through **order 20**. External referee review is still needed. The universal bound 11 remains open.

## Four exhaustive types

The hand reduction shows any remaining unknown 8-critical graph F of order20 is 8-regular, claw-free, K7-free and has independence number exactly three. Its complement Q has order20, degree11, no K4, no independent 7-set and no triangle plus isolated vertex. Fix triangle T={0,1,2}. Every outside vertex sees one or two T vertices, since Q is co-claw-free and K4-free. Total 3*(11−2)=27 incidences from T over17 other vertices gives seven single-type vertices and ten double-type vertices. For i let A_i consist of vertices seeing only i, B_i seeing the opposite pair. Number of outside neighbours of t_i is nine, so a_i+(10−b_i)=9, i.e. b_i=a_i+1. Every B_i is independent in Q (two adjacent vertices would form K4 with opposite T pair), and B_i with t_i is independent, so b_i≤5 (no independent7), a_i≤4. Every A_i–B_i pair is adjacent in Q or an induced claw in F arises with center in A_i. Up to relabeling T the unordered partitions of 7 with a_i≤4 are exactly 430,421,331,322.

## SAT and verification

[order20regular.py](order20regular.py) extends the order19 discovery program with N=20, degree11, seven A and ten B vertices. Cadical through python-sat found all four cases UNSAT immediately **with zero Gallai cuts or colour cuts**. This is stronger than needing the extra condition that every independent triple deleted gives a critical graph; the simple graph constraints above already suffice.

[verify_order20_regular.py](verify_order20_regular.py) regenerates the base CNF independently with transparent prefix counters for exact degree11. Let s[p,j] mean at least j of first p incident variables true; use the recurrence z iff a OR (b AND x) (four ordinary clauses), set s[p,0] true, s[0,j>0] false, require s[19,11] true and s[19,12] false. It enumerates the four possible size partitions independently as a set, verifies any listed Gallai cuts (none used), and builds all K4 / independent7 / co-claw exclusions. No reliance on the discovery solver or external cardinality encoding. [order20_gallai_cuts.json](order20_gallai_cuts.json) explicitly contains empty lists.

All four independently regenerated CNFs returned UNSAT in CaDiCaL rel-1.7.4 and every DRAT proof was accepted by drat-trim. Counts:

| type | variables | clauses | added cuts | result |
|---|---:|---:|---:|---|
| 322 | 5390 | 120755 | 0 | UNSAT / VERIFIED |
| 331 | 5390 | 120758 | 0 | UNSAT / VERIFIED |
| 421 | 5390 | 120761 | 0 | UNSAT / VERIFIED |
| 430 | 5390 | 120767 | 0 | UNSAT / VERIFIED |

Proof/CNF hashes and verification output: [order20_regular_replay.txt](order20_regular_replay.txt). Large DRAT files need not be stored because they regenerate in seconds from source and empty cut lists; source versions as in ORDER19_REGULAR_CERTIFICATE.

Replay:

    python verify_order20_regular.py order20_gallai_cuts.json /tmp/regular20cert
    cd /tmp/regular20cert
    for t in 322 331 421 430; do
      cadical --no-binary "$t.cnf" "$t.drat" > "$t.solve.log"
      test "$?" = 20 || exit 1
      drat-trim "$t.cnf" "$t.drat" > "$t.check.log"
      grep VERIFIED "$t.check.log" || exit 1
    done

Use no set -e around the solver unless handling exit20.

## Implications

We now have the finite theorem: every vertex-8-critical graph of maximum degree at most eight on at most 20 vertices is K8 or Catlin C5[K3]. The order20 proof does not depend on full order20 large Q enumeration: the K7-containing case is excluded by the independent matching/Hall hand argument (plus checked tiny 7-vertex lemma), K7-free irregular case by explicit extensions, regular case by the four checked SAT certificates. The partial order20 scan was superseded. Under the original repo no-low-K8 and no-low-Catlin results, unknown residual members have order **≥21**. By non-Ore density, at n21 e(F)≥ceil((567−13)/7)=80:

    e(F)−2n≥38,    q(B)≥50,    q(T)≥29.

The singleton-triple overlap bound strengthens again: the coefficient 13n−83 now ≥190 and the two-A witness would require q≥88−(P_A−r_A); at q≤86 the earlier b=0/b=1 arguments still apply (190a+42b≤7(q−22) forces a≤2). The previous threshold q≤84 can be raised to **86**. Carrier min degree≥3 yields q(B)≤4.5|B|, so all carriers up to order11 are excluded analytically (|B|11 gives q≤49). Larger carrier fixed obstruction and large overlap/triple-double alternatives remain, as do χ(H)>4 and full original audit. This is meaningful finite progress but does not reduce the universal bound itself.
