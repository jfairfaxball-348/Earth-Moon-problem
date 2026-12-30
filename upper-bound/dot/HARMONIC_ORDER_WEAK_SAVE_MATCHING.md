# Arbitrary-order harmonic removal save matching and verified control certificates

30 Dec 2026 ~13:31 UTC. New proof direction using Bernshteyn–Lee weak degeneracy (arXiv:2111.05908, removal scheme Lemma 7.10). General all-degree reduction to a save-matching problem, targeted existing controls only. No new graph-order exploration and no universal proof.

## 1. Single-save matching criterion in any harmonic rank order

Positive harmonic weights with L<6 imply at most11 nonlower neighbors each. Order vertices by nonincreasing c, tie arbitrarily. Let p(v)=#earlier neighbors <=11. Set T={v:p(v)=11}, and donors D={u:p(u)<=9}. Starting budgets f=10, a standard Delete charges all later neighbors one. DeleteSave u→v saves exactly one later neighbor from this charge, legal when current f(u)>f(v), and all other budgets remain nonnegative. A complete sequence proves 11-list/DP coloring, stronger than ordinary 11.

Build bipartite graph T-D: donor u adjacent tight v and earlier than v; let i(u,v)=#neighbors of v appearing before u (0-based index of u among 11 earlier neighbors). Edge eligible iff

    p(u) < i(u,v).

If matching covers T, at each donor perform DeleteSave to its matched tight vertex; all other deletions ordinary. No donor receives a save and each tight receives exactly one. Immediately before a saved edge, f(u)=10−p(u), f(v)=10−i(u,v), legal by criterion. Budgets for each vertex decrease monotonically to 10−p(v)+1[v tight], nonnegative; therefore every operation legal. This is an actual all-order sufficient certificate. It works for ANY order with p<=11, harmonic gives such order at arbitrary original Δ. Matching-existence is the new unavoidability obligation, not automatic from clique restriction.

If a tight v has no eligible donor, all 11 earlier neighbors u_i (i=0..10) have p(u_i)>=i. Let A be those neighbors. Summed predecessor incidences from outside A are >=55−e(A). Since v+A biplanar order12, e(A)<=49, hence at least SIX external predecessor incidences. More generally a deficient Hall subset of T has only few candidate donors; need use actual earlier-neighbor geometry, not simply count potential supplies. This local obstruction occurs in both known 492 controls for some orders, so one-step matching alone not automatic.

## 2. More general order schemes and multi-save

For any proposed integer save choices (at most one beneficiary per deletion under standard weak degeneracy), exact conditions:
- let s_t(v) be incoming saves from vertices before step t;
- all vertices must end with p(v)−s(v)<=10;
- each selected u→v (u earlier) needs p(u)−s(u) < i(u,v)−s_u(v).
These are sufficient because budgets monotone, and necessary for this order. A donor with p=10 may receive a previous save and then save a p11 vertex at its last predecessor; extra resource can relay. Unlike simple matching, saves can help a non-tight donor.

For ordinary/list and even DP coloring, one may generalize operation to save any set W of later neighbors if

    f(u) >= sum_{w∈W}(f(w)+1).

Proof: among neighbors with actual list size exactly f(w)+1 (others can lose a color harmlessly), union of their forbidden corresponding colors has size at most the sum. u has at least f(u)+1 colors, choose one avoiding union. Other neighbors charged normally. All nonnegative budgets then imply list-colorability. This is a direct union-bound extension, not standard weak degeneracy for multi-save. For single-save f(u)>f(w) recovered. If assigning each tight vertex exactly one save and others none, donor u can save MULTIPLE tight v with sum costs (11−i(u,v))<=10−p(u). Thus a generalized capacitated assignment replaces unit matching. It cannot repair a zero-candidate vertex without relays/reordering; do not assume Hall from fractional capacity.

## 3. Targeted fixed-control calibration (ALL SIX verified)

Used ONLY the six existing known-colorable adversarial controls already stored in gallai_bootstrap_controls.json and bootstrap_P29_controls.json; not newly generated graphs, no lower bound. Four maxdegree13/15 controls: existing numerical harmonic rank order (ties reverse-min-degree) has exactly ONE tight budget each, covered by donor matching. Both 492-vertex all-low controls (exact plateau equal weights; arbitrary 11-degeneracy order) had only 2–4 tight vertices, one zero-candidate missing in best of 500 sampled reverse-min-degree tie orders. A targeted LOCAL TAIL search repairs those: keep forward prefix, explore legal standard Delete/Save steps solely on last 11 vertices (tbA, with original prefix donor saves) and last 14 (p78bar, ordinary prefix). No search over graph orders or new G. Exact memoized DFS calls 22,291 and 7,570 respectively.

Files:
- weak_rank_matching_initial_orders.json: best recorded rank and free orders + max matching info on each.
- replay_weak_rank_matching.js: exact maximum matching and local tail replay on those recorded orders; output independently rerun on hosted V8, matched all counts and tail calls.
- weak_deg10_controls_certificates.json: full legal removal order and saved neighbor (or -1) at each step.
- verify_weak_deg10_controls.js: separate sparse6 bit decoder, replay every legal save/deletion and verify nonnegative budgets; also constructs actual ordinary coloring via list updates and checks each edge. Fetched committed input/cert/code anew and ran on hosted V8; all 6 passed, audit weak_deg10_controls_audit.json.

Results (n, Δ, save count, actual greedy colors used):
tbA (492,12,8,9), p78bar (492,12,9,8);
opus_adv_s11 (89,13,1,7), opus_adv_s17 (89,13,1,8);
opus_m89c (89,15,1,7), opus_m89d (89,15,1,8).
All nonnegative budgets, all vertices removed, all edges proper. These graphs already known colorable; proves stronger list/DP-11 property of these SPECIFIC controls, NOT counterexample unavoidability.

## 4. Global target

Choose harmonic weights / rank ordering (prescribed slack can force arbitrary vertices' rank upper counts down), then either prove donor matching or legal save relay / local tail-style repair in EVERY actual critical graph. Need analyze tight vertices and their external predecessor incidences, triangular link geometry, criticality-specific color constraints. Finite control success is calibration only. It is a new all-order sufficient ordering formulation rather than increasing candidate size. Upper bound remains12.
