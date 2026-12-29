# b8 degree-two small C incidence: all c_B=3..8 excluded by palette-cover certificates

29 Dec 2026, 15:15 UTC. **Complete restricted finite exclusion, independently checked.** Target F order23 e88, unique K7, h_C7, eight high exterior vertices B and eight low exterior vertices L. Assume Δ(B)<=2. Then e(L)=c_B−11+e(B)≤c_B−3, so c_B>=3. For c_B<=8 e(L)<=5, no K4/K5/K6. We show there always exists a row-good four palette P under which every low component extends, independent of B's actual proper P-colouring.

For a bad L component, degree-list obstruction characterization requires exact lists and each end block's noncuts uniform leaf palette. Let R be the three colours outside P. The only colours missing from a low list outside P are its C-forbidden colours intersected with R. Possible bad components with e(L)<=5: singleton; single K2; multiblock with at least two ends, each K2 or K3. A single K3 or odd cycle, or odd-cycle end, requires a common C-forbidden colour at >=3 vertices because five colours must be missing but B uses only four, impossible. Two K3 end blocks need at least6 edges. Therefore choose ONE witness per possible bad component:
- Singleton forbidden row a: potential bad iff R⊆a (cost >=3 C incidences, 0 edges).
- Single K2 forbidden rows a,b: potential bad only if R∩a=R∩b and their common size>=2 (missing six, at most four from P; cost ≥4, one edge).
- Two K2 ends: two distinct noncut C rows a,b, each intersection with R has size>=2 (cost≥4, at least two edges).
- Mixed K2 and K3 ends: C row a at K2 leaf with |R∩a|>=2, and C rows b,c at K3 noncuts with R∩b=R∩c nonempty (cost≥4, at least4 edges).
These necessary tests safely overapproximate bad palettes, ignore internal vertices, and count only witness vertices/required end-block edges. Distinct components have disjoint witnesses. For every row-good P to fail some component, its corresponding witness must cover P in the union of all component witness sets. Witness column incidences combined with heavy B rows ≤2 globally, weights <=5, at most one5, total witness C cost <=14−c_B, total required edge cost <=c_B−3, witness vertex count <=8.

At c_B<=8, at most two B rows of weight>=3; other B rows automatically satisfy row-good. Up to colour relabelling these heavy masks are described entirely by their two weights and intersection size. Enumerate all possibilities with combined weight<=c_B (including zero or one heavy row), and test whether the palettes not ruled out by these heavy rows can be covered by compatible witness groups. Ignore remaining B light incidences and unselected low vertices in this test, a safe relaxation.

Primary [b8smallc_palette.cpp](b8smallc_palette.cpp) enumerates the four witness group kinds with forbidden masks up to size5, deduplicates by cover bitset and resources; memoized search chooses an uncovered palette with fewest compatible groups, branches on every group covering it, subtracts its resources. Independent [b8smallc_palette_alt.cpp](b8smallc_palette_alt.cpp) instead generates ordered row tuples, uses complement triples R rather than four-set masks, computes resource vectors directly and independently generates heavy patterns from all row masks up to weight/intersection equivalence. Both obtain 33,768 unique abstract groups and exact same case counts, same recursive states and no feasible covers:
| c_B | heavy patterns | feasible covers |
|---|---:|---:|
|3|2|0|
|4|3|0|
|5|4|0|
|6|8|0|
|7|12|0|
|8|19|0|
48 total patterns, 702 cumulative search states. C++17 -O3, run without arguments in seconds.

Thus some P is both row-good (and hence properly list-colours B of maxdegree2) and outside all necessary witness sets, so every L component extends. This closes all c_B<=8 in b8 maxdegree2, regardless of B path/cycle shape. Combined with previous small-block and K5 exclusions, remaining b8 degree-two target has c_B>=9 and L contains K4 but no K5. Universal bound12.
