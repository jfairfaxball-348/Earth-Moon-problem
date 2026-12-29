# Order nineteen: excluding the K7-containing case by hereditary generation pruning

29 December 2026, 01:18 UTC. **Finite exhaustive exclusion, independently replayed.** Completes the K7 branch needed in ORDER19_NO_K7_REDUCTION.md. Does not by itself deal with its regular claw-free K7-free case. No biplanarity or BK9 assumption.

For edge- and vertex-8-critical F of order 19 and max degree eight, e(F) lies in 72–76 by non-Ore KY. With a K7, let S be the other 12 vertices and Q its complement. With q=e(Q), e=e(F), c_i number of clique neighbours, D=degree-eight subset of S, we have

    Csum=e−87+q,   c_i=d_Q(i)−4+1_{i∈D},   |D|=e−39−q.

Here 7≤Csum≤14, 0≤c_i≤6, |D|≤12. These constraints give the inclusive generation window 22≤q≤29 and 3≤d_Q≤10. (For lower q the Csum/|D| constraints cannot both hold for any e in 72–76.) Vertices of degree 3 in Q must belong to D, those of degree 10 cannot. The same Gallai/Hall/cross-attachment logic as ORDER_18_EXCLUSION applies; partitions of S into seven nonempty cliques in Q now need five savings and parts of size at most six.

## 1. Uniform Hall shortcut and hereditary generator pruning

Put w_i=min(6,d_Q(i)−3), the upper bound on c_i in any admissible profile. If Q contains **five disjoint edges** with w_u+w_v≤5, and at most one vertex of Q has w_i=6, the five independent pairs and two singleton sets form a seven-part partition that always passes Hall. This is the exact same shortcut as the order-18 one with one more pair. It does not require any degree profile enumeration.

Unpruned target generation is very large (one normal geng residue 0/64 alone produced 138,563,615 graphs and took about 2m26s in the sample). To avoid a prohibitively long complete unpruned scan, use nauty's documented PRUNE feature. geng builds graphs via induced-subgraph extension. At intermediate graph Q0 of order r≤12, set t=12−r, d_i=d_{Q0}(i), and e0=e(Q0).

- Every completion has d_Q(i)≤d_i+t for existing vertices, thus c_i≤W_i=min(6,d_i+t−3). An old vertex can have c_i's upper bound 6 only if d_i+t≥9.
- A new vertex with upper weight six has final degree at least nine. If b new vertices meet that threshold, their incident edges require at least 9b−binom(b,2) added edges (each pair of new high-degree vertices can share at most one edge, and each such edge counted twice). Since e(Q)≤29, this is possible only when e0+9b−binom(b,2)≤29. Adding the maximum feasible b to the count of old possible weight-six vertices is a conservative upper bound on the eventual number of weight-six vertices.
- If this upper bound is at most one, and the partial graph already has five disjoint edges of weight W_u+W_v≤5, then EVERY admissible completion has a Hall-safe partition, using those five pairs and taking both leftover vertices as singletons. Discard the entire branch. (If some W_i<0 there is no admissible extension but the code conservatively does not use that pruning.)
- An independent 8-set in Q0 persists in every completion, implying K8 in F[S]; discard that branch too.

This pruning is hereditary in the required sense: once a partial graph satisfies the test, all of its extensions in the target range are irrelevant. It does not depend on a heuristic isomorphism choice. Primary [hallprune.c](hallprune.c) uses the max-degree/remaining-edge bound and matching search on n=10,11,12; independent [hallprune2.c](hallprune2.c) uses a weaker test at n=11,12 only (no n10 pruning, no K8 prune; that is left to the final checker) and enumerates disjoint edge sets by a separate algorithm.

A complete order-18 control with the primary hook returned exactly the previous 3,694 unresolved profiles, byte-identical after sorting, on all eight residues. For order19 the two hooks have different intermediate and final call counts, as intended, but once the final filters ran, the same unresolved profile list was obtained.

## 2. Remaining finite filters

For each surviving Q, test all e=72,…,76 and all valid subsets D. Require F[S−D] to be a Gallai forest. The Hall capacity search recursively tests possible partitions of Q into seven nonempty clique parts of size up to six (equivalently, seven independent sets on S), with each sum c_i≤6, at most one part of sum six if Csum≥13. These are sufficient conditions as before because every K7 row has one or two neighbours. Test both the primary Tarjan/forced-submask implementation [k7_capacity19.cpp](k7_capacity19.cpp) and an independent articulation-decomposition/all-masks implementation [k7_capacity19_independent.cpp](k7_capacity19_independent.cpp).

For each unresolved profile, enumerate all seven-row multisets of one/two neighbours respecting exact column sums. Then try an exact list-colouring with the clique colours fixed, or reject if a K8 is present. The primary [k7_attach19.cpp](k7_attach19.cpp) enumerates sorted individual rows and checks colouring by vertex search. Independent [k7_attach19_independent.cpp](k7_attach19_independent.cpp) enumerates row multiplicity blocks and checks colour-class cover by DP. Neither uses a heuristic or timeout to exclude a graph.

## 3. Complete replay results

| quantity | primary |
|---|---:|
| n=10 PRUNE calls | 1,136,871 |
| n=10 matched-and-pruned | 194,394 |
| n=11 PRUNE calls | 39,280,254 |
| n=11 matched-and-pruned | 36,807,873 |
| n=12 PRUNE calls | 47,313,660 |
| n=12 matched-and-pruned | 43,800,267 |
| Q graphs sent to final filter | 3,513,393 |
| valid degree profiles | 61,948,202 |
| Gallai rejected | 48,401,657 |
| Hall safe | 13,200,926 |
| unresolved degree profiles | 345,619 |
| Q graphs with unresolved profiles | 100,682 |
| exact row multisets | 954,147 |
| properly 7-coloured | 943,442 |
| containing K8 | 10,705 |
| unresolved row multisets | **0** |

Independent replay passed exactly the same 3,513,393 non-uniform-safe K8-free graphs to the degree-profile stage (and 1,019 K8-in-S graphs, filtered there rather than in the hook), reproduced every profile count and output line, and checked the exact 954,147 row multisets with identical dispositions. Sorted profile lists had SHA-256 f8cced9d7f06325688dbf088c69b38d0819decc1a6e2163707bc6caaa1d311e8. The full profile output is 8.3 MB, omitted from git but deterministically regenerable; per-shard and sorted hashes and all raw counts recorded in [k7_order19_replay.txt](k7_order19_replay.txt). Unresolved lists were empty.

Thus no 8-critical F at order 19 with K7 and max degree≤8 survives the exhaustive generation. This relies on the explained hereditary bounds, nauty's exhaustive generation, and both checked filter implementations; no external peer review yet.

## Replay

Official nauty 2.8.9, archive SHA-256 c97ab42bf48796a86a598bce3e9269047ca2b32c14fc23e07208a244fe52c4ee. After ./configure and make geng, compile the two hooks into geng using the same nauty 32-bit-word configuration as the ordinary geng target (see W1 in makefile):

    gcc -O4 -mpopcnt -march=native -DMAXN=WORDSIZE -DWORDSIZE=32 \
      -DPRUNE=hallprune -DSUMMARY=hallsummary -o geng_hall \
      geng.c hallprune.c gtoolsW.o nautyW1.o nautilW1.o naugraphW1.o schreier.o naurng.o
    gcc -O4 -mpopcnt -march=native -DMAXN=WORDSIZE -DWORDSIZE=32 \
      -DPRUNE=hallprune2 -DSUMMARY=hallsummary2 -o geng_hall2 \
      geng.c hallprune2.c gtoolsW.o nautyW1.o nautilW1.o naugraphW1.o schreier.o naurng.o

Compile C++ files with g++ -O3 -std=c++17. For r=0,…,7 (run each shard in parallel if desired, use pipefail so generator failure is not masked):

    ./geng_hall -q -d3 -D10 12 22:29 r/8 | /tmp/k7_capacity19 > shard-r.txt
    ./geng_hall2 -q -d3 -D10 12 22:29 r/8 | /tmp/k7_capacity19_independent > alt-r.txt
    /tmp/k7_attach19 < shard-r.txt > unresolved-r.txt
    /tmp/k7_attach19_independent < alt-r.txt > alt-unresolved-r.txt

Concatenate each set of shards in order and sort, compare hash above. Each unresolved file empty. Do not compare a restricted individual residue of a pruned generator with ordinary geng as PRUNE may alter the shard distribution; compare whole unions.
