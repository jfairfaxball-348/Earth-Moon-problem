# Order 20 e=76 K7 search: partial finite computation and scalable pruning

29 December 2026, 01:40 UTC. **Partial only.** The sole surviving carrier-11 profile is order 20, e=76 and requires a K7 by ORDER20_76_NO_K7.md. We have not excluded the full K7-containing case; the universal interval is unchanged.

Fix K7 C, S of size 13, Q=complement F[S]. Let q=e(Q), c_i=number of clique neighbours, D=degree-eight vertices of S, and Csum=sum c_i. Then

    Csum=q−23, c_i=d_Q(i)−5+1_{i∈D}, |D|=42−q.

The clique has one or two outside neighbours per row, so 7≤Csum≤14, giving q=30..37. Initial degree bounds are 4≤d_Q≤11, 0≤c_i≤6. Stronger DISJOINT_K7_SMALL_F.md implies in a critical F20 all K7s are disjoint, so c_i≤5 (else c_i=6 gives another K7 sharing six C vertices; c_i=7 gives K8), and d_Q≤10.

## 1. Uniform Hall pruning on partial graphs

For an induced partial Q0 with r vertices (r≤13), every future Q degree at an existing vertex is at most d_i+(13−r). Thus c_i≤W_i=min(6,d_i+9−r), or cap five using the disjoint-clique lemma. A packing of disjoint cliques in Q0 with total savings sum(|P|−1)=6, leaving all remaining old/new vertices singleton, yields seven independent parts of F[S]. A Hall obstruction in the seven-colour matching to clique C could only be one part with capacity≥7 or two parts with capacity≥6 and Csum≥13. Consequently:
- In the low range q=30..35 (Csum≤12), any such packing with all nonsingleton parts' upper capacities≤6 suffices, even if there are many six-capacity parts.
- In the high range q=36..37, using c_i≤5 from disjoint K7s, any such packing with all nonsingleton capacities≤6 and at most ONE part of capacity six suffices. Singleton capacities are at most five.
- Under either rule, if any partial graph already contains such a packing, EVERY valid completion is 7-colourable. Reject the entire branch in geng's documented PRUNE callback, as in ORDER19_PRUNED_SEARCH.

We test several sufficient packing patterns: six disjoint edges; triangle plus four edges; two triangles plus two edges; three triangles; K4 plus three edges. Savings are six in each. It is not necessary to test all possible packings at the generation stage because any failure to find one leaves the branch for further search. K8-in-S pruning at orders 9/10 checks for an independent eight-set by the elementary vertex-cover recursion. In [hall20prune_audit.c](hall20prune_audit.c), every found packing is explicitly verified (disjoint cliques, capacities, and savings) independently of the match/triangle enumeration before pruning.

## 2. Low range q=30..35 completed (primary)

[hall20prune.c](hall20prune.c), no disjoint-K7 assumption needed. Full gagged generation via all eight geng residues with -d4 -D11 13 30:35. **No Q graph emitted on any residue.** Each potential graph was safely pruned at a partial stage or final stage. Aggregate primary pruning counts at important levels:

    n=10 calls=1,131,447 matched=5,715
    n=11 calls=63,450,304 matched=44,292,432
    n=12 calls=830,186,356 matched=829,866,537
    n=13 calls=7,016,189 matched=7,016,189
    all per-residue Q output files empty

This excludes K7 cases with Csum≤12 at the target order/edge count via hereditary generation plus the hand Hall criterion, subject to the finite program. The audit sample residue 0/1024 reproduced the exact primary counts with no assertion failure. The full packing-witness audit was stopped to redirect compute to the strict range (not a completed replay). More importantly [K7_AT_MOST_ONE_LOW.md](K7_AT_MOST_ONE_LOW.md) gives an independent HAND proof that every K7 in any unknown F of order≤26 has at most one degree-seven vertex. Thus Csum≥13 is now established without the low-range generation, so the incomplete audit is not needed for that exclusion.

## 3. High range q=36..37, partial

Initially used [hall20prune_hi3.c](hall20prune_hi3.c), without the disjoint-K7 assumption. It tests packings of capacity≤6, including some possible six-capacity parts if a two-part obstruction is impossible by lower bounds. Actual c_i≥max(0,d_{Q0}(i)−5) on old vertices; if any two possibly-six parts have lower capacity outside them greater than 2, they cannot both have six because Csum≤14. If two future singleton vertices would both have capacity six they each need final degree at least 10, requiring at least 19 new edges; one future high needs at least 10. These upper/lower bounds suffice to make every successful prune hereditary. The final exact degree profile test [k7_capacity20.cpp](k7_capacity20.cpp) uses the c_i equations, K8 rejection, Gallai blocks and Hall partition search. [k7_attach20.cpp](k7_attach20.cpp) enumerates all remaining row multisets and exact list-colours, or finds K8.

Completed ALL 64 of the specified 1024 generator residues (0,…,63 inclusive), with -d4 -D11 13 36:37 r/1024 and that precise hook. This is only a 1/16 residue prefix, NOT the full range. Aggregates:

    generated final Q graphs     6,580,132
    valid degree profiles      235,806,165
    Gallai excluded             228,461,859
    Hall safe                     7,329,281
    remaining profiles               15,025
    exact row multisets              43,923
    7-coloured                       43,635
    containing K8                       288
    unresolved                            0

Next a better independent structural reduction proved all K7 disjoint, c_i≤5. [hall20prune_disjoint2.c](hall20prune_disjoint2.c) implements the simple second uniform rule (at most one part cap6, singletons cap5) and uses -D10. On sample residue 0/1024 it emits zero graphs in about 12 seconds CPU, far better than previous cap6 generations. A run of residues 0..255 has begun; because this is a DIFFERENT hook and maximum-degree filter, its residue partition is different and cannot be combined with the earlier 64-residue prefix as though they were disjoint. Wait for explicit per-residue completion logs. Remaining high range not solved as of this note.

## 4. Reproduce / continue

Official nauty 2.8.9, build geng and then compile each callback into its own binary. All callbacks here use the same exported names hall20prune and hall20summary. Example:

    gcc -O4 -mpopcnt -march=native -DMAXN=WORDSIZE -DWORDSIZE=32 \
      -DPRUNE=hall20prune -DSUMMARY=hall20summary -o geng_hall20disjoint2 \
      geng.c hall20prune_disjoint2.c gtoolsW.o nautyW1.o nautilW1.o naugraphW1.o schreier.o naurng.o

For each chosen residue r in [0,1023]:

    ./geng_hall20disjoint2 -q -d4 -D10 13 36:37 r/1024 > q-r.txt

If output nonempty, send through capacity/attachment checker (currently c_i≤6 filter overenumerates safely; can tighten c_i≤5 and forced-forbidden masks for maxdegree10 if desired, or leave as is). Save every completed residue and counts/hash. Generator-only zero output is a proof for that residue by hereditary bounds; no timeout or aborted job counts. Continue the same exact hook/degree/range/modulus across hourly wakes. Do not reinterpret an 8-residue run as a 1024-residue partial run.

This is progress on the narrow carrier11 obstruction only. Unknown F20 with more edges, larger members, overlapping F families, non-4-colourable H, and Theorem 16 review remain open.
