# Small-surplus K4 all-return: eliminate K6 valley; reduce K7 valley to a 12-position local interface

30 Dec 2026. Follows STATIONARY_SMALL_SURPLUS_LOCALIZATION, full original high K4, all-return matching board, total surplus S=m+xrep<=12. This is an arbitrary-order structural reduction with bounded local interface forced by degree of partner y. No claim that all-return or S<=12 exhaust the original problem.

Recall U_y reachable ordinary y-neighbors, k=|U_y|<=12, auxiliary J=complement of G[U_y], z stationary count, a tight root count in U_y. Mixed stationary/root good set has z+a<=7. Each stationary w has at most2 unreachable low T-neighbors and at most2 nonneighbors in U_y under no-escape; tight u all low neighbors reachable. Unique non-y tight component A is K6 or K7, total A-to-U_y contact count t_A, each A vertex at most2 such contacts, joint boundary <=4 repeated positions in y-coloring. Exact charge

    S_U >= (11−k)k − (z+a) + 2e(J) − t_A
         >= (11−k)k −7 + 2e(J) − t_A.             (1)

## 1. K6 impossible

Every v in A=K6 has internal degree5, so high neighbor count >=3 (d_T=10, low boundary <=2). Minimum component surplus is12 (all6 roots, exactly3 highs, exactly2 U_y contacts each). Since global S<=12, equality forced: all A original degree11 roots, t_A=12, all other original low vertices have ZERO surplus. Thus S_U=0. By (1),

    2e(J) <= 19−(11−k)k.

A stationary w has 11 T neighbors, at most2 unreachable lows, zero high contacts (w original12 outside A) and <=6 A neighbors, hence k−1+6>=9 ⇒ k>=4. For 4<=k<=8 RHS negative; k9 RHS1 while e(J)>=3 from alpha<=6. k10 RHS9 (e>=9 exact), k11 RHS19 (e>=13), k12 RHS31 (e>=18); all contradictions. Therefore A cannot K6.

## 2. K7 only, with near-exhausted t_A, k11 or12

For A=K7, all vertices internal degree6, so h(v)=4−d_U(v) (actual highs). Let a_A number original degree11 A vertices. Exact component cost

    S_A = 28−t_A−a_A >=21−t_A,  t_A<=14, a_A<=7.

Combine (1):

    S >= (11−k)k +14 +2e(J)−2t_A.               (2)

For k<=6 can improve 7 in first inequality to z+a<=k. Stationary w has at most4 highs, <=2 unreachable low, <=7 A neighbors, so trivial k>=1 (need handle small k). No-low-K8 forbids ANY low boundary vertex complete to A=K7, so each q∈Q_A has <=6 A neighbors. For k<=2, t_A<=6k and with z+a<=k one gets S >= (10−k)k+21−2t_A >12. For k3, t_A cannot14: three boundary vertices occupy two repeated color groups of size1+2 (otherwise one repeated label -> only1 per A), and if every A vertex has two U contacts, singleton group member is complete to A, forbidden lowK8. Thus t_A<=13, and z+a<=3 gives S>12. For k4..8, (2) with e>=max(0,k−6) gives S>=14 (indeed k4:14, k8:14). For k9 need e>=4; elementary: if e<=3 on9 vertices and alpha<=6, must be matching of3 edges (any two sharing endpoint would give vertex cover<=2), which has induced 2K2+K1, impossible. Hence e>=4 and (2) >12. k10 exact e>=9 ⇒ S>=14. Therefore k11 or12 only.

- k11, e(J)>=13 ⇒ (2) forces t_A=14, e(J)=13. Equality in all budgets: a_A=7 (all A roots), z+a=7 (max mixed good candidate size), S_A=7, remaining cost S_U=5, all other surplus ZERO. All A vertices have exactly2 high contacts and 2 U contacts.
- k12, e(J)>=18 ⇒ t_A>=13. If t_A=13 then e(J)=18, a_A=7,z+a=7, S=12. If t_A=14 then e(J)=18 or19. For e19 require a_A=7,z+a=7,S=12; for e18, a_A+(z+a)>=12 (since full bound before subtracting these terms), cost leftover<=2 units from optimal.
Boundary Q_A has size<=4 with repeated color groups (each size<=2), row contacts at most1 in each group. If t_A=14, ALL A vertices hit two groups. Q_A must have size4 (two pairs) since a singleton group would touch all7 (lowK8). Each q touches <=6 A. If t_A=13, exactly one row has one U-neighbor, other6 have two; boundary may be size3 (one singleton group missed by unique one-contact row) or4. For any q1,q2 adjacent in G[U_y], no >=6 A vertices complete to both (lowK8).

For q original-degree11 in Q_A, its neighbors among original degree11 roots of A form either <=1 contact or COMPLETE to that root clique: else induced diamond from two linked roots and one nonneighbor in clique, inconsistent with original root induced Gallai forest. If A all7 roots, complete forbidden lowK8, so such q has <=1 A contact. This is additional necessary local filter.

This derives a genuinely bounded interface of A=7, U_y=11/12, independently of total graph order, in all-return low surplus S<=12. Exact local check underway using complement enumeration and Q contact/root flags; report separately after verification. Even full exclusion only forces an escape or matching reduction in this K4 low-surplus setting, not automatic termination of escape sequence or general H proof. Universal bound remains12.

## Initial exact local necessary-condition probe (09:59 checkpoint)

[probe_stationary_k7_all_return.js](probe_stationary_k7_all_return.js) uses the alternate complement enumeration (all optional O-edge subsets) and tests necessary interface conditions: alpha<=6, no 2K2+K1, mixed good set multipartite restrictions, stationary complement degrees/neighbors, U original root/d12 choices, two repeated-color Q groups (size<=2 each), A contacts t=13/14 as mandated, no common-6 low clique extension to adjacent Q pair, exact minimum high incidence and root surplus, and ordinary root Q-to-root-A all-or-at-most-one Gallai contact restriction. Root choices in A explicitly explored. It does NOT impose all page embedding/critical palette constraints, so any feasible result is only a possible local relaxation.

At k=11,e(J)<=13 it returned NO feasible interface: row layouts r4=3 (3 optional graphs), r5=30 (466), r6=322 (3278). This is one implementation only, **needs independent replay before treating as certified exclusion**. At k=12,e<=19 run was manually stopped at the reporting/research-cycle boundary, no conclusion (UNKNOWN). Need improve pruning/canonical dedup and independent verifier. This local probe size is rigorously forced by previous arbitrary-order reduction under K4, all-return and S<=12; it is not a generic candidate graph order search. Upper bound remains12, and even exclusion of both local cases would only force escape/repair, not termination or arbitrary H.
