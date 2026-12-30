# Earlier direct stops on the six supplied adversarial controls

30 Dec 2026. Targeted calibration of new all-order mechanisms, NOT a finite Earth–Moon order search. No graph generated or collected, reuse exactly the prior 239 independently checked root histories from PARTIAL_PAYMENT_AFFINE_BOOTSTRAP (four 89-vertex high controls, two 492-vertex all-low controls).

At every existing prefix before its original one-defect active-slack certificate, check:
* RAINBOW_BIPARTITE_PALETTE_COST §10: active port v, any induced subset B of its current neighbors, exact triangle count and clique number, degree deficiencies, strict violation of active-port inequality. Exhaust only this fixed 11-at-most-neighbors interface, not graph order.
* UNIFORM_BIPARTITE_BATCH_PAYMENT: exact nonzero constant aggregate contact class among current<=11 frontier vertices, find entire bipartite connected component or induced bipartite bicyclic subgraph via three deterministic vertex orders.
* FROZEN_DEGREE_LIST_ARC_DENSITY uniform-density version on triangle-free same-aggregate components.

Results (earlier stopping certificate, not a claim general occurrence):

| Input | Roots | Earlier rainbow port | Earlier uniform bicycle | Old stop retained |
|---|---:|---:|---:|---:|
| opus_adv_s11 |40|13|6|21|
| opus_adv_s17 |38|10|2|26|
| opus_m89c |58|12|0|46|
| opus_m89d |55|11|0|44|
| p78bar |24|0|14|10|
| tbA |24|0|23|1|
| **Total** |239|46|45|148|

The new criteria give earlier direct contradictions to hypothetical criticality on 91/239 existing root histories, including 37 of 48 roots in larger all-low adversaries. No earlier frozen-density-only stop was needed. Every witness independently replayed: validate root/deletion-order degree-list conditions, recompute ALL actual profile coefficients of prefix region by direct graph-polynomial vertex elimination (not the transfer recurrence), and check exact port/triangle/degree inequality or uniform contact equality and bipartite cycle excess. 91/91 pass. Old 239/239 active-slack coefficients remain valid.

Files: [probe_new_affine_stops.js](probe_new_affine_stops.js), [new_affine_stops_results.json](new_affine_stops_results.json), [verify_new_affine_stops.js](verify_new_affine_stops.js), [new_affine_stops_audit.json](new_affine_stops_audit.json). Replay:
```
node probe_new_affine_stops.js partial_bootstrap_probe_results.json bootstrap_P29_controls.json gallai_bootstrap_controls.json
node verify_new_affine_stops.js new_affine_stops_results.json bootstrap_P29_controls.json gallai_bootstrap_controls.json
```

The controls are known colorable; these are proof mechanism calibration and independent witness audit, not a theorem that every arbitrarily large minimal counterexample hits one of these earlier stops. Rainbow port criterion uses existence of one proper exterior coloring in a hypothetical minimum counterexample; does not assert degree-list extension from every exterior coloring. Uniform bicycle criterion is stricter direct list extension. Universal upper bound remains 12.
