# All sparse B8 K5 and K6 branches excluded (order 23 unique K7)

29 Dec 2026 19:46 UTC. In established E88,h_C7,B8,L8 unique-K7 carrier target, e_L=c_B+e_B−11, c_B+c_L14, B each component excess≤2. **All K5 or K6-containing low Gallai forests L excluded.** K6 by ORDER23_SPARSE_B8_K6, K5 not isolated beside triangle under row-good P by ORDER23_SPARSE_B8_K5_ORDINARY and ORDER23_SPARSE_B8_K5_SATURATED. Remaining: L=K5+triangle for any row-good palette, plus no-row-good heavy patterns. Both now checked independently exactly. This does not exclude B8 with K4 or change universal12.

## K5+triangle: exact P4 risk and full profile cover

e_L13 gives c_B+e_B24; (e_B,c_B,c_L)=(10,14,0),(11,13,1),(12,12,2). Respectively 493,1,1 B shapes. On any row-good four-palette P which B can actually colour from, triangle always extends because at least one of its three rows has C weight0 and hence ≤4 forbidden colours although outside degree5. Q5 can fail only when its five outside triples have identical rainbow three-colour sets. Any Q C label outside P makes a common rainbow set impossible by column cap2, since one C colour cannot occur on all five rows. Therefore only enumerating triples in B∪P is safe. As usual cap of B row is 8−d_B−w_C; omitted C weight count exactly c_B−s_P, row caps and unique5, column capacity2; every outside clique S of order≥2 can occur at most 6−|S| times among five Q5 rows by unique K7. Complete multiset pack over type classes surviving every proper P assignment. If P has no proper B colouring record NO4 rather than treating as safe.

[b8triangle.cpp](b8triangle.cpp) sorted column supports and forward colour enumeration with multiplicity packing, [b8triangle_alt.cpp](b8triangle_alt.cpp) independent prefix row support generator and reverse colour enumeration with repeated-type pack. Exact matching graph/profile/raw/risk counts and canonical keys:
|e_B|shapes|P profiles|RES|NO4|
|---:|---:|---:|---:|---:|
|10|493|8,610,245|6|137|
|11|1|40,425|30|0|
|12|1|55,517|36|0|
Total 8,706,187. Every row-good full profile without a safe P extends some flagged P (RES or NO4). [b8triangle_profiles.py](b8triangle_profiles.py) exact sorted omitted column completions, [b8triangle_profiles_alt.cpp](b8triangle_profiles_alt.cpp) independent row-prefix completions with capacity and total weight, check all 35 four-subsets of full seven-column pattern, equal byte-for-byte jobs and counts: 705,023 full profiles, 4,715 residual jobs, ALL c_B14 and therefore pure low rows (no C incidences).

For each pure residual solve BOTH Q5 and triangle at once using a subset of real proper B colourings (at most96), independently selected in two engines. Such a subset suffices to disprove any obstruction since it must survive every true proper assignment. Need simultaneously type-pack five triples (Q5) and three quintuples (triangle), exact B degree on combined eight low rows, unique K7 clique caps. In every actual assignment at least one group must have identical rainbow lists throughout all rows; if one group obtains a repeat or differing forbidden colour sets, refine the other group's candidates by exact equal rainbow signatures for that assignment. [b8triangle_full.cpp](b8triangle_full.cpp) uses Q5-first pack and actual proper MRV sampled assignments, [b8triangle_full_alt.cpp](b8triangle_full_alt.cpp) independently packs triangle first, reverse MRV and different seeds, alternate multiplicity pack in other group. Both exact over the low identity packs; all 4,715 checked zero in BOTH engines (shards 1183,1171,1190,1171). This is rigorous overrelaxed elimination, not statistical inference.

## No row-good P: heavy profiles, all K5 cases

By established row-good selection theorem, exceptional no-row-good pattern needs three heavy rows of weights4,4,5, others zero or one weight1 at c_B14. Prior ORDER23_EXCESS_TWO_SMALL_BLOCKS proves some proper ≤4 B palette even for all sparse components. Therefore c_L≤1 and any multiblock K5 with another small end extend (that end automatic); no second large block possible. Isolated Q5 outside three low vertices induces ≤3 edges (triangle included), other small components always extend for any ≤4 palette when c_L≤1. We need only prove Q5 itself repairs for some B assignment depending on outside triples.

At c_B13, 7 C columns of cap2, exactly one singleton and six pairs. Choose heavy weight5 row and two weight4 rows, at most3 choices of singleton heavy support; remaining pair multiplicities uniquely determined by row sums. At c_B14 one additional weight1 nonheavy y attaches to the singleton. Thus precisely 504 or2520 complete canonical full patterns per graph, allowing all row identities. At cb13 the only possible C identity in Q outside triple is singleton-support colour and can occur at most once.

[b8k5heavy.cpp](b8k5heavy.cpp) direct integer pair multiplicities, forward MRV proper four-palette assignments, exact repeated-type pack; [b8k5heavy_alt.cpp](b8k5heavy_alt.cpp) independent sorted all column multisets meeting exact row weights, reverse palette and row colouring enumeration, exact multiplicity pack. For each possible outside triple (3-of-8 B, plus the one singleton C identity if c_B13), preserve all patterns with identical rainbow sets under every proper assignment; compare exact remaining B degrees against three unused L rows. Both independent graph/c_B/profiles/impossible/no4/bad records match:
|c_B|eligible shapes|profiles|infeasible row degree|no proper ≤4|surviving Q5 pack|
|---:|---:|---:|---:|---:|---:|
|13|1,092|550,368|108,936|0|0|
|14|1,206|3,039,120|568,935|0|0|
3,589,488 profiles. These include all isolated Q5 e_B within 21−c_B..24−c_B. Other multiblock cases use the above hand extension.

## Evidence
[b8k5_complete.b64.aa](b8k5_complete.b64.aa), .ab, .ac: concatenate in order, decode base64, unpack gzip tar. SHA256 decoded archive acad57c948a9757d3e8f4226bd6bfc6ad41316df0f68df08310d67bdf97981fd. Input shape lists, both exact risk logs, canonical keys, both identical full profile logs, dual full pack shard logs, all heavy graph/profile counts. All C++ compiled with g++ -O3 -std=c++17. No unverified UNSAT or limits. Together with ordinary and saturated hand proofs, all sparse B8 K5/K6 eliminated. Remaining B8 K4 branches and nonsparse B still open, universal 9≤χ₂≤12.
