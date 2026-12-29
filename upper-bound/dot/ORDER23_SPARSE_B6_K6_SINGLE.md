# Sparse higher-degree B atlas and isolated low K6 exclusion at b6

29 Dec 2026, 16:58 UTC. **New restricted progress beyond internal maxdegree2.** In E87,h_C7 target B6,L10, unique K7, every component of B of excess e−v<=2, an isolated low K6 component with no other large block is impossible. All-order bound remains12.

## Graph atlas
[sparse_B_shapes.cpp](sparse_B_shapes.cpp) enumerates all nonisomorphic B graphs for b6..9 whose connected components have cyclomatic number <=3, using canonical code minimizing over all vertex permutations within degree blocks. Two independent exhaustive connected-generation constructions:
- default: generate all trees by attaching a leaf to every smaller tree; for each next cycle rank add a missing edge to a connected graph of previous rank (every connected rank>0 graph has a nonbridge edge whose deletion reduces rank by1);
- argument `vertex`: add a vertex with a nonempty set of incident edges to any smaller connected graph, keeping rank<=3. Every connected graph has a noncut vertex and removal cannot increase rank.
Combine each connected atlas by all multisets of components with desired total vertices. Both runs produce identical sorted codes, SHA256 `9cc9013f0279f0e63ad722c65d6e9eb1edd34be323f7ceace6757f7050b90d81`. All counts b6/7/8/9 =100/349/1308/4942, respectively 81/320/1266/4881 with Δ>=3 (counts from differencing known degree-two shapes, b9 count can independently verify). b6 higher-degree by edges3..8 counts1,4,11,19,24,22. b9 higher-degree by edges11/12/13 counts2116,10,4. Run:
```
g++ -O3 -std=c++17 sparse_B_shapes.cpp -o sparse_B_shapes
./sparse_B_shapes > shapes-edge.txt
./sparse_B_shapes vertex > shapes-vertex.txt
diff -q shapes-edge.txt shapes-vertex.txt
awk '$1=="ALL"&&$2==6{for(i=4;i<=NF;i++)print $i}' shapes-edge.txt > sparse6.txt
```
The edge code labels bits by (a,b) in lexicographic order a<b.

## Isolated K6
For b6, e_B<=8 under component rank bound, e_L=4+c_B+e_B. If Q6 isolated and other four L vertices have small blocks, e_L15..19, hence 11<=c_B+e_B<=15. New higher-degree shape e_B>=3, c_B3..12. Thus choose unsaturated row-good P protecting all other small components by ORDER23_EXCESS_TWO_SMALL_BLOCKS (the small witness cover/palette choice proof applies to those components only). Proper B P-list-colouring available by SPARSE_LIST_CORE_EXCESS_TWO.

Use exactly earlier K6 outside-pair type proof: an isolated K6 bad under every B P colouring requires six types of two neighbour identities in B+P, all giving the same forbidden pair under each assignment. No C colour outside P can occur on all six because cap2. Capacity for each B row min(5,8−d_B−s_i), each P identity remaining column cap. Adjacent B pair multiplicity<=4 (otherwise five K6 vertices plus edge gives second K7); exact extra C incidence and B degree checks using outside Q6 count4. [b6sparsek6.cpp](b6sparsek6.cpp) direct columns/proper assignment/class refinement and multiplicity packing; [b6sparsek6_alt.cpp](b6sparsek6_alt.cpp) independent row-prefix/reverse assignment/individual copy packing/extra DP. Run each with sparse6.txt generated above. Both cover all81 B higher-degree atlas shapes ×6,218 unsaturated P profiles =503,658; exact line-for-line six-pack counters, just TWO residual profile/c_B combinations.

Diagnostic [b6sparsek6_diag.cpp](b6sparsek6_diag.cpp) on codes 32257,32513 yields:
- code32257 e_B7 = edge 0−1 and K4 on2,3,4,5, c_B8.
- code32513 e_B8 = path attachment 0−1−5 into K4 on2,3,4,5, c_B7.
In BOTH, only residual P columns `0 0 3 3` and surviving class [0,1] [6,7]. Since pair 0,1 adjacent, at most4 copies; C pair 6,7 (first two empty columns) at most2. Thus actual obstruction would require exactly4 pure low rows adjacent to 0,1 and exactly2 rows with that C pair, using4 C incidences in Q6. Here e_L19, so outside four low vertices have four edges; with only small blocks this is exactly triangle plus attached leaf. Outside C incidence <=14−c_B−4 <=3, so this component is always extendable under any four palette (bad mixed K2/K3 ends cost>=4). Modify P: s_P4; outside P total B incidence c_B−4 =3/4, so among three outside colours q some has weight<=1. Exchange one of duplicate double columns (support {0,1}) for q. Row-good survives because any saturated row is 0/1 and loses one forbidden column; other rows had zero P incidence. New s<=3, unsaturated, no residual class under exact replay. Q6 therefore extends for some proper B colouring and outside component still extends automatically. Contradiction.

Together with prior Δ<=2 theorem, every sparse B6 case with isolated low K6 and no other large block is ruled out. Multiblock K6 and joint K6+K4 under broader sparse B remain, as do other K4/K5 large blocks and components with excess>=3. Universal12.
