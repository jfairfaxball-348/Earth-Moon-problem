# All-order five-palette preassignment for sparse B (component excess <=2)

29 Dec 2026 19:28 UTC. **New general list-colouring lemma**, extending ORDER23_B8_K5_FIVE_PALETTE from maximum degree2 to every graph each connected component of which has cyclomatic number≤3. The proof uses independently checked small minimal list cores. Universal12.

Let B have seven C labels, each label forbidden on at most two B rows, each row forbids≤5, at most one row forbids5. Let P be a row-good UNSATURATED four palette (each row forbids≤2 in P, total P-forbidden incidence s_P≤7). Every connected component of B has e−v≤2 (hence every connected subgraph too). Then:
1. Any permitted colour p at one B row can be prescribed in a proper colouring of B using at most five colours.
2. Any two distinct nonadjacent B rows sharing allowed p may both receive p in such colouring.
More precisely if p∉P, use P∪{p}; if p∈P, at least ONE of the three extra colours r outside P admits a completion in P∪{r}, preserving the prescribed p rows.

Proof. If p outside P, delete prescribed row(s); the remainder has row-good unsaturated P lists, colour by SPARSE_LIST_CORE_EXCESS_TWO. Reinsert p rows, nonadjacent if two, no conflict. Suppose p∈P and fix p at F of one/two nonadjacent rows. For a given extra r∉P, any failure on B−F has a minimal connected induced uncolourable list core U of n vertices. Let k≤2 be number of fixed rows actually adjacent U. Let t be total P-forbidden incidences on U (≤7), ε #r-forbiddens on U (≤2), η count U rows losing p due to an assigned neighbour (≤e(U,F)). Each uncoloured list has size 5−t_i−ε_i−η_i≥1. Minimal bad core implies sum list size≤2e(U). Since connected U∪F_neighbour has excess≤2 with k fixed independent rows, e(U)+e(U,F)≤n+k+2, and e(U)≤n+2. Therefore
    5n−t−ε ≤ 2e(U)+η ≤ e(U)+n+k+2 ≤2n+k+4,
    3n≤t+ε+k+4≤15,
so 2≤n≤5. (n1 cannot fail since list nonempty.)

## Exhaustive minimal core characterization
Over-relax safely: enumerate connected labelled U on n2..5 with n−1≤e≤n+2, and nonempty J⊆U of rows adjacent to any fixed vertex with e(U)+|J|≤n+4 (because k≤2, |J|≤e(U,F)). p fixed index0, P indices0..3, r index4. Enumerate all five-label forbidden masks per U row with P weight≤2, global column occurrences≤2 and s_P≤7. Delete p in rows J, require each reduced list size≤its internal degree, then test exact list uncolourability and colourability of each proper one-vertex deletion (minimal). 
[sparse_five_preassign_cores.cpp](sparse_five_preassign_cores.cpp) forward forbidden-mask recursion + exact MRV list colouring, normalizes bad core under U relabelling and permutation of other three P colours; [sparse_five_preassign_cores_alt.cpp](sparse_five_preassign_cores_alt.cpp) independent graph edge-combination recursion, allowed-mask enumeration in reordered rows and full proper-partition Hall test on all subsets. Identical exact counts:
|n|profiles|minimal bad|
|---:|---:|---:|
|2|9|3|
|3|1,374|0|
|4|235,704|0|
|5|678,780|0|
Only canonical core: adjacent pair x,y, both adjacent to some fixed p row, both forbid r and same two of P−p; thus both allowed P lists are {p,q} for same q, both become singleton {q} after p removal. Canonical output `CORE 2 1 3 22 22`, masks22=10110. The three labelled masks correspond to choice q among other P colours. Reproduce g++ -O3 -std=c++17 no input. Alternate explicitly asserts all bad obey this form.

## At most two extra colours can be blocked
For any unsuccessful r a minimal bad pair must have the above form. The two core rows each forbid two P colours from the SAME three-colour set P−p; any two such two-sets intersect. As P column occurrence≤2 globally, any bad core for another r' must be exactly same vertex pair (otherwise common forbidden column would hit ≥3 rows). Hence blocking all three outside colours would require both of the same two rows to forbid ALL three outside colours in addition to two P labels, giving TWO weight5 rows, impossible. At least one extra r succeeds. This proves the lemma.

Important limitation: guaranteed for unsaturated row-good P, and p may be any allowed label, but cannot always forbid a particular extra r or prescribe multiple different colours; exact upper bound says ≥1 extra succeeds. Nonetheless this enables inexpensive direct repair of expensive K2 leaves and mixed K5/Q4 low rows in B8/B9 sparse where previously five-colour flexibility only known for maximum degree2. All-order in |B|, not a universal 11-colouring proof.

## Saturated extension: any extra with at most one B-forbidden incidence works

29 Dec 19:36. The same result admits a useful stronger version even when s_P=8, provided one uses an extra r with B support≤1 and the prescribed colour p is in P. This version does **not** require P itself to be colourable. As before, for p∈P and one/two independent fixed rows, a minimal bad core satisfies 3n≤8+2+2+4=16, hence n≤5. Replace s_P≤7 by s_P≤8 in both exact enumerations ([primary](sparse_five_preassign_cores_sat.cpp), [independent](sparse_five_preassign_cores_sat_alt.cpp)). Both exact counts:
|n|profiles|minimal bad|
|---:|---:|---:|
|2|9|3|
|3|1,374|0|
|4|268,104|0|
|5|2,140,170|270|
All bad profiles have TWO r-forbiddens, including all 270 new n5 cores. New canonical records `CORE 5 207 13 0 19 12 12 19`, `CORE 5 207 14 1 18 12 12 19` (bit graph207 is two triangles sharing vertex0, with opposite pairs1,4 and2,3). These are saturated s_P8 and |J|=3; thus cannot arise if only one fixed row (then e(U)+|J|≤n+3=8, but 6+3=9). No universal saturated guarantee for arbitrary r; these are genuine minimal reduced-list bad cores in the safe overrelaxation.

Consequences:
- **Any row-good P4, even saturated and not itself colourable**, any allowed fixed p∈P at one row or tied nonadjacent pair, any extra r outside P with at most one B incidence: proper five-colour completion guaranteed. This follows directly from all minimal cases, independent of full graph order.
- If P is saturated and c_B≤13, some extra r has B support≤1 by 7−4=3 extra labels, remaining incidence≤5. Thus all ties/prescriptions with p∈P extend in ≤5. If P itself is proper and p∉P, delete prescribed rows, colour remaining from P, reinsert p. Hence the original five-palette preassignment theorem also holds for any saturated, colourable row-good P when c_B≤13.
- For a single prescribed row with p∈P, even c_B14 and saturated P are allowed if choice of r free. No new five-vertex core is possible as just noted; adjacent-pair obstruction then blocks at most2 extras by the original unique-weight5 proof.
- At c_B14 and an arbitrary tie of two nonadjacent rows, these arguments alone do not guarantee some extra r works. A saturated P may also be uncolourable, so prescribing p outside P requires additional analysis.
