# Order nineteen: DRAT-certified regular claw-free case

29 December 2026, 01:18 UTC. **Computer-assisted finite theorem with independently checked UNSAT proofs.** This closes the remaining no-K7 case in ORDER19_NO_K7_REDUCTION.md. Together with the K7-containing exclusion in ORDER19_PRUNED_SEARCH.md, this excludes ALL order-19 vertex-8-critical max-degree-eight graphs, conditional only on the hand reductions and finite checks here (no BK9 or biplanarity needed). Thus the unknown member has order at least **20**, subject to the repository's separate no-low-K8 and no-low-Catlin results. This does NOT prove the universal Earth–Moon bound of 11.

## 1. Clear SAT scope and constraints

From ORDER19_NO_K7_REDUCTION, a remaining F without K7 is 8-regular on 19 vertices, has independence number exactly 3, is claw-free, and deleting any independent triple T leaves a spanning 7-critical graph on 16 vertices (52 edges). Let Q be its complement. Q is 10-regular, has no K4 or independent 7-set, and no induced triangle plus isolated vertex.

Choose any triangle T=(0,1,2) in Q, necessarily exists. Every other vertex has one or two neighbours in T. Exactly eight have one, eight have two, by total external degree 3*(10−2)=24. Let A_i consist of those seeing just t_i, B_i those seeing the other two. Since t_i has eight external neighbours, |A_i|+8−|B_i|=8, so |A_i|=|B_i|=a_i. Each B_i is independent in Q because an edge in B_i would complete K4 with the two T neighbours. Also t_i is nonadjacent to B_i, so a_i≤5 (else independent set of size seven in Q). All A_i–B_i edges are present in Q: a missing edge xy, x in A_i, y in B_i, would form a claw in F centered at x with leaves the two opposite T vertices and y. Relabel T and the vertices within types; it suffices to test all unordered triples of nonnegative a_i≤5 summing to eight. These are exactly 332, 422, 431, 440, 521, 530 (digits denote type sizes).

SAT variables are precisely the 171 possible Q edges, plus explicit auxiliary degree-counter variables. Base constraints:

- Fix the chosen triangle and all six types, including B_i independent and complete opposite-type A_i–B_i adjacency.
- Exactly ten Q neighbours per vertex.
- No K4 in Q; no triangle with isolated fourth vertex; no independent set of size seven in Q.
- Additional justified Gallai constraints below.

No colouring or regular-graph conjecture is assumed in the CNF; it is a relaxation of the necessary conditions of the residual case.

## 2. Derive and independently verify small Gallai cuts

For EVERY triangle T' of Q, Q vertices that see precisely one member of T' have degree six in F−T'. That graph is 7-critical by the hand reduction; its degree-six induced subgraph must be a Gallai forest (blocks cliques or odd cycles). Hence every induced subgraph of that low-degree set is also a Gallai forest.

Exploratory [order19regular.py](order19regular.py) used incremental CaDiCaL through python-sat. For a SAT assignment, find a triangle T' with a non-Gallai low-degree subgraph, greedily reduce the witness to an induced minimal non-Gallai set S, and forbid the exact local pattern: all three triangle edges, adjacency of every S vertex to exactly one triangle member, and the induced edges/nonedges within S. This produces a single necessary Boolean clause. It does not assume F is itself claw-free beyond the already imposed base clauses, and the criticality argument justifies every cut. If an assignment passed all these checks it could be tested for colourability, but in fact **none did**. All cuts are Gallai cuts, no colouring cuts were used.

The six final cut lists are saved in [order19_gallai_cuts.json](order19_gallai_cuts.json). [verify_order19_regular.py](verify_order19_regular.py) is a separate verifier/generator using only Python standard library. It independently parses every cut, checks exact triangle/type/induced-pattern literals, then verifies the forbidden graph on S using Tarjan biconnected blocks (rather than the exploratory articulation-deletion algorithm). Every witness has four vertices, and every clause was verified. The verifier also checks that the six type partitions are exhaustive. It regenerates the base CNF using a different, transparent exact-degree encoding: Boolean prefix counters s[p,j] ("at least j of first p incident edges"), with recurrence z iff a OR (b AND x), four elementary Boolean clauses per recurrence, and units fixing count ten. No reliance on the exploratory python-sat cardinality encoder.

## 3. UNSAT proof check

Ran CaDiCaL 1.7.4 on each independently regenerated CNF with textual DRAT proofs, then separately verified every proof with drat-trim. Results:

| type | checked Gallai cuts | variables | clauses | result |
|---|---:|---:|---:|---|
| 332 | 153 | 4503 | 85657 | UNSAT / VERIFIED |
| 422 | 242 | 4503 | 85749 | UNSAT / VERIFIED |
| 431 | 138 | 4503 | 85648 | UNSAT / VERIFIED |
| 440 | 254 | 4503 | 85773 | UNSAT / VERIFIED |
| 521 | 19 | 4503 | 85535 | UNSAT / VERIFIED |
| 530 | 63 | 4503 | 85585 | UNSAT / VERIFIED |

Total 869 independently verified Gallai clauses. All six DRAT replays returned s VERIFIED, about 1.4–4.3 seconds each. Thus the regular claw-free case is impossible. This is a genuine finite certified exclusion, with separate hand justification of the encoding and cuts. No external referee yet.

Replay, with CaDiCaL rel-1.7.4 and drat-trim:

    python verify_order19_regular.py order19_gallai_cuts.json /tmp/regularcert
    cd /tmp/regularcert
    for t in 332 422 431 440 521 530; do
      cadical --no-binary "$t.cnf" "$t.drat" > "$t.solve.log"
      test "$?" = 20 || exit 1
      drat-trim "$t.cnf" "$t.drat" > "$t.check.log"
      grep VERIFIED "$t.check.log" || exit 1
    done

Do not use "set -e" around the solver without handling return code 20 (UNSAT). The original six CNF and proof hashes, verification status and source archive hashes are recorded in [order19_regular_replay.txt](order19_regular_replay.txt). Large proof logs are reproducible in seconds from the saved clauses and code; not checked into git to avoid bloating the repository. Cadical source archive rel-1.7.4 SHA-256 866c8a1332ff1ad5dc7ad403bdef3164420f3f947816b5c9509aad1d18ada7a1. drat-trim master archive used SHA-256 334099b54c2ac9c5a38a6509c705b4fca1f98ebfcba99c2f49366281a16d6186; compiled with gcc -D_GNU_SOURCE -O2 drat-trim.c -o drat-trim. These versions are noted for replay; any sound DRAT checker is suitable.

## 4. Full finite theorem and consequence

Combine ORDER_15_17_EXCLUSION, ORDER_18_EXCLUSION, ORDER19_NO_K7_REDUCTION (hand reduction and independent J13 enumeration), ORDER19_PRUNED_SEARCH (both hereditary Hall searches and both exact list-colouring replays), and the six verified regular-case unsatisfiability proofs. We obtain:

> A vertex-8-critical graph of maximum degree at most eight and order at most 19 is K8 or Catlin C5[K3].

This raises the minimum order of any *unknown* 8-critical residual member from 19 to **20** upon invoking the previously existing no-low-K8 and Catlin exclusions. It gives stronger quantitative necessities in the high-carrier and singleton-triple routes:
- e(F)−2n≥36 by non-Ore density at n≥20.
- A fixed fully supported obstruction has q(B)≥48 and q(T)≥28 for the union T of any three high carrier colour classes.
- In the singleton-triple overlap proof replace its 164 coefficient by 177: 177a+42b≤7(q−22); two fully supported type-A witnesses require q≥84−(P_A−r_A). At q≤82, a≤2, and previous b=0/b=1 arguments exclude two A witnesses. This raises threshold **78→82**.
- All carriers of order≤10 are excluded by min degree three. For order eleven min degree implies q(B)≤49, forcing e(B)=17 or 18 at q(B)≥48 and n=20. An additional exact two-implementation carrier check (see companion note) leaves one saturated support graph/degree profile, not yet eliminated.

The unrestricted order-20+ residual member, large overlap alternative, large carriers, high graph of chromatic number >4 and complete original Theorem 16 audit remain open. The universal interval stays **9≤χ₂≤12**.

Sources: Gallai low-degree forest and join decomposition, Kostochka–Yancey critical density and Ore theorem, existing repo upper-bound reductions. No external novelty claim. These proofs were developed solely toward the upper bound.
