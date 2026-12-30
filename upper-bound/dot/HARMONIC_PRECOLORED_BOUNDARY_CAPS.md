# Harmonic capacities tailored to a precolored boundary (arbitrary degree)

30 Dec 2026. New all-order list/rank reduction using actual precolored vertices. In particular a fixed vertex or adjacent pair can be precolored and all its outside neighbors made strict rank-surplus with respect to their reduced lists. Does NOT prove global extension; tight obstructions can occur farther from boundary.

## 1. Variable capacity realization

Let graph J have positive real capacity a_v with e(J[X])<sum_{v∈X} a_v for every nonempty X. Choose small eps>0 preserving strict inequalities. Minimize convex logsumexp on z>=0 with linear term −sum(d_J(v)−(a_v−eps))z_v. Coercive by level-set integral of sum capacities minus e, as in CANONICAL_WEIGHT_SOURCES. KKT gives positive c with normalized load L_J(v)<=a_v−eps<a_v for all v. No degree restriction. Unlike exact prescribed loads, total capacities need not equal e.

## 2. Fixed single vertex and adjacent pair

Let P either a single vertex or adjacent pair in a biplanar graph G, properly precolored with labels from [11]. Remove P, J=G−P. Put d_P(v)=#P neighbors and a_v=6−d_P(v). For nonempty U⊆J, if |U∪P|>=3,

    e(U)+e(U,P) = e(U∪P)−e(P)
      <=6|U|+6|P|−12−e(P).

For |P|=1 this is <=6|U|−6; for adjacent pair <=6|U|−1. Single-vertex U with |P|1 checked directly. Thus e(U)<sum_U a_v, and all a_v>=4. Obtain harmonic weights on J with L_J(v)<6−d_P(v).

Every v has at most 11−2d_P(v) nonlower-weight neighbors (strict load). Its available list after frozen P has size >=11−d_P(v) (may larger if repeated boundary label, though adjacent pair distinct). So if v touches P, its number of nonlower neighbors is STRICTLY less than available list size. In a descending weight ordering, color such a vertex greedily regardless higher-neighbor labels. Every vertex touching both precolored endpoints has extra two-degree surplus. Only vertices anticomplete to P can be rank-tight for list size11. This holds no matter original d, order, H, or position of P (can include huge highs).

## 3. General small dense precolored set

For P nonempty, define rho(P)=6|P|−e(P), let alpha∈[0,1]. For U≥3,

    e(U)+alpha e(U,P)
      <= (1−alpha)(6|U|−12)+alpha(6|U|+rho(P)−12)
      = 6|U|−12+alpha rho(P).

Thus if alpha rho(P)<12 and capacities a_v=6−alpha d_P(v) pass the two SMALL subset checks |U|1,2 (direct actual d_P counts; ensure positive), obtain L_J(v)<a_v. In particular precolored clique K3 rho15: take alpha between 3/4 and4/5, singletons/pairs satisfy obviously (d_P<=3); every outside vertex touching >=2 of K3 rank-safe. K4 rho18: choose 5/8<alpha<2/3, universal contacts rank-safe, triple contacts near-tight. General safe criterion

    (2alpha−1)d_P(v)>=1

since nonlower count <12−2alpha d_P(v)<=11−d_P(v), list size>=11−d_P(v). For repeated precolored labels can use actual distinct forbidden count f_P(v), stronger when f_P<d_P, condition 2alpha d_P(v)>=1+f_P(v).

## 4. Actual palette-list weighted partition around P

Split [11] into palettes sizes sum11, let r_i(v)=#available labels at v in palette i after frozen P. Choose q_i(v)=r_i(v)/2+1/(2k) for k palettes. Sum q_i(v)=(|L(v)|+1)/2 >=6−d_P(v)/2. Minimize weighted internal edge potential minus vertex-dependent q_i(v)c_v (same single-move calculation). Own excess <= mean excess, so if L_J(v)<6−alpha d_P(v),

    L_i(v)< q_i(v) − (alpha−1/2)d_P(v)/k
           = r_i(v)/2 + [1−(2alpha−1)d_P(v)]/(2k).

If actual boundary contact satisfies safe criterion, then own load<r_i(v)/2, hence nonlower same-palette degree <=r_i(v)−1. For others alpha>=1/2 guarantees own load<r_i(v)/2+1/(2k), so nonlower count <=r_i(v) (k>=2). Now within each palette color in descending harmonic weight bands, treating equal weights as components with degree lists after earlier weights. A component containing one safe vertex or any strict upper slack can be colored by degree-list surplus, unless some earlier step failed. A nonGallai equal tier can be colored from degree lists anyway. Therefore any FIRST stuck component is a Gallai component of equal weight, all its vertices exactly r_i(v) upper-tight, and NONE touches P enough to be safe. In particular for singleton/adjacent pair P and alpha=1, every stuck component entirely anticomplete P and has uniform r_i (no boundary labels lost at all).

This is an all-order boundary localization mechanism. It DOES NOT mean if one colors or precolors P then J rank coloring necessarily extends: tight Gallai/singleton components farther away remain, and their higher neighbors may have incompatible palettes. Need global obstruction mobility/repair, not assume safe boundary enough. The utility is that an arbitrary precolored pair's whole neighborhood is protected even if high, and any local defect must move away from that pair. Can select P in or near actual known critical witness.

Universal upper bound remains12.
