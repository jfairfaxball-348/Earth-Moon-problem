# Sparse B7 isolated K5 without another large low block

29 Dec 2026 17:58 UTC. **Complete restricted exclusion of a single isolated K5 with no other K4,K5,K6 low block**, b7 E87,h_C6 and every B component excess e−v≤2. Multiblock K5 and joint K5/K4 still open. Universal12.

We have c_B+c_L=13, e_L=c_B−3+e_B, sparse B7 e_B≤9. For isolated Q=K5 and no other large block, remaining four L vertices have at most four edges (triangle with leaf), so 13≤c_B+e_B≤17 is a safe relaxed condition (actual upper17). For c_B≤7 apply existing unsaturated row-good palette witness-cover result only to other small low components; c_B≥11 leaves c_L≤2, insufficient for any bad small low component. Whenever a row-good P exists it can be chosen unsaturated (for c_B=8..10 the specific cover below). [SPARSE_LIST_CORE_EXCESS_TWO.md](SPARSE_LIST_CORE_EXCESS_TWO.md) guarantees P can colour B.

## All proper-palette forced triple packs
If Q failed for every proper P4 colouring of B, five Q vertices each have three distinct outside identities and identical forbidden triple for each such assignment (Hall, and any common forbidden colour outside P would occur on all five in C, impossible). Primary [b7sparsek5.cpp](b7sparsek5.cpp) and independent [b7sparsek5_alt.cpp](b7sparsek5_alt.cpp) generate unsaturated row-good P profiles (sorted column multiset vs canonical row-prefix), class refinement over proper B assignments (forward/reverse traversal), exact multiset packing vs individual-type recursion, and extra C incidence recursion vs DP. Each type is triple of B identities or C colours in P. Every B identity capacity min(5,8−d_B−w_P), C capacity2−w_col; adjacent pair at most4 occurrences and triangle at most3 to avoid another K7. Exact full extra C weight may extend each B row by ≤3, at most one weight5, and remaining four L vertices permit D_L within [Q incidence,Q incidence+4]. Check c_B4..13 with 13≤c_B+e_B≤17. 320 higher-degree sparse atlas shapes (29 Δ≤2 done earlier), 18,089 unsaturated P profiles each = **5,788,480**, 774 raw surviving class cases and exact per-shape agreement. Exactly seven residual profile/c_B flags:
```
2064448 cb10 cols 1 1 6 6 class [0,1,2 ; 0,C7,C8]
2064451 cb8  cols 0 0 3 3 class [0,1,2 ; 2,C7,C8]
2064451 cb8  cols 0 0 5 5 class [0,1,2 ; 1,C7,C8]
2064451 cb8  cols 0 0 6 6 class [0,1,2 ; 0,C7,C8]
2072672 cb8  cols 1 1 6 6 class [0,1,2 ; 0,C7,C8]
2080769 cb9  cols 3 3 4 4 class [0,1,2 ; 2,C9,C10]
2080832 cb9  cols 1 1 6 6 class [0,1,2 ; 0,C7,C8]
```
In each the pure B triple has an adjacent pair (checked graph code). Thus at least one mixed Q row is necessary, using BOTH of the P colours whose B column supports are equal of size0 or1. In every residual the other two columns are equal supports size2. (All graph codes upper triangular pairs lexicographic as previous atlas.)

## Exact selection avoiding simultaneous small-component obstruction
For c_B8..10 generalize the earlier b6 risk cover with all7 B rows. For every full C incidence profile, candidate palettes are unsaturated row-good. Only possible K5 failure is pair of duplicated P supports, one of size0 at cb8 only or size1 at any cb8..10, other size2. For each actual pair of C colours in the former columns, add one abstract witness group costing two C incidences and no other small-component vertex/edge budget. A Q failure requires this pair on an actual Q row. The small-component witness groups are unchanged (singletons, isolated edge, multiblock K2/K2, K2/K3 and K3/K3 ends); use residual resources c_L=13−c_B, at most four small-component vertices and e_L−10≤c_B−4. Covering all candidate palettes means a true counterexample would induce such relaxed witness groups, which may overcount Q groups, safe for exclusion. [b7sparsek5cover.cpp](b7sparsek5cover.cpp) sorted support generator and bitset/memo capacity search; independent [b7sparsek5cover_alt.cpp](b7sparsek5cover_alt.cpp) row-prefix generation, complement palettes, explicit remaining capacity vectors. Both exactly 65,464 groups:
|cb|profiles|risk profiles|signatures|covers|
|---:|---:|---:|---:|---:|
|8|127,582|19,719|163|0|
|9|327,817|22,785|291|0|
|10|716,674|80,850|840|0|
Hence select P with no possible actual K5 risk and no small comp obstruction; some proper B assignment then repairs Q without changing other components' protection. If no risk palette at all choose protected P by the existing unsaturated small-comp lemma.

## Exceptional no-row-good pattern
c_B13,c_L0 weights4,4,5 and four allzero rows. Isolated Q and other four low vertices no K4 imply e_L≤14, but e_L=e_B+10 so e_B≤4. All 19 sparse B7 graphs with ≤4 edges, all 105 choices of heavy pair plus unique weight5 row, three distinct sorted C support patterns (six double supports and one singleton, weights4/4/5). [b7sparsek5heavy.cpp](b7sparsek5heavy.cpp) exhausts proper B colourings with ≤4 distinct colours and refines the pure B triple classes, exact count-based pack with full D_L capacities. [b7sparsek5heavy_alt.cpp](b7sparsek5heavy_alt.cpp) independent sorted support recursion, reverse colouring and direct repeated-type DFS. Each covers **5,985 profiles**, zero lacking a proper ≤4 colour assignment and zero actual surviving five-packs. Primary 7,645 samples vs alt18,723 due early elimination; each sample is proper, and a necessary invariant pack must survive all sampled assignments. Small L components extend automatically (c_L0, ≤4 B colours). This completes isolated Q5.

Replay: compile all six programs g++ -O3 -std=c++17; input for rows/heavy is `sparse7.txt` (349 atlas codes from sparse_B_shapes.cpp, as in ORDER23_SPARSE_B7_K6_COMPLETE), cover programs no input. Primary rows output has seven RES lines; strip them and compare GRAPH lines exactly with alt. Cover logs identical SHA256 6b799ca7a07812c73464959bf893e962253aa5dcd983cc9651f6ac266c3e06c1. Heavy counts compare profiles,bad,no4, not samples. Archive logs attached separately.

Remaining: multiblock single K5 without K4 (cheap end marked repair cover, expensive full five-colour repair) and K4-containing branches. No universal claim.
