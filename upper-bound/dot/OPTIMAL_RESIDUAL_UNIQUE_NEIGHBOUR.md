# Optimal four-set residual: unique-neighbour charge rules out critical components exhausting R

29 Dec 2026, 19:10 UTC. **New all-order restricted reduction, hand proof.** Uses main Lemma 20 exactly (including no-low-K8), and non-Ore critical density. If H=K4, an optimal four-set residual R cannot itself be vertex-8-critical, and cannot be a disjoint union of such critical graphs. Previously main's Lemma 20 only bounded order of a critical R by44. Here derive n≤18 (single component), contradicted by established finite exclusion through22. More generally if q(H)=6|H|−e(H)≤21, R cannot be such a union. This does NOT assert general R must be a union or prove 11.

## Setup and notation
G smallest edge-maximal hypothetical counterexample, high graph H 4-colourable. Optimal four independent sets Y and residual R as in [main Lemma 20](../high-degree/FOUR_HIGH_VERTICES.md#lemma-20): minimize e(R), then |R|. Use z_d = number of vertices of R of degree d in R. All residual vertices low ambient degree≤12; d_R≤8, each sees all four colour classes in Y. Let b=z_8. Let Θ run over **all** components of low Y that contain a neighbour of a degree-eight R vertex. By main Lemma20(d,e), each such Θ:
- t=|Θ|, r≥1 common Θ-neighbours of the s≥1 R8 vertices attached to it, same neighbourhood for all s, those R8 form a clique.
- each such common neighbour has precisely three neighbours in Y, all other Θ vertices exactly four. Thus edges Θ→R =8t+r, and if e_Θ denotes edges Θ→H, then e_Θ=4t−r−2e(Θ).
- s≤6; r≤4. If r≥2, attached R8 vertex and its r common neighbours are in a single Gallai block (Θ connected after deleting it), a clique giving s≤7−r, or a long odd cycle with r=2,t≥4.
- Summing rs counts all edges between R8 and low Y. Let h8 and h0 be number of edges R8→H and (R−R8)→H. Then Σrs+h8=4b, because R8 vertices have exactly four Y neighbours.

Let X = R∪H∪(union of these Θ), D=6|X|−12−e(X)≥0 by biplanarity. Define
    σ_Θ=4t+(r+e_Θ)/2−rs,      σ=Σ σ_Θ.
Main Lemma20 bound already gives σ_Θ≥0. Direct edge count (edges incident to each Θ including internal ones =10t+(r+e_Θ)/2) gives exact identity
    D+σ+h0 = q(H)−12 + Σ_{d≤7}(6−d/2)z_d −2b.    (1)

## Charge every unique low Y neighbour
For a residual vertex v say y∈I_j is unique if v has only y in I_j. Lemma20(c) implies any set of residual vertices of degree≥6 in R for which some fixed low y is unique are pairwise adjacent (degree sum≥7). Together with y these are a low clique, so at most SIX such vertices, by no low K8.

For Θ, count unique-neighbour incidences from R7/R6 into Θ, weighting R7 incidence 1 and R6 incidence 1/2. A common neighbour u of its s R8 vertices already has s vertices in this unique-neighbour clique (R8 vertices have exactly one neighbour per colour), so there are at most 6−s additional R7/R6 vertices at u. Other Θ rows ≤6. Thus weighted count at Θ is at most 6t−rs. **This is at most 2σ_Θ**. Equivalently need rs≤2t+r+e_Θ. Check:
- r1, t1 e_Θ3, so RHS6≥s. t2, e_Θ≥8−1−2=5, so RHS≥10. t≥3 trivial RHS≥7.
- r2 in clique, s≤5 and rs≤10. t2 e_Θ≥8−2−2=4 gives RHS10; t3 e_Θ≥12−2−6=4 gives RHS12; t≥4 RHS≥10.
- r2 in long odd block, s≤6, t≥4. t4 e_Θ≥16−2−12=2, RHS≥12; t≥5 RHS≥12.
- r3, rs≤12; t3 e_Θ≥12−3−6=3 gives RHS12; t4 e_Θ≥16−3−12=1 gives RHS12; t≥5 RHS≥13.
- r4, rs≤12, t≥4 gives RHS≥12.
No extra hypothesis about R being critical used here.

For low Y vertex y OUTSIDE all counted Θ which is unique at some R7 or R6, Lemma20(b) gives d_R(y)≥8 or ≥7 respectively. Partition these extra vertices into types A (unique at an R7) and B (unique only at R6, not R7). Adding all k_A+k_B to X contributes at least 8k_A+7k_B edges to R⊆X, so
    2k_A+k_B ≤ D.
Each A has at most6 weighted unique-neighbour incidences to R7/R6; each B at most3 (all R6 weight1/2). Therefore total weighted unique-neighbour count of these extra Y rows ≤3D. Unique high neighbours contribute at most h0 (all counted in edges). Combining yields
    weighted unique count ≤ h0+2σ+3D ≤3(D+σ+h0).

Each R7 vertex has ≤5 Y neighbours and one in each of 4 colours, hence ≥3 unique colours. Each R6 has ≤6 Y neighbours, hence ≥2 unique colours; weighted count at least1. Thus
    3z_7+z_6 ≤ 3(q(H)−12 + Σ_{d≤7}(6−d/2)z_d−2b).  (2)
This inequality holds for ARBITRARY optimum residual R, not merely critical R. It uses no assumption on degrees of R outside critical members. In equivalent form:
    4b ≤ 3z_7 + (16/3)z_6 + Σ_{d≤5}(12−d)z_d + 2(q(H)−12).  (3)

## Exclusion of residual exhausted by critical components
Suppose every connected component of R is vertex-8-critical. Then min degree7, max8, a=z_7,b=z_8. Let m be number of components; m≥1 because otherwise G 11-colourable. None is K8, by Theorem16. By non-Ore argument in FIXED_OBSTRUCTION.md, even an edge-critical spanning subgraph of each component cannot be 8-Ore: last Ore composition forces degree≥10 while max8. Thus published Kostochka–Yancey non-Ore bound gives
    7e(R) ≥ 27(a+b)−13m,
or 2.5a ≤ b+13m.
From (3) with z_6 and lower zero:
    4b ≤3a+2(q−12).
Combine 2.5a≤.75a+.5(q−12)+13m, hence
    1.75a≤.5(q−12)+13m,
    |R|=a+b≤1.75a+.5(q−12)≤q−12+13m.
Each component is an unknown maxdegree8 low 8-critical graph, order≥23 by previous finite exclusions (and no Catlin graph). Therefore 23m≤q−12+13m ⇒ **q≥12+10m**. In particular H=K4 has q=18, impossible. For single critical component H=K4, inequalities give a≤9,b≤9 (integer), |R|≤18. This also rules out any H with q≤21 using finite order≥23. Even without the non-Ore correction, ordinary KY yields single H=K4 R order≤25 as noted.

## General residual surplus bound
If F is any induced 8-critical member in that optimum R, every vertex F has d_R≥7. Let n=|F|, s=#F-degree7 vertices having d_R8 (slack), a_F=#F vertices with d_R7, b_F=n−a_F. Non-Ore gives 3.5 n_7(F)≤n+13, hence
    4b_F−3a_F=4n−7a_F≥2n−26+7s.
Taking out contributions of F in (3) yields
    Σ_{v∈R−F} w(d_R(v)) ≥ 2n−26+7s−2(q(H)−12),
where w(8)=−4,w(7)=3,w(6)=16/3,w(d≤5)=12−d.
For H=K4 this is ≥2n−38+7s. In particular |R−F|≥ceil((2n−38+7s)/12); if R minimum degree7 then ≥ceil((2n−38+7s)/3). If F overlaps another critical member in same R, slack s≥7 by RESIDUAL_FIRST_RETURN_CUT, so ≥ceil((2n+11)/12), or ≥ceil((2n+11)/3) if min degree7. At n23 that is at least5 or19, respectively. The actual difficulty remains controlling these surplus R vertices; (2) gives a quantitative necessary condition rather than assuming R=F.

Scope: this strictly strengthens main Lemma20's limited critical-R bound into a contradiction, for q≤21. Other components and noncritical residuals, larger H, and universal bound all open. No new upper bound claimed.

## Local version on one critical member, mandatory exchange-tree boundary

19:13 UTC. Fix an induced 8-critical F⊆R with a intrinsic degree7 and b intrinsic degree8 vertices, n=a+b. Let Θ be only low-Y components attached to intrinsic F8. Crucially **every R8 vertex attached to one of these Θ belongs to F**: by Lemma20(e) it is adjacent to each intrinsic F8 vertex attached there; any such intrinsic F8 already has all eight R neighbours INSIDE F. Thus Σrs+h8=4b as before, where h8 counts F8→H. Also every outside R neighbour of these Θ has d_R≤7. For each common Θ neighbour u of intrinsic F8, any R−F vertex adjacent to u cannot have u unique in its I_j: Lemma20(c) would force adjacency to intrinsic F8, impossible. In particular a degree11 ambient R7 outside F cannot be such a neighbour (has exactly four Y neighbours, all unique).

Let X_F=F∪H∪Θ. Write z_Θ=e(Θ,R−F) summed over these components. Same edge count, now dropping exactly these outside edges, gives
    D_F+σ+h7 = q−12+2.5a−2b+z_Θ,     D_F=6|X_F|−12−e(X_F).
Here h7 counts intrinsic F7→H (includes F7 slack in R). Bound Θ unique-neighbour incidences of F7 ≤6t−rs≤2σ_Θ by same clique rule. Each intrinsic F7 has d_R≥7 and at least3 unique colours in Y (if slack, four). Let Z be set of low-Y vertices NOT in counted Θ that are unique at some intrinsic F7. Each d_R(z)≥8 by Lemma20(b), so if z_Z=e(Z,R−F), then adding Z to X_F gives 8|Z|−z_Z ≤6|Z|+D_F, i.e. 2|Z|≤D_F+z_Z. Their unique incidences toward F7 at most6 per vertex. Thus
    3a ≤ h7+2σ+3(D_F+z_Z)
       ≤3(q−12+2.5a−2b+z_Θ+z_Z).
Rearrange and use 2.5a≤b+13 ⇒ 3.5a≤n+13:
    e(Θ∪Z,R−F) ≥ 2b−1.5a−q+12
                 = 2n−3.5a−q+12
                 ≥ **n−q−1**.
In particular H=K4 q18 gives at least n−19 (≥4) edges from these *specific attached exchange-tree / sole-neighbour low vertices* to the surplus residual R−F. This is a cut condition independent of all other R vertices' degrees. If instead every vertex in F7 is tight (d_R7) then no R8 outside F can meet Z either: each such z∈Z has a tight unique F7 neighbour and outside R8 adjacency would also be unique at that high residue, Lemma20(c) forcing a forbidden F-to-outside tight edge. So in the all-tight case the entire charged boundary lands on R-degree≤7 vertices. If F also has no edges to outside, all-tight holds automatically.

This sharpens the main Lemma20 gap statement (which only addressed n8>26) even when F has 13..19 intrinsic high vertices. It does not close outside-neighbour cases; next combine mandatory boundary with first-return constraints and possible exchange partner selection. All estimates are hand derived.
