# Low-surplus K4 all-return matching: any non-partner tight valley is mandatory and tiny

30 Dec 2026. All-order reduction with independently verified bounded LOCAL complement lemma (not graph-order scan). Full original high K4 and S=m+xrep high-low surplus budget. Matching board T=S_seed+x from FOUR_HIGH_RESIDUAL_MATCHING / MIXED_STATIONARY_ROOT_CANDIDATES (min residual edges first admissible), partner y. Assume no reachable stationary escape to another partner, so all stationary candidates Z adjacent y. Also assume no actual matching-reducing or same-edge preserving partner escape when swapping y with a unique-color stationary nonneighbor (otherwise use that move). We aim rule out hypothetical all-return trap.

Let U_y be all reachable ordinary vertices within N_T(y): all stationary Z plus reachable tight y-neighbors Y. Let k=|U_y|, z=|Z|, a=#original degree11 vertices in Y. Mixed good candidate theorem gives z+a<=7 (all these have only y outside T). Let A_total be all reachable tight ordinary NOT adjacent y. They form Gallai components A_i with each vertex d_T10, <=2 ordinary boundary neighbors, and at most4 boundary ordinary positions per component, by STATIONARY_TIGHT_TWO_CONTACT_BARRIER. All remaining boundary neighbors high (<=4).

## 1. Local complement obstruction valid at arbitrary U_y choices

Let J_aux=complement of G[U_y]. Since y is low and adjacent all U_y, no-low-K8 implies alpha(J_aux)<=6. Also J_aux contains NO induced 2K2+K1: complement of such five vertices together with universal low y is E2*E2*K2, d1-choosable by Cranston-Rabern arXiv:1203.5380 Corollary4.11, forbidden induced original-low patch. (The d1 bound is safe even if some vertices degree11, whose lists are larger.) This also excludes induced 3K2. These constraints are independent of the size/shape of rest of G. k<=12 original degree y.

Exact local lemma: for graphs J_aux of order k and alpha<=6, induced 2K2+K1-free,

    k=10: e>=9,
    k=11: e>=13,
    k=12: e>=18.

Proved by [verify_stationary_sparse_complements.js](verify_stationary_sparse_complements.js) and independently [verify_stationary_sparse_complements_alt.js](verify_stationary_sparse_complements_alt.js), [audit](stationary_sparse_complements_audit.json). Budget e<=8,12,17 respectively. Exhaustive but LOCAL graph of at most12 vertices forced by original degree12 partner, not whole graph-order exclusions. Coverage: choose maximum independent set I of size r<=6, >=ceil(k²/(2e+k)) (Caro-Wei or greedy random permutation expectation); remaining s=k−r vertices represented by their NONEMPTY N_I row masks. Row order sorted by size; quotient column permutations preserving previous rows via equivalence classes, choose first j columns in each class for each new row; covers every weighted row layout by renaming. Mandatory O-edges: pair rows with union size<2 must adjacent by I maximum (else 2 for1 exchange); incomparable rows whose union NOT all I must adjacent (otherwise 2K2+K1 on two row vertices, one private I-coordinate each, plus uncovered I vertex). Count these edges, prune cost plus minimum remaining cross sizes. Primary then branches only on missing O-edge within an independent set of size r+1 or an induced 2K2+K1, because any extension must add such edge. Alternate generates canonical rows using per-column bit-signature rather than carried partition and enumerates ALL optional O-edge subsets within budget, direct induced-motif test, direct independent-set check, independent of witness branching. Both agree exact layouts 12/125/2343 at k10/11/12, no residual; primary 20/313/9206 search nodes, alternate 28/1042/136875 optional graphs. This is a fully checkable local lemma, not novelty claim about general forbidden-subgraph extremal theory.

## 2. No A_total is impossible when S<=16

Suppose A_total empty. Tight u∈Y has d_T=10 with all low T-neighbors in U_y, hence h(u)=11−k+d_J(u) where h(u) actual high contacts. Stationary w∈Z has d_T=11 and <=2 unvisited low T-neighbors, so h(w)>=10−k+d_J(w). Each original12 high contact contributes to m, root repeat contribution at least h−1 (even h=0 safe weak bound). Thus

    S >= (11−k)k − (z+a) + 2 e(J_aux)
      >= (11−k)k −7 + 2 e(J_aux).

A stationary w exists (x); with <=4 highs and <=2 unvisited, it has >=5 U_y neighbors, so k>=6. For 6<=k<=9, alpha<=6 implies e(J_aux)>=k−6 (vertex cover <=e), giving S>= (13−k)k−19 >=17. For k10/11/12 exact lemma gives S>=21/19/17 respectively. Therefore if S<=16 **some reachable tight low NOT adjacent to y must exist unless an escape/matching reduction already exists**. This is an actual small-surplus all-order occurrence of non-partner valley, not just possibility. Arbitrary graph order and high degrees.

## 3. Under S<=12 the mandatory A_total is exactly one clique K6 or K7

For any non-y tight component A (after excluding y-neighbor tight vertices), each v has d_T10, at most2 low boundary T-neighbors (two repeated labels y), and high contacts h(v)=10−d_A(v)−l_v with l_v<=2. Original low root surplus >=h(v)−1, low12 cost h(v). Thus

    S_A >= sum_(v∈A)(h(v)−1) >= 7|A|−2e(A)
        = 7+sum_(blocks B of A)[7(|B|−1)−2e(B)].

Clique block K_t charge (7−t)(t−1): K7=0, K6=5, K5=8, K4=9, K3=8, K2=6. Odd cycle length>=5 charge 5L−7>=18. Each component costs >=7, so if S<=12 at most one A. For that component only K7 blocks and possibly ONE K6 allowed (total block charge<=5). Distinct K7 cannot share vertex (internal degree12>d_T10), K7+K6 cannot share either (11>10), no bridge allowed by cost6. Hence A must be SINGLE clique K6 or K7. This is a rigorous bound on the whole reachable non-y portion even if original G arbitrarily large. If S<=11 then only K7. If S<=14, at most two components (two K7 singles when exact14), and one-component case also permits one bridge joining two K7 or single K6/K7 (charge<=7). Other blocks K5+ cost>=8 forbidden. This classification uses analytic Gallai block charge, not enumeration of valley lengths.

For S<=12 and A=K6, every vertex root11 with exactly3 high contacts and exactly2 low boundary neighbors, since min cost2 per vertex attained, and all other original low vertices have zero surplus (no degree12-to-high contacts; any other root has <=1 high neighbor). A=K7 uses at least7 surplus and each low has >=2 high contacts, more if <2 low boundary neighbors. All vertices in A nonadjacent y by definition. Every low boundary position in U_y belongs to common <=4 repeated neighbor positions at y, each A row meets at most2 distinct repeated colors. If A=K7 and all t_v=2, Q_A must contain 4 positions, two of each repeated color: with one shared singleton color position all seven A would adjacent same low boundary vertex, giving forbidden all-low K8. If A=K6 and all roots, Q_A size2 also impossible: both complete A, if adjacent all-low K8, if nonadjacent E2*K6 with every clique member root extra list, d1 mixed lemma4.53 colors. Thus Q_A size>=3.

More generally if A nonempty with L=|A|, e_A from Gallai and t_A=e(A,U_y), then joint charge

    S >= (11−k)k−7+2 e(J_aux)−t_A + [9L−2e(A)−t_A].

For S<=12 reduce to one 6/7 clique, only up to4 U_y boundary positions, each A vertex <=2 such contacts. This gives small exact local interface for further geometric/seed-color analysis; avoid double count if both root/high costs reused in other arguments. The finite local remainder is now DERIVED from arbitrary-size full graph and all-return/small-surplus hypotheses, not a scan of bounded candidate graphs.

No claim this eliminates the all-return case with A present, or ensures an escape sequence terminates, or handles arbitrary high H0. Universal bound stays12. Next use exact K6/K7 boundary and surplus exhaustion to rule out remaining all-return configuration, then actual board movement or alternate activation.
