# Folding, light palettes, and the heavy C5 exclusion

**9 December 2026. Agent 2.** New hand-proved star-contraction reduction and degree charges; independently replayed finite proof excluding whole heavy C5 low components. No universal bound improvement, external novelty or peer-review claim.

Start from the same minimum-order non-11-colourable biplanar G, edge-minimal on that order, as [previous note](DEFICIT_AND_SIMULTANEOUS_FOLDING.md). Fix any edge-disjoint planar layers P,Q; all quotient reductions use global minimum order. At start main was 84f7c4dd869b696fddb30026ba1152b369ba28f4; reviewed Agent 4's COFACIAL_SATURATION, SEPARATOR_REDUCTION and INDEPENDENT_SETS_AND_INTERFACE_GLUING. At commit time Agent 1's independent low-twin work had landed (832f0f3e38f3852f37908a5e1d6141cb544e02e2); no changes to its work. Standard dependencies: K9 nonbiplanarity; Gallai low forest; Kostochka–Stiebitz 1998 Theorem 1.3 (doi:10.1016/S0012-365X(98)00100-9), already archived in S005/S007. The elementary extension arguments used below are supplied directly, so no unverified new external theorem is needed.

## 1. Light clique palette separation by simultaneous star contraction

Let T be a clique of r>=2 low (degree-11) vertices, B_x=N_G(x)-T for x in T, b=12-r and B=union B_x. Given any proper 11-colouring of G-T, the available lists at T have size at least r-1. Hall's theorem gives distinct colours unless every list is the same set of size r-1: a proper subset of T has size at most r-1, hence its union of lists is large enough, and Hall fails only on all r vertices. Thus in EVERY exterior colouring all B_x are rainbow with the same b-element palette.

For each a in B and each page i, let R_i(a) be the union of the exterior neighbourhoods of those components of G_i[T] having an edge to a. Define R(a)=R_1(a) union R_2(a), discarding a itself. In page i contract each of the selected connected components into a along a spanning tree and one incident edge, delete the other vertices of T, and suppress loops/parallel edges. This gives a planar page on V-T containing the original page exterior plus edges from a to R_i(a). Across both pages suppress duplicated edges, and retain one owner. The resulting smaller biplanar graph contains G-T plus the entire star aR(a), with no exterior vertices identified. A colouring exists by global minimality.

If a is adjacent to some x in T but not to y in T and B_y is contained in N_G(a) union R(a), the colour of a occurs in B_x but not B_y in this smaller graph's colouring. Hall extends through T, contradiction. Therefore EVERY partial boundary vertex a and EVERY non-neighbour y of a in T have some witness b' in B_y with ab' absent in G and no a--b' path through T on either page. This is an inequality-forcing counterpart to the equality-folding lemma, not a fixed-colouring Kempe move.

If both P[T] and Q[T] are connected, any mixed boundary a (has a core edge on both pages) reaches all other B via R(a). Thus such a vertex must be universal to T. Two mixed vertices then share a core neighbour, and have paths on both pages; equality folding forces them adjacent. Consequently the mixed set is a clique and has at most 8-r vertices (T joined to it would otherwise contain K9). All partial boundary vertices attach exclusively on one page. A pure partial vertex on page 1 must have a nonadjacent opposite-pure witness in B_y at every y it misses; the symmetric assertion holds for page 2. A core vertex with no opposite-pure exterior neighbour is therefore adjacent to every pure boundary vertex on the first page. These conclusions concern actual adjacency, not just palette equality, and apply to light cliques as well as heavy ones. No assertion of both-page connectedness for all Gallai cliques.

## 2. Charge on partial attachments (all critical graphs, no geometry needed)

Use the same exterior colouring and common palette S of size b. For any a in B, recolouring a to any other colour of S would repeat that colour in at least one B_x if proper. Thus a must have a neighbour of every other S-colour in G-T. If a is partial, recolouring it to any colour outside S would change a palette at a core neighbour but leave the palette unchanged at a non-neighbour. Therefore all ten colours other than a's own occur among its exterior neighbours. Writing t_a=|N(a) intersect T|, we have

    d_G(a) >= 10+t_a.

In particular a degree-12 partial boundary vertex touches at most two core vertices, and a degree-11 partial vertex at most one. This works even when P[T] or Q[T] is disconnected. For disjoint selected clique cores and high supports, write t_{av} for the attachment size of a high vertex a to core v at which it is partial. The sum of all attachment sizes at a is <=q_a+12, where q_a=d(a)-12. Every positive t_{av}-2 is <=q_a. If q_a=0 the positive parts vanish. If q_a=1, each positive part comes from t=3 and there are at most floor(13/3)=4 such occurrences. If q_a>=2, the ratio (t-2)/t for positive terms is <=q_a/(q_a+2); hence their sum is <=q_a(q_a+12)/(q_a+2)<=4q_a. Summing gives the genuine overlap-safe separate bound

    4Q >= sum over selected partial high attachments of max(0,t-2).

This does not require disjoint boundary sets. Do not add it to another Q lower bound without checking joint charges.

For universal boundary U subset B of size u, for each colour c outside S let F_c be the set of vertices of U with no exterior neighbour coloured c. F_c must be a clique (two nonadjacent free vertices could be recoloured c simultaneously, repeating a boundary colour and extending T). Write omega=clique number of G[U], zero if empty. Thus for each of r-1 unused colours at least u-omega universal vertices are blocked. Counting distinct colour-neighbour incidences per vertex, not summing the same degree over all colours without justification, yields

    sum_U (d(a)-12) >= (r-1)(u-omega)-u.

For a true-twin r-clique U=B with b=12-r, omega<=8-r=b-4 by K9 exclusion. Hence sum_B(d-12)>=5r-16. In particular a whole heavy K4 has Q on its high support at least 4; a heavy K5 endblock (r=4 noncut core, B includes its unique low cut vertex z) has Q on its seven high neighbours at least 5 because d(z)-12=-1. These survive the preceding true-twin r>=5 exclusion. For any low cut vertex in U, d(z)=11 forces it to be free for every unused colour; F_c must then be a clique containing z, giving a potentially stronger omega_z restriction.

## 3. Surviving heavy odd blocks: local excess

Here C denotes an entire low component, and T the noncut vertices of an endblock C5 (r=4) or the entire C5 component (r=5). All vertices of T have the same actual high-neighbour set A of size 9, by the heavy hypothesis. Start from an 11-colouring of G-C. The nine colours on A must be distinct; a repeated colour at a low vertex supplies one extra available colour, and greedy spanning-tree reinsertion of connected C from the leaves towards that vertex extends the colouring. Equivalently this is the elementary proof of the repetition clause in the archived Kostochka–Stiebitz extension theorem. The same argument allows recolouring an a in A to any other colour of the 9-palette if that colour is absent among its exterior neighbours. It also allows two nonadjacent vertices of A to take a common unused colour whenever neither is blocked in G-C.

Therefore each a has at least eight neighbours in G-C of the other palette colours. For each of the two unused colours, the free set in A must be a clique. Its size is at most six, since A is joined to an actual edge of T and K9 is excluded. At least three vertices are blocked per unused colour. Every a has r further neighbours in T. It follows

    heavy C5 endblock: all a have d>=12, sum_A q>=6;
    whole heavy C5: all a have d>=13, sum_A q>=15.

No optional edges from the low cut vertex to A are needed.

For a disjoint selection of these cores, each high vertex a incident to e endblock cores and w whole cores pays 4e+5w actual distinct edges, so 4e+5w<=q+12. Let f_e(q)=min(q,6)/6. Let f_w(0)=0 and f_w(q)=1/2+min(q-1,6)/4 for q>=1. Every selected endblock receives at least 1 total f_e charge, every whole component at least 9/2+6/4=6 total f_w charge (truncate q-1 using its nonnegative sum >=6). For q>=8, both charges per incident core edge are at most 2/5, and (2/5)(q+12)<=q. For q=0..7, the maximum of e*f_e+w*f_w over integer nonnegative e,w with 4e+5w<=q+12 is respectively 0,1,11/6,3,15/4,9/2,11/2,7 (enumerate e=0..floor((q+12)/4), taking w maximal since charges are nonnegative). Each is <=q. Thus, with t_e,t_w the counts of selected disjoint cores,

    Q >= t_e+6t_w.

For endblocks alone one can do better: f_e(q)=min(q,6)/4 pays at least 3/2 per endblock and floor((q+12)/4)*min(q,6)/4<=q (check q<=8, q>=9 follows from 3(q+12)/8<=q). Hence Q>=3t_e/2. The whole C5 term is now vacuous in a globally minimum-order counterexample by the exclusion below, but valid as a purely criticality-based necessary condition without using global minimality.

## 4. Whole heavy C5 exclusion: finite proof and all-order transfer

**Theorem.** A globally minimum-order non-11-colourable biplanar graph cannot contain five degree-11 vertices inducing a C5 and all having the same nine exterior neighbours A. This covers whole heavy C5 low components; not heavy C5 endblocks with a cut vertex.

Proof of finite reduction. Label the cycle 0..4, in cyclic order, and A=5..13. Retain the five cycle edges and all45 core-boundary edges. Their page ownership is inherited from a hypothetical counterexample; delete all edges within A provisionally. For each page, the components of the restricted core induce support sets of boundary vertices incident to them. Two vertices of A that share at least one support set on EACH page admit two paths through the connected low patch C5, possibly different paths. They share a core neighbour. If nonadjacent in G, simultaneous folding (previous note) gives a smaller biplanar quotient whose 11-colouring extends G. Hence they must be adjacent. Let F be the set of all those forced pairs. Restore exactly the edges F, with their actual page ownership. This 14-vertex graph has 50+|F| edges and must itself be biplanar. In particular |F|<=72-50=22. Optional A--A edges are omitted, so nonexistence of the smaller required graph is sufficient; no assumption that A is independent in G.

The complete finite search considers four page masks m=0,1,3,5 on the five cycle edges i--(i+1 mod5). Bit 1 denotes page 0. Every mask is equivalent to one of these: swap pages to put at most two edges in page 0, and rotate or reflect the cycle. Zero and one edge have one orbit each; two edges are adjacent or nonadjacent. Each boundary vertex has a 5-bit mask indicating the ownership of its five core edges; the other page takes the complement. Since all nine boundary vertices can be relabelled freely in the local requirement, enumerate nondecreasing nine-tuples of masks 0..31 (repeated masks allowed). There is no assumption of symmetric embeddings, only a graph relabelling.

Mathematical prunes:
* Forced-pair count <=22; adding another boundary vertex cannot remove forced pairs already counted, since the core component sets do not change.
* For each page and each subset X of core vertices with |X|>=3, retain only edges from X to boundary vertices with at least three neighbours in X. For each retained boundary vertex v write d_X(v) for its page degree into X. Bipartite planar Euler gives sum_v(d_X(v)-2)<=2|X|-4. Empty subsets and subsets of size<=2 have zero positive cost. This is a hereditary necessary condition and costs are nonnegative.
* The generator also checks the redundant K3,3 triple-common-neighbour constraint: a core vertex has at most two core neighbours, and three boundary vertices with a common triple violate the |X|=3 preceding bound. The independently written coverage verifier does not use this extra prune.

For each surviving mask tuple, test the two base pages (cycle and core-boundary edges only). If a base page is nonplanar, a nonplanar subprofile suffices, with optional isolated vertices omitted. Otherwise enumerate every possible assignment of the required F edges to the two pages. A branch may be pruned only when its augmented page contains a verified nonplanar subgraph; a further edge cannot repair it. No surviving split exists.

### Replay and actual results

The [generate.cpp](heavy-c5/generate.cpp) program uses Boost Boyer–Myrvold planarity, emitting a textual proof package with rows O (m, page, sorted subprofile masks) and B (m, sorted nine-tuple) for the remaining planar bases. Output has 4,740 lines, 94,581 bytes, SHA256 fc4e96790498ac9826b6a4f44edc00a7c0b62af37d0cb305ad56d12288452294. It is deterministic for the tested toolchain; the independently replayable proof does not require a matching hash from other toolchains provided verification passes. Regenerate locally, no heavy GHA required. The tested source hashes (UTF-8 LF) are generate.cpp ab0404fbc0efebbdcc4ef96988c50621db7a0952f7ce43c50d34df2df5ff5b60, verify_coverage.cpp 8ee4ab3e8c111bfb493bbf1b11aede0293b6f21cbc93642dcd30227e60155159, verify_graphs.py b80a2f272c0906c998c99c2eb23e207c30751343bb3d8e15f9d9b6e5b00a4516.

From the heavy-c5 directory, with g++/Boost headers and Python/NetworkX:
    g++ -O3 -std=c++17 generate.cpp -o generate
    ./generate > certificate.txt
    g++ -O3 -std=c++17 verify_coverage.cpp -o verify_coverage
    ./verify_coverage certificate.txt
    python verify_graphs.py certificate.txt

Run without -DNDEBUG or Python -O (assertions are proof checks). NetworkX 3.6.1 and GCC 14.2.0 were used. Graph checker uses four local worker processes (can change to one). All three commands were executed successfully, including the two independent verifiers, before this commit. The coverage verifier uses grouped multiplicities instead of the generator's one-mask-at-a-time recursion, disjoint-set components rather than expanding adjacency masks, and no planarity library. It checks each numerically admissible multiset is either covered by a listed nonplanar subprofile (multiset inclusion) or a listed B row; all B rows are consumed. The separate graph verifier uses NetworkX LR planarity, independently recomputes F using explicit connected components, and validates every rejected graph's returned Kuratowski subgraph by verifying edge containment and suppressing degree-two vertices to obtain K5 or K3,3. This applies both to the 3,583 O rows and every rejected edge-assignment branch on B rows. The proof does not rely on Boost's negative decisions alone or an unchecked solver result. Positive planarity rotations are checked by check_structure.

| m | Numerical profiles | Covered by O | O certificates | B rows | Assignment branch nodes | Nonplanar children | Surviving splits |
|---|---:|---:|---:|---:|---:|---:|---:|
|0|326725|326230|1607|495|1758|2253|0|
|1|113446|113165|818|281|952|1233|0|
|3|43387|43245|424|142|432|574|0|
|5|76137|75898|734|239|945|1184|0|
|Total|559695|558538|3583|1157|4087|5244|0|

Thus the finite proof is exhaustive and independently replayed with explicit nonplanarity witnesses; no order bound on the full G is assumed. The only use of the full graph is that folding a nonadjacent forced pair preserves biplanarity of the exterior quotient and extends through this connected low-degree patch. Combining with S010's K6,9 obstruction to length>=7 heavy odd components now eliminates all whole heavy odd components in a globally minimum-order counterexample.

## 5. Controls, limits, and the next genuine obstacle

For the stored S010 C5-I9 split (validation/S010/local/search/C5-I9.split.json), direct component-support enumeration gives 32 forced pairs, including a seven-vertex clique among A; 82 mandatory edges exceed 72. Its noncritical bare split is valid, but cannot be the induced core allocation of a minimum counterexample. For S010 P4-I9 the same computation through P4 gives all36 boundary pairs, hence 75 mandatory edges exceed 66 on13 vertices even before retaining a low cut.

However this does NOT generalize to every heavy endblock. The following explicit local control retains the full C5 with cut vertex 4, noncut vertices 0..3 and common high-neighbour labels 5..13; there are NO cut-to-boundary edges. Both cut edges are on page 1. Edge masks of A into the four noncut vertices are [0,0,3,3,3,12,12,15,15], cycle mask 1. The forced boundary edges through the whole C5 are (7,8),(7,9),(8,9),(10,11). Through P4 no cut-to-A edges are forced. Put (7,8),(7,9),(10,11) on page0 and (8,9) on page1. With those four edges added, both pages are planar (explicit NetworkX check); the local core and common high-neighbour count are correct. This has 45 edges on14 vertices, is not a 12-critical graph, and does not exhibit actual degree>=12 high neighbours or a cut vertex with full degree11. It shows why the same finite path-only folding proof cannot exclude all heavy C5 endblocks. Additional exterior cofaciality, degree constraints, or a larger connected low patch may force more edges. It does not refute a stronger theorem. The earlier r=4 clique control was independently checked again: two disjoint 22-edge planar layers, degrees 4^4,7^4,11^4. No fresh heavy jobs were launched.

Next: connect light palette separation and partial-support charge to the deficit-independent near-wheel population; investigate actual cut-neighbour extensions of the surviving heavy C5 endblock control. Agent 3 can use the required-pair graph and hereditary bipartite cost in larger finite patches. Agent 1 can use the new light-support inequality and heavy-component exclusions with overlap-safe accounting. No claim of universal 11-colourability; headline remains 9<=chi_2<=12.
