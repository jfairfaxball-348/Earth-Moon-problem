# All sparse B7 cases excluded (order 23 unique K7)

29 Dec 2026, 19:34 UTC. **Under the established order-23 E88, unique-K7 C, B7, L9 carrier hypotheses, every B whose components have excess e-v≤2 is excluded.** This is a finite restricted exclusion, not the universal Earth–Moon bound.

Prior completed branches: K6 (ORDER23_SPARSE_B7_K6_COMPLETE), K5 only (ORDER23_SPARSE_B7_K5_ISOLATED and K5_MULTIBLOCK), K4 isolated/cheap/expensive (ORDER23_SPARSE_B7_K4_ISOLATED_CHEAP), connected double K4 (ORDER23_SPARSE_B7_DOUBLE_K4_CONNECTED), connected K4+K5 (ORDER23_SPARSE_B7_K45_CONNECTED_COMPLETE), disjoint K4+K5 (ORDER23_SPARSE_B7_K45_DISJOINT_PARTIAL, now complete), and pure disjoint K4+K4 (ORDER23_SPARSE_B7_DOUBLE_K4_PURE). Thus only two separate K4 components with c_L>0 remain. The identity e_L=c_B+e_B−3 and L9 gives type0: isolated K4+isolated K4+singleton, e_L12, c_B+e_B15; type1: isolated K4+K4 with one pendant leaf, e_L13, c_B+e_B16. Noncut Q4 rows have exactly four neighbours in C∪B. In type1 the other three noncuts in the end block suffice to repair it, so ignoring the cut and leaf outside identities is a safe overrelaxation. For type0 one must also protect the singleton.

## Exact reduction and full profiles

There exists a row-good UNSATURATED four-palette P (s_P≤7) when c_B≤12 under earlier sparse palette lemma. A proper P-colouring leaves each low component degree-list colourable. For a K4 end to fail under such colouring its four-outside identities at every noncut must produce four distinct forbidden colours, and these four-colour sets must coincide on its noncuts. Our risk search safely relaxes to mere rainbow rows: for any assignment, some component must have all its noncuts rainbow. B-to-L capacity is 8−d_B−w_C, C-to-L≤2, and any outside clique S of size≥3 can occur on at most 6−|S| of the rows in each K4 (otherwise a second K7 exists). Residual omitted C labels overrelaxed by integral degree-capacity completion. All these tests are necessary, not assumptions of counterexample existence.

Two independent exact search engines, [b7sparsek4double.cpp](b7sparsek4double.cpp) and its alt, then optimized [b7sparsek4double_fast.cpp](b7sparsek4double_fast.cpp)/[alt](b7sparsek4double_fast_alt.cpp), agree on four replay baseline graph codes and all final sorted risk records. Original and optimized runs combined cover all 320 eligible B7 shapes, each with 18,089 unsaturated palettes (5,788,480 shape/P cases). The joint risk flag includes conservative single-end flags: 3 type0 and 19,290 type1 retained shape/c_B/P records, exact match independently. For a complete C-incidence pattern, every row-good unsaturated P not flagged repairs both ends for every valid L incidence profile (allowing the colouring choice to depend on it). Every possible bad full profile must therefore extend a flagged P because at least one such P exists. Enumerate sorted outside columns and dedup full incidence patterns, preserve row weight ≤5, unique weight5, column weight≤2. Also enumerate 3-palettes, test proper B colourability; a proper ≤3 palette repairs both ends (any common fourth forbidden colour would have to be a C colour occurring at all noncuts, impossible cap2).

[b7double_jobs.cpp](b7double_jobs.cpp) and [b7double_jobs_alt.cpp](b7double_jobs_alt.cpp) independently export full profiles (sorted columns vs row-prefix expansion) and identical residual jobs. For type0 the singleton actual C mask F has weight 0..5, column capacity, uniqueness and total low C budget. Any safe palette P protects the singleton if P∪F≠all seven, and any proper B colouring omitting a label outside F also protects it. The singleton budget is deducted from C capacities in later full test. Type1 needs no singleton guard.

| quantity | exact total |
|---|---:|
| retained graph/type pairs | 241 |
| distinct full C-incidence profiles (per graph/type) | 2,266,295 |
| profiles with no safe 3/4 palette | 21,185 |
| actual eligible singleton F trials | 28,665 |
| residual full jobs (including individual singleton masks) | 21,619 |
| type0 residual | 438 |
| type1 residual | 21,181 |

## Full exact type packing with two distinct sets of proper assignments

[b7double_full.cpp](b7double_full.cpp), [b7double_full_alt.cpp](b7double_full_alt.cpp) use at most96 actual proper B colourings per full profile (different assignment construction, different search/refinement paths). For type0 select any omit colour not in F; for type1 no omission. An uncolourable carrier necessarily survives **every** proper B assignment respecting this guard, so failure to find a packed obstruction over a subset of actual assignments rigorously eliminates it; sampling does NOT by itself claim completeness over all B assignments. The multiset pack is exact over all four-identity types, with capacity/clique constraints. First Q4 has four rows; second has four or three. Whenever first component avoids any assignment's common rainbow set (a nonrainbow row or differing masks), the second must have the SAME rainbow four-colour signature on every noncut; refine candidate sets accordingly; exhaust multiset choices including repeats. All unused B degree constraints overrelaxed by remaining L rows. Any valid counterexample must occur in this search. A branch with no actual B assignment is not declared solved. All 21,619 jobs produce zero surviving packs in EACH engine:
- batch1 6,039 jobs (1,510+1,510+1,510+1,509) both exact zero;
- batch2 15,580 (4×3,895) primary exact zero, alternate each first 3,700 logged zero (one full run logged total3,895), independent complete replay of each remaining195 also zero.
Thus type0+type1 with c_L>0 eliminated. Pure c_L=0 prior separate proof applies; combined result eliminates ALL sparse B7 under the hypotheses.

## Reproduction evidence
Archive parts b7double_complete.b64.aa through .ai, concatenate lexicographically, decode base64, tar xzf. Decoded SHA256 `78caa76d248a69a0fd9e9071a3aeefbefe61d76238f452a90a4063baffe375fe`. Contains both canonical risk logs (byte equal), both independent full-job exports (byte equal), original full-shard inputs and all check logs, alternate tails, B7 graph input. Earlier partial run witness in b7double_partial.tar.gz.b64. All source C++ files compiled with g++ -O3 -std=c++17. The complete result reduces the finite order-23 problem; universal 9≤χ₂≤12 unchanged.
