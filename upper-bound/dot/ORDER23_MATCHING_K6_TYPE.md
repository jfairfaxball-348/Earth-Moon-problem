# Order23 E87,h_C7: matching high exterior and low K6 block

29 Dec 2026 14:09 UTC. **Complete primary and independent leaf-type capacity exclusion.** Only restricted target b6,l10, B matching with m=1..3, L containing a K6. Not universal 11. Combined with independent B exclusion and previous small-incidence proof, this is the remaining K6 branch of matching-high target.

Here c_B+c_L=14, e(L)=4+c_B+m. K6 requires c_B>=11−m. e(L)<=21: at most one K6 block, no K5 (K6+K5 would need 25 edges), and a K4 can coexist only at c_B14,m3,e(L)21. In that case K6 and K4 must be disjoint: if sharing articulation it has low degree at least8. Low K6 plus K4 uses all vertices and edges.

## Reduction to a five-type packing

A proper B colouring using <=3 palette colours leaves degree-sized lists on L. A bad component other than one containing K6 can only be singleton for c_L<=5 (K2/K3 end costs >=3/4; two ends >=6). Larger leaf blocks impossible by shared forbidden C colour. In a bad multiblock containing K6, K6 must be an end block when c_L<=5 (otherwise two other ends require >=6 C incidences). The c_B8,c_L6 case necessarily m3,e(L)15 and K6 is a single component, with four isolated low vertices. Thus in any bad K6 component, at least five noncut K6 vertices (or all six when single block) have degree5 inside L, hence their two outside neighbours are each in B or C. For a given B colouring each neighbour-type is an unordered pair of distinct identities from six B rows and seven C colours. To be bad, all five types give identical two-element forbidden palette (if duplicate at even one vertex, strict slack).

For each exact column-profile of C forbidden incidence on B, set capacity of each B identity to min(5,8−w_x−d_B(x)), C colour j to 2−column weight. B cap five is necessary because no B vertex can see all six K6 vertices (second K7), and degree bounds. Moreover matched B pair type can occur at most four times among K6 noncuts (five low clique vertices plus matched pair form another K7). These are safe overestimates: no actual graph construction, no assumptions about unspecified low edges. Types whose capacities zero are skipped. For each **actual proper B assignment** using <=3 colours, discard a type with duplicate two colours; partition retained types by unordered two-colour outputs, refine previous classes, and discard any class incapable of packing five types obeying capacity. If all classes disappear, no K6 leaf obstruction can persist under all tested B colourings. Sampled assignments are enough for a proof when no type class remains (unknown otherwise). The primary uses baseline and all one-/two-component variations of each palette. Independent code constructs column orbits by row-prefix groups, enumerates concrete matching-list colourings by direct vertex DFS, and checks packs by incremental placement of individual types (allows a safe relaxation of matched repetition in multicandidate classes). Both excluded all required cases; full matching counts below.

## Small c_B and low singleton

Only c_B8..10 needs extra care for a bad low singleton (weight>=4 if B uses three colours). When c_B8, e(L)15, four low vertices outside K6 isolated, each c_v>=1 because only six possible B neighbours. Their total c_L6 means no weight4. For c_B9/10, c_L5/4, a weight>=4 singleton cannot occur if m<=2: at most one extra L edge outside K6, leaving at least one of the other three outside vertices isolated and hence requiring C incidence; at c_B9,m2 there are zero extra edges, requiring 3, and c_B10,m2 one, requiring 1. At c_B9,m3, one extra edge forces at least one other C incidence, so singleton cannot have weight5. At c_B10,m3, c_L4 permits only weight4. Thus the only potentially bad singleton has weight4 and exact available palette triple. For m3,c_B9 or10, in addition to all palettes, test every possible such triple chosen from complements of four C colours with remaining incidence capacity on B, omitting it from all assignments in this test. This guarantees a K6 repair that also avoids the actual singleton's bad palette.

[u23k6small.cpp](u23k6small.cpp): all six possible (m,c_B<=10) rows, zero unresolved; (1,10):158943; (2,9):85630; (2,10):158943; (3,8):39060; (3,9):85630 profiles/270500 singleton-specific tests; (3,10):158943 profiles/242448 tests. Correctly distinguishes profiles vs tests. Other rows have one test/profile.

## Large c_B and exceptional four-palette branch

[u23k6types.cpp](u23k6types.cpp) checks all m1,2,3 and c_B11..14. For each m, profiles 235392,271392,214410,98910, respectively. All 11..13 profiles eliminated; m1,c_B14 also all eliminated. At c_B14, m2 has 58 unresolved at 3 palettes, m3 102; exactly 2 and 6 of these have no 3-palette assignment. [u23k6types4.cpp](u23k6types4.cpp) then extends concrete assignments to all 4-subsets for those residuals, and all classes disappear. It additionally tests six-type packs before 4-palette step; only 2 and 6 profiles, respectively, permit six-type packing, precisely the no-3-palette exceptional patterns. For c_B14,c_L0, four palette can fail elsewhere only at a K4; if no K4, all other components extend by degree-list argument, and K6 must be end or isolated. If K4 exists (m3,e(L)21), K6 is a single block, and a 3-palette repair is enough whenever six-pack fails (K4 always extends under three B colours and zero C incidence).

No-three-palette exceptional patterns from ORDER23_MATCHING_HIGH are two matched B pairs with common forbidden sets complementing each other, sizes4 and3; the remaining two B rows zero. With four chosen colours (two for each special pair), special rows are assigned four different colours. If K4 also exists, m3 pairs the two zero rows x,y. Each zero row has 7 L neighbours; each special row has3 or4, respectively. V=single K6 and W=single K4, all C incidences zero. Of 12 ordered distinct colour assignments to x,y using the four colours, at most three give uniform two missing colours at all V vertices:
- If some V vertex sees two specials, the missing pair is fixed; x,y each has >=3 neighbours in V, so if any V sees both zeros, at most two assignments have that fixed pair; otherwise both zeros are individually forced.
- If no V vertex sees two specials, but some sees both zeros, a one-zero/special pair (must occur, else both zero vertices see all six, forbidden K7) forces the other zero's colour, at most three assignments.
- If every V vertex sees one zero and one special, both zero rows occur. Uniformity with x≠y forces x,y to swap the two special colours of those particular vertices, at most one assignment.
At most three assignments make W bad: a weight4 special row misses some W vertex (only3 L neighbours), so that vertex sees a zero row; uniform exact K4 needs all four palette colours among its four B neighbours. If one zero there its colour is forced (three assignments); if both zero then unordered pair fixed (two). Thus at most six unwanted of 12 assignments, and choose one extending both. This completes primary proof even in the exceptional profile.

## Status

Independent [u23k6typesalt.cpp](u23k6typesalt.cpp) replay complete, exact match for every one of 18 (m,c_B) rows and all profile, test, residual-three, residual-six, no-three and residual-four counts. Totals 3,147,461 profiles and 3,415,836 singleton-specific tests (including one base test per profile). Zero unresolved after four palettes and exceptional simultaneous argument; all K6-containing matching B target cases now eliminated. Full replay log:

```text
1 10 profiles 158943 checks 158943 fail 0 bad3 0 bad6 0 no3 0 bad4 0
1 11 profiles 235392 checks 235392 fail 0 bad3 0 bad6 0 no3 0 bad4 0
1 12 profiles 271392 checks 271392 fail 0 bad3 0 bad6 0 no3 0 bad4 0
1 13 profiles 214410 checks 214410 fail 0 bad3 0 bad6 0 no3 0 bad4 0
1 14 profiles 98910 checks 98910 fail 0 bad3 0 bad6 0 no3 0 bad4 0
2 9 profiles 85630 checks 85630 fail 0 bad3 0 bad6 0 no3 0 bad4 0
2 10 profiles 158943 checks 158943 fail 0 bad3 0 bad6 0 no3 0 bad4 0
2 11 profiles 235392 checks 235392 fail 0 bad3 0 bad6 0 no3 0 bad4 0
2 12 profiles 271392 checks 271392 fail 0 bad3 0 bad6 0 no3 0 bad4 0
2 13 profiles 214410 checks 214410 fail 0 bad3 0 bad6 0 no3 0 bad4 0
2 14 profiles 98910 checks 98910 fail 0 bad3 58 bad6 2 no3 2 bad4 0
3 8 profiles 39060 checks 39060 fail 0 bad3 0 bad6 0 no3 0 bad4 0
3 9 profiles 85630 checks 270500 fail 0 bad3 0 bad6 0 no3 0 bad4 0
3 10 profiles 158943 checks 242448 fail 0 bad3 0 bad6 0 no3 0 bad4 0
3 11 profiles 235392 checks 235392 fail 0 bad3 0 bad6 0 no3 0 bad4 0
3 12 profiles 271392 checks 271392 fail 0 bad3 0 bad6 0 no3 0 bad4 0
3 13 profiles 214410 checks 214410 fail 0 bad3 0 bad6 0 no3 0 bad4 0
3 14 profiles 98910 checks 98910 fail 0 bad3 102 bad6 6 no3 6 bad4 0
```
 Remaining matching cases with K5, multiple K5 or possible exceptional K4 components without K6 remain open. Universal upper bound remains 12.
