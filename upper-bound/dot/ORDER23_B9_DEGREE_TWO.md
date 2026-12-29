# Order23 E88,h_C6: degree-two high exterior excluded via four-palette lemma

29 Dec 2026, 13:17 UTC. **New restricted finite/analytic theorem:** in unique-K7 order23 E88,h_C6 profile (b9 high exterior vertices, l7 low exterior), induced F[B] must have maximum degree >=3. Supersedes only-matching exclusion of that profile. No all-order proof.

Let B graph have maximum degree<=2. A four-colour subset P is row-good if every B vertex forbids at most two of its colours, hence has list size>=2. Any component of maxdegree2 is path or cycle. Paths and even cycles extend by degree-list colouring. An odd cycle could fail only if all its lists identical to same two-element set; then each of the other two palette colours would be forbidden at >=3 vertices, impossible by global incidence bound. Thus every row-good P permits a proper B list-colouring (no assumptions on actual path/cycle pattern).

## Four-colour heavy-row classification

Only B rows of weight>=3 matter, at most four since c_B<=14. Keep their forbidden sets; let s be total incidence among these heavy rows. Each row weight3..5, at most one5, each column used at most2. Two independent complete enumeration methods:
- [fourpalette2.cpp](fourpalette2.cpp) generates multiset of heavy row masks on seven labelled colours, tracking column capacities. For each tries all35 four-colour subsets.
- [fourpalettealt.cpp](fourpalettealt.cpp) instead labels heavy rows (k0..4), generates sorted seven column signatures of size<=2 including zero, checks row sizes and weight5 rule, then loops increasing four distinct colours and counts permitted occurrences. Counts differ because of relative row versus colour symmetry, but minima and exceptional row-weight classification exactly agree.

| s | primary profiles | minimum row-good four palettes |
|---|---:|---:|
|0|1|35|
|3|35|31|
|4|35|22|
|5|21|10|
|6|630|27|
|7|1225|18|
|8|1365|6|
|9|4445|3|
|10|8260|14|
|11|8995|3|
|12|9415|1|
|13|7175|0|
|14|2730|3|

Only s13 has failures (735 primary masks / 9 independent sorted-column patterns); ALL have exactly three heavy rows of weights (4,4,5). Extra test for potential low singleton with c_v=4: fix its forbidden colours as first four of seven, on B heavy rows each of these has remaining capacity<=1, restrict s<=9. At least three row-good P avoid containing its three available colours in ALL profiles (1055 primary, 423 independent after colour symmetry with low forbidden set chosen from remaining-capacity columns). No additional failures. Reproduce both C++17 -O3 executables, run without arguments. Both exhaust in seconds.

## Apply to target b9,l7

Here c_B+c_L=13, e(L)=c_B−18+e(B). With maxdegree B<=2, e(B)<=9 so c_B>=9 and e(L)<=4 (no K4/K5/K6 blocks). With four palette colours, a bad degree-list component can have only end K2/K3: K2 leaf costs >=2 C incidences, K3 end noncuts >=1 each, odd-cycle end impossible since at least one C colour missing at all noncuts (5 missing and only four palette colours). Two ends cost>=4. Single K2 costs >=4; any single cycle/clique K3 has at least one shared C forbidden colour on >=3 vertices, impossible. Thus for c_L<=3 only a singleton could fail, requiring c_v>=3. If c_B>=11 then c_L<=2 and none. If c_B10,c_L3 there is at most one weight3 low singleton and its exact four available colours are one palette to avoid; s<=10 means >=3 row-good choices, so choose another. If c_B9,c_L4, e(L)=0 (forced e(B)9). All low components singleton; at most one weight>=3. For weight3 avoid its exact four-colour palette as above; weight4 avoid containing its three available colours using the extra enumeration test. Thus every case with a row-good P extends.

If no row-good P, classification implies s=13 and c_B=13 (because c_B<=13 in this profile), c_L=0, exactly three B rows of weights4,4,5 and all other rows zero. Their full available lists have sizes3,3,2, so Hall assigns three distinct colours to them, regardless of actual edges. Colour remaining zero-weight B vertices greedily using those three colours since maxdegree B<=2. This proper B three-colouring uses at most four colours, so the preceding low-extension proof applies with c_L0. Contradiction.

**Consequence:** for target unique K7 E88,h_C6, some degree-eight exterior vertex has >=3 neighbours among degree-eight exterior vertices. Other profiles and B higher degree remain open. Four-palette lemma may also simplify other profiles, but when low L contains K4/K5/K6 or more incidences the extension is not automatic.
