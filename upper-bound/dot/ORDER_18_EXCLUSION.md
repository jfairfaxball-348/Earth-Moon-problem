# Excluding order eighteen for the unknown 8-critical member

29 December 2026, 01:03 UTC. **Restricted finite theorem, elementary reductions plus independent exhaustive replays; no external referee yet.** Extends [ORDER_15_17_EXCLUSION.md](ORDER_15_17_EXCLUSION.md) by one full order, all edge counts. No biplanarity or BK9 used in the graph theorem. This is not a proof of the general Earth–Moon upper bound.

## Theorem

Every vertex-8-critical graph of maximum degree at most eight on at most 18 vertices is K8 or Catlin's graph C5[K3]. Thus, subject to the repository's no-low-K8 and Catlin exclusions, an unknown residual critical member F has order at least **19**.

As before take an edge-minimal 8-chromatic spanning subgraph; it is vertex-critical because the original F is, and has maximum degree at most eight. If its order is 18 it cannot be a nontrivial 8-Ore graph (last composition forces degree≥10). The non-Ore Kostochka–Yancey bound gives 68≤e(F)≤72. Rename this spanning subgraph F.

## 1. Hand reduction: F contains a K7

Suppose not. Since deleting a vertex permits a 7-colouring, F has an independent triple T. Let J be an edge- and vertex-7-critical subgraph of F−T, so |J|≤15.

### J has 15 vertices

J is not 7-Ore (order 15 is not 1 mod 6); KY Theorem 6 yields e(J)≥ceil((40*15−16)/12)=49. The exterior T is independent with at least 21 edges to J. Thus e(F)≥70. For e=68 or 69 this is impossible for any independent triple.

For e=70 or 71, choose T more carefully *before* finding J. There are respectively 14 or 16 degree-eight vertices and four or two degree-seven vertices in F. Take a degree-seven vertex v. It has at least seven non-neighbours among degree-eight vertices, and since F has no K7 these cannot form a clique. Choose two nonadjacent degree-eight non-neighbours x,y and set T={v,x,y}. Then there are at least 23 edges from T to J if |J|=15. For e=72 every vertex has degree eight, so any independent triple has 24 incident edges. But the available degree slack of J is at most 8*15−2*49=22. Contradiction in all cases.

### J has 14 vertices

The exterior has four vertices containing independent T, hence at most three internal edges and at least 28−6=22 edges to J. As in the preceding order theorem, J is not 7-Ore and e(J)≥46. Available degree slack is at most 112−92=20. Impossible.

### J has 13 vertices

The exterior has five vertices containing T, hence at most seven internal edges (six between T and the other two vertices, and the one edge between those two). It sends at least 35−14=21 edges to J. KY gives e(J)≥41, and degree slack≤104−2e(J) forces e(J)=41. Equality in KY makes J a 7-Ore graph of order 13, the Ore composition of two K7. Its split must be balanced 3+3 so that the two endpoints of the deleted edge both have degree eight in J. No extra edges are possible in F[J], since they would reduce slack from 22 to at most 20.

At least 21 and at most 22 cross edges together with exterior min degree seven force exactly seven internal exterior edges: six T-to-other-two edges plus their own edge, so the exterior is K2∨I3. Colour J with seven colours so that both saturated split endpoints use colour p (the K6 from the split side takes the other six colours, and the five vertices from the deleted-edge side take any five of those). Colour all of T with p. The other two exterior vertices each have four neighbours within the exterior and hence at most four within J; among the six non-p colours each has at least two available, so give them distinct choices. This 7-colours F, contradiction.

### J has at most 12 vertices

As in ORDER_15_17_EXCLUSION.md, Gallai join decomposition and max degree eight imply J=K4∨C5 when F has no K7. F induces this graph (any chord of its C5 creates a K7). Its four apex vertices each have degree eight within J, hence no exterior neighbours.

The exterior R has nine vertices. If R is 6-colourable, use the earlier extension: two nonadjacent cycle vertices receive an unused seventh colour; the remaining edge+isolated vertex receive two distinct old colours, common for the isolate and one endpoint, since each has at most two outside neighbours and hence ≥4 of the old six colours available. Colour the four apexes with the complementary four colours. If R is not 6-colourable, it has an edge- and vertex-7-critical subgraph J' of order at most nine. As above J'=K4∨C5, necessarily spanning R, and no cycle chord is possible. Both sets of four apexes are saturated with degree eight within their respective nine-vertex subgraphs. Colour the two C5 cycles using **disjoint** triples of colours among seven; for each apex K4 use its own complementary four colours. All cross edges are between the two cycles (no apex has any exterior neighbour), so this 7-colours F regardless of their arrangement. Contradiction.

Thus F contains K7. This extends the hand reduction to every edge count at order 18.

## 2. Exact check with K7; fast uniform Hall filter

Fix a K7; let S be the other 11 vertices and Q the complement of F[S]. Let q=e(Q), e=e(F), c_i number of K7 neighbours of i∈S, Csum=sum c_i and D the degree-eight set in S. The same equations from the previous theorem give

    Csum=e−76+q,
    c_i=d_Q(i)−3+1_{i∈D},
    |D|=e−43−q.

Every clique vertex has exactly one or two neighbours in S, so 7≤Csum≤14. Each c_i lies between zero and six (seven would create K8). Across e=68,…,72, these imply 11≤q≤22, 2≤d_Q≤9 as a safe inclusive generation range. If d_Q=2 then i∈D forced; if d_Q=9 then i∉D forced. All remaining possible D are tested after the uniform filters.

A new shortcut excludes almost all Q graphs before enumerating degree profiles. Put w_i=min(6,d_Q(i)−2), an upper bound on c_i for every valid profile. If at most one vertex has w_i=6 and Q contains four disjoint edges uv with w_u+w_v≤5, use the corresponding four independent pairs and the three remaining singleton vertices as the seven colour classes on S. Every class has incident capacity w≤6, with at most one class at six. As previously proved, a Hall obstruction would need either one class with ≥7 incidences or two with ≥6 each (and Csum≥13 because six rows need two cells and the seventh row needs one). Neither can occur, regardless of particular clique attachments. So any graph passing this uniform matching test is safely 7-colourable whenever a valid profile exists.

For graphs failing the shortcut, exclude K8 in S (equivalently Q has a vertex cover of size≤3); then enumerate all valid D. Require Gallai forest on the low-vertex subgraph of S. Apply the same Hall capacity filter to partitions of S into seven nonempty cliques in Q. Since there are four savings, no clique part can have size >5. Memoized exact recursive clique cover tests all possibilities; the Hall capacity criterion is the same as above with actual c_i and Csum. Retain unresolved degree profiles.

Finally enumerate all sorted seven-row multisets of one/two S neighbors respecting column counts, and check each by exact list-colouring S with the seven clique colours fixed; if not 7-colourable check for a K8. Sorting rows only quotients K7 label permutations. No uncoloured row multiset without K8 survived.

### Counts

Using all eight disjoint geng residue classes:

    Q graphs generated                 52,350,771
    Uniform Hall-safe Q graphs          52,283,081
    K8-in-S Q graphs after shortcut            196
    Valid degree profiles after graph filters 2,069,045
      Gallai rejected                    1,446,884
      Hall safe                            618,467
      Remaining profiles                     3,694
      (on 1,083 Q graphs)
    Exact row multisets                     10,222
      7-coloured                             9,986
      K8 present                               236
      Unresolved                                 0

Thus every possible edge-critical F with K7 is excluded.

## 3. Independent replay

Primary code [k7_capacity18.cpp](k7_capacity18.cpp) uses minimum-degree-vertex branching for uniform matching, Tarjan blocks, and recursive clique cover. Independent [k7_capacity18_independent.cpp](k7_capacity18_independent.cpp) enumerates disjoint edge sets in lexicographic order for uniform matching, explicitly searches independent 8-sets rather than small vertex covers, decomposes Gallai blocks by articulation deletion, then uses a separate recursive clique-cover checker. It enumerates all D masks rather than forced/forbidden submasks. Independently replayed all eight generator residues: identical per-shard counts and same 3,694 profile lines after sorting (diff returned zero). Both use the same nauty 2.8.9 generator but distinct filter implementations.

Primary [k7_attach18.cpp](k7_attach18.cpp) does exhaustive vertex-level list-colouring. Independent [k7_attachment_independent_all.py](k7_attachment_independent_all.py) enumerates row multiplicities and searches over independent colour-class covers instead. In the replay it has zero unresolved profiles; details in the replay log. Both have the same exhaustive row multiset count, 10,222.

## 4. Reproduce

Build official nauty 2.8.9 geng (archive https://pallini.di.uniroma1.it/nauty2_8_9.tar.gz, SHA-256 c97ab42bf48796a86a598bce3e9269047ca2b32c14fc23e07208a244fe52c4ee). Compile C++ with g++ -std=c++17 -O3. Run full ranges:

    ./geng -q -d2 -D9 11 11:22 | /tmp/k7_capacity18 > profiles.txt
    ./geng -q -d2 -D9 11 11:22 | /tmp/k7_capacity18_independent > profiles_alt.txt
    diff <(sort profiles.txt) <(sort profiles_alt.txt)
    /tmp/k7_attach18 < profiles.txt > unresolved.txt
    python k7_attachment_independent_all.py < profiles.txt

For speed we ran residue r/8 for r=0,…,7 in parallel and concatenated outputs in residue order. That is why line order of stored [k7_capacity18_survivors.txt](k7_capacity18_survivors.txt) may differ from unsharded replay. Sorted SHA-256 is a6f32e73a6211238c71c88f39f05026052cbac04628c65d69445ff728c9a1545. Generator count was separately reproduced by geng -u. Exact raw subset profile counts and replay log are saved in [k7_order18_replay.txt](k7_order18_replay.txt). This computer-assisted theorem has not been independently refereed.

## 5. Consequences for the Earth–Moon route

Together with ORDER_15_17_EXCLUSION and Theorem 16 / Catlin exclusion, unknown F now has n≥19. Non-Ore density e(F)≥ceil((27n−13)/7) consequently gives

    e(F)−2n≥34,     q(B)≥46,     q(T)≥27

for any fixed fully-supported obstruction, where B is its colour carrier and T the union of any three colour classes of the carrier. Since B has minimum degree≥3, q(B)≤(9/2)|B|≤45 for |B|≤10. Thus the fixed obstruction is analytically impossible for carrier order at most 10 without its previous finite carrier enumeration.

In the singleton-triple overlap theorem use 164a+42b≤7(q−22), and for the two-type-A case q≥80−(P_A−r_A). At q≤78 the former bound forces a≤2; the earlier b=0 and b=1 arguments imply contradiction. Therefore the threshold increases **74→78**. Other conditions unchanged (Theorem 16, Catlin exclusion and the overlap hypotheses); it still leaves double-triple and ≥6 pair overlaps or the fixed obstruction for larger carriers. It is not a general proof.

Next: the order-19 no-K7 case has a potentially useful reduction when α(F)≥4: choose independent four-set, exclude J of orders 15/14/13 by available degree slack, and use separate C5 palettes if the exterior contains another K4∨C5. The more difficult α=3 cases and enormous larger K7 generation need further strategy. Continue on overlap and high-graph routes as well; these finite-order results alone cannot prove an all-order bound.

Sources: Gallai critical graph decomposition and least-degree blocks, Kostochka–Yancey Theorem 6 [arXiv:1408.0846](https://arxiv.org/abs/1408.0846), Graf–Haxell for the separate overlap theorem, existing repository exclusions. No global novelty claim.
