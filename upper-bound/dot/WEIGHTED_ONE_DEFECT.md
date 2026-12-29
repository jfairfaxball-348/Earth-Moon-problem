# Arbitrary high-degree graphs: weighted one-defect localization

29 Dec 2026 20:37 UTC. **New arbitrary-order proof route**, independent of 4-colourability of the high graph and of any finite classification of 8-critical graphs. Localizes an optimally chosen one-conflict 11-colouring to an edge with endpoint degrees (11,11), (11,12), (12,12), or (11,13), even if maximum degree is unbounded. The unresolved task is repairing that single defect using biplanar geometry. This is a reduction, not an 11-colouring theorem.

Motivation: Grzesik, Kopfová, Kucheriya, Li, Prorok, [Proof of the mad conjecture and its coloring applications](https://arxiv.org/abs/2610.04645), Lemma 5 and the weighted partition potential. Their 2026 preprint proves a general mad partition theorem. We use its underlying weight idea; proof of the weight existence below is included independently rather than relying on their Bradley–Terry import. No claim of priority for weighted potentials.

## 1. Existence of positive weights of normalized load <6
Let G be any finite graph with mad(G)<12. For connected nontrivial G choose q with mad(G)/2<q<6. A flow from edges (unit per edge) to endpoints with vertex capacity mad(G)/2 is feasible: min-cut corresponding to X⊆V has capacity at least |E|−e(X)+(mad/2)|X|≥|E|. Perturb the resulting shares toward 1/2 so they are strictly between zero and one, preserving total allocation to each vertex <q. Write allocated amount to v on uv as p_{uv}∈(0,1), p_{uv}+p_{vu}=1, ℓ_v=Σ_{u~v}p_{uv}<q.

To realize those vertex totals by positive weights, set c_v=exp(s_v) and minimize
    F(s)=Σ_{uv∈E} [log(exp(s_u)+exp(s_v))−p_{vu}s_u−p_{uv}s_v]
with allocation convention chosen so desired incoming load at v corresponds to derivative complement: equivalently use coefficients (1−allocated_to_u) on s_u, (1−allocated_to_v) on s_v, i.e. p_{uv}s_u+p_{vu}s_v when p_{uv} is allocated to v. **Use this latter coefficient convention**. The convex function is invariant under translation of all s. On Σs_v=0 it is coercive for connected G: each summand ≥min(p_{uv},p_{vu})|s_u−s_v|, so bounded objective bounds all edge differences, hence all s via connectivity and normalization. A minimizer exists. Gradient zero (sum of derivatives zero, Lagrange multiplier zero) yields Σ_{u~v} c_v/(c_u+c_v)=d(v)−ℓ_v, or
    L(v):=Σ_{u~v} c_u/(c_u+c_v)=ℓ_v<6.
Do per connected component; isolated trivial. Define symmetric positive edge weight w(uv)=c_uc_v/(c_u+c_v).

## 2. Minimum monochromatic weight in an 11-colouring (not necessarily proper)
Let G be hypothetical 12-vertex-critical biplanar graph, so min degree≥11, mad<12. Choose any assignment of 11 labels minimizing Φ=Σ weights of monochromatic edges; finite. If Φ=0 solved. For any vertex v, local recolouring minimality implies its same-colour normalized load is ≤ load in each other colour, so is <6/11. For a monochromatic edge xy, both endpoints contribute their opposite weight fractions, each <6/11, and they sum1. Hence each >5/11. In particular defect edges form a matching (two at a vertex would already exceed 10/11).

But in the critical setting much stronger: let m=min_v c_v, and choose v attaining it. Since every term of L(v)≥1/2, d(v)<12, hence d(v)=11. Colour G−v properly with eleven colours; all eleven appear exactly once on its neighbours because G not 11colourable and d(v)=11. Some neighbour u has c_u/(c_u+c_v)<6/11 by L(v)<6. Assign v that neighbour's colour. This assignment has exactly one defect and Φ<6m/11. Every edge weight≥m/2, so global minimum assignment has EXACTLY ONE defect edge xy (two defects cost ≥m). Moreover
    w(xy)<6m/11
forces both c_x,c_y<6m/5: since other endpoint≥m, w≥m c_x/(m+c_x), etc. Thus from L(x), every neighbor contributes ≥m/(m+c_x)>5/11; d(x)≤13, and d(y)≤13. **No degree≥14 vertex is incident to a defect in a globally weighted-optimal assignment, independent of degree distribution of G.**

## 3. If a degree13 vertex is involved, its mate has degree11
Suppose d(x)=13. Then L(x)≥13m/(m+c_x)<6 gives c_x>7m/6. From w(xy)<6m/11 we get c_y<42m/41 (solve at c_x=7m/6; upper bound decreases as c_x increases). Thus d(y)≤12, since 13 neighbours would require c_y>7m/6.

Suppose d(y)=12. All 11 colours occur on its neighbours (otherwise recolour y to available colour, reducing Φ). Thus exactly one colour repeated twice, ten singleton colours, and its own colour appears only once (sole defect xy). For any singleton-colour neighbour z of y, recolouring y to z's colour would create only that defect (and remove xy), hence w(yz)≥w(yx), equivalently c_z≥c_x. The two remaining neighbours have weights at least m. Therefore
    L(y) ≥ 10 (7/6)/(7/6+42/41) + 2/(1+42/41)
          > 6,
contradiction. So d(y)=11. The defect degree pairs are exactly restricted to (11,11),(11,12),(12,12),(11,13); this says those pairs are possible candidates, not that any counterexample exists.

## 4. Kempe and weighted consequences, direct all-order target
In every globally optimal assignment there is only its single monochromatic edge xy. For each other colour j, the two-colour component on colour j and the common colour of xy must contain an x–y path avoiding xy: otherwise swap those two colours on one component after deleting xy, making xy proper without creating any other defect, impossible. Such path is alternating, since xy was the only defect. Therefore ten distinct colour-specific alternating paths (can share vertices of the common colour), with one defect joining endpoints of degree≤13 in any hypothetical counterexample. At a defect endpoint, every singleton-colour neighbour has weight at least that of the opposite endpoint (same local recolouring argument), and both endpoint weights within 20% of global minimum.

This gives a concrete independent all-order proof obligation: use the TWO PLANAR LAYER decompositions and the fact that the sole defect is localized to these four endpoint degree patterns, plus its ten alternating paths and weighted local inequalities, to repair it. Earlier rStation edge-neighbourhood recolouring methods and repo PROPOSITION 19 concern related local structures, so compare before claiming novelty. Merely proving it for bounded-order graphs would not suffice. Note that the alternating-path constraint by itself is too weak: planar theta on x,y plus ten distinct-colour common neighbors and edge xy has all ten paths and degree11 endpoints, but neutral recolourings of interior low-degree vertices can free a colour. Need exploit global criticality/optimality and geometry, not just the existence of paths.

This route handles arbitrary high-degree graph H directly, including χ(H)>4. It is distinct from merely classifying low Δ8 residual members. No proof that the remaining four local degree patterns are always repairable yet.
