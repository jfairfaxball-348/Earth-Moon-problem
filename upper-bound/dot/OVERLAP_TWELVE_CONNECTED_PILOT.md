# Connected terminal size12: exploratory SAT/Hall pilot and exact list samples

29 Dec 2026 18:58 UTC. **Exploratory only, NOT complete coverage of connected size12.** Extends earlier terminal Hall partition technique into labelled SAT rather than enormous geng generation. The separate componentwise theorem already handles disconnected overlaps. 

[terminal12_connected_hall_cegar.py](terminal12_connected_hall_cegar.py): labelled D complement on12, d_D3..6, maximal degree-high flags (d_S5 both low; d_S6 exactly one high; d_S7/8 both high). Impose 7-edge-critical cut bound on each member, i.e. sum forbidden-list sizes f_v=7−d_S(v)+h_v≥7. Degree-sorted symmetry, sort high-A flags at d_S6. Static low diamond and induced C4 obstructions, lazy exact Gallai cuts, K7−edge core, lazy connectivity cuts of S. For each SAT model, exact capacity-slot Hall clique partitions in D; each discovered partition forbids all graphs and flags where internal D-cliques present and each class sum f≤corresponding slot. CNF uses overweight implication via unary f bits. Residual graph/flag pair with neither quick Hall partition is logged then blocked exactly, NOT claimed excluded. Pilot terminated at20,000 iterations, 16,653 Hall partition cuts, 12,528 Gallai cuts, 1 forced-core cut, 1,935 labelled residual pairs, 76,586 clauses, no UNSAT or coverage claim.

[terminal12_residual_check.py](terminal12_residual_check.py) deduplicates actual labelled residual pairs by NetworkX labelled isomorphism (WL hash for grouping only; exact isomorphism check and A/B swap). 1,935 pairs →60 pair-orbit representatives →105 individual flag orbits. For each flag exact arbitrary list CEGAR, Hall formula for partition failure, independent MRV list colouring: 64 REDUCIBLE,28 BAD (actual bad LIST assignment on local S, NOT F),13 LIMIT. Pair classifications:
- 21 both REDUCIBLE,20 BAD/REDUCIBLE,11 LIMIT/REDUCIBLE;
- 6 both BAD,2 both LIMIT. 
Thus 52/60 sampled pair orbits have a reducible flag, eight local residual pair orbits survive/unresolved in this pilot. Six both-BAD maximal flag pairs:
```
Dmask                flagsA flagsB  connected S block orders
1085295755203084382   0      3       6,2,6
1085295755203084382   1      2       6,2,6
1148556979185008748   1      7       7,6
60488851395770963058  3      12      12
49266435346796238218  3      12      12
29818749248770258576  3      5       7,6
```
All sampled remaining eight flags pairs have at least FIVE degree-five vertices, which are always safe even under actual smaller flags; all 12 vertices union-degree9 for these maximal flags. Thus size12 has real local list obstructions (K6+bridge+K6 etc); cannot extend the former outright intersection-size exclusion by Hall alone. Investigate safe classes, smaller flag reduction, triple local overlap structure. The componentwise/maximal membership lemmas already cover terminal multiplicity≤3 regardless of total overlap. No conclusion of existence of critical F, no lower-bound search.

Full pilot evidence compressed sha256 21a5f3c176df5410775281e503a558eb0bd2898789a692c0e71f372ee083157d. Reassemble repo text pieces terminal12pilot.b64.aa through .af with `cat terminal12pilot.b64.a? | base64 -d | tar -xz -C /tmp`. Includes ordered Hall cut snapshots, exact sampled residual list proofs/assignments and orbit mapping. Not an independently verified complete proof, and an actual terminal pair may face additional criticality constraints. Universal12.
