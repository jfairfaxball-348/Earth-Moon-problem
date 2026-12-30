# Amplified harmonic slack with element copies: force chosen targets into rank-reserved colors

30 Dec 2026. Generalization of EXACT_PRESCRIBED_HARMONIC_LOAD_SLACK to multiple units at the same vertex. This permits forcing selected original vertices into s-color reserve while retaining harmonic rank domination of every survivor at arbitrary original degree. Exact cut-based all-order construction, no BK needed.

## 1. Amplified target vector

Let f(X)=12|X|−2e(X), D=f(V)=24+2b, canonical root-only sigma^0 as before. Prescribe nonnegative INTEGERS m_v (nonzero at a finite set of targets), with

    sum_{v∈X} m_v < f(X) for all nonempty PROPER X⊂V,
    sum_v m_v <= D.

In particular sum m<=23, each m_v<=11, and m_u+m_v<=21 on adjacent pairs (or <=23 nonadjacent given sum bound) SUFFICE because f(X)>=24 for |X|>=3, f(singleton)=12, f(adjacent pair)=22, f(nonadjacent pair)=24. This is a local test plus total, no bound on graph order. More general target vectors can be feasible.

Form ground of ELEMENT COPIES: one root copy per original root (for canonical fractional witness) plus m_v prescribed target copies at each marked v, distinct from root copy even if v root. For subset A of copies, constraint for X⊆V counts ALL copies whose associated vertex lies in X; modular count, submodular f. Same augmentation/tight-union proof gives matroid, rank D by canonical root copy vector, and rank formula

    r(Y)=min_X [f(X)+|Y outside X|]

for any ground subset Y (outside refers to associated vertex). Let T be set of all prescribed copies. Its strict proper inequalities above apply. Exact saturation argument from previous file works verbatim: for each proper X, take Y=all copies outside X union T, rank(Y)>=D−f(X)+1+|T inside X| by submodularity on X,Z and strict |T inside X∩Z|<f(X∩Z); if disjoint use canonical strict/nonempty cut as before. Extend T to full base slack on X and average, obtaining aggregate sigma>=m, sum D, all proper cut inequalities strict. Canonical root copies plus target copies give possibly sigma_v>1 at roots; that is FINE for load realization, but divergence may turn them into sinks, not the previous unit source routing.

Convex log-sum-exp realization gives c>0 with

    L(v)=6−sigma_v/2 <=6−m_v/2.

If sum m<D, choose infinitesimal strict positive sigma everywhere plus strict increments on each prescribed target by shifting from surplus sigma−m elsewhere, using positive margin of all proper cuts. Then **L(v)<6 everywhere and L(v)<6−m_v/2 on every marked vertex**. This perturbation can lose integer interpretation (not needed for rank coloring). Feasible min margin exists on each finite graph, no claim uniform in size.

## 2. Force targets into s rank-reserved colors

Choose global max exponential-in-c-rank proper induced s-colorable S (or s successive rank-max independent sets). Every surviving vertex has a nonlower neighbor in every selected label => at least s neighbors weight>=c_v. Such neighbors contribute at least s/2 to its load. Therefore any v with m_v>=12−s under STRICT perturbation is impossible in R: L(v)<s/2. If m_v>12−s strict perturbation not needed for forcing v itself, although load<6 elsewhere useful.

Examples within total<=23:
- s=3, m=9 on TWO arbitrary vertices (total18) -> both forced S and every survivor retains rank domination. Can use strict version; m=10 each also works nonstrict.
- s=4, m=8 on TWO, similarly. 
- s=6, m=6 on THREE (total18).
- s=8, m=4 on FIVE (total20).
- s=9, m=3 on SEVEN (total21); choose any seven high/other vertices, all forced into nine reserved colors, residual still upper-degree<=2 and mad<3 independent maxdegree.
- s=10, m=2 on ELEVEN (total22), residual forest upper<=1.
Prescribed set must obey submodular strict conditions; these displayed cases total<=23 and singleton/pair constraints true. If targets contain a clique larger than s, this cannot happen for feasible vector: e.g. s2 would require m10 each, three targets total30>23. No contradiction of ordinary chromatic limitations.

This is different from just seeding targets by fixing their labels then maximizing independent sets, which may destroy rank domination for their remaining neighbors. Here harmonic weights are tailored to make target removal mandatory under rank optimization, retaining all residual density/upper-order bounds.

## 3. Strict palette load targeting

Similarly amplified slack targets can give marked vertices load well below their palette half-degree budget. In weighted Lovasz optimum q_i=sum6, own excess <=(L(v)−6)/k. Thus if marked m_v>=k·(2q_i−r_i), strict perturbation gives L_i(v)<r_i/2, i.e. cannot be min-weight vertex of a (r_i+1)-critical witness in that palette. If marking every vertex of a particular small critical witness with sufficient total target, that witness cannot persist as monochromatic palette at any optimum. Still no all-size theorem saying one can target every possible witness with slack budget, and no monotone reoptimization argument; other witnesses can emerge. See HARMONIC_WEIGHTED_PALETTE_BOUND.

No universal proof; this is a new concrete slack allocation/forcing mechanism applicable to arbitrary degrees/orders. Main target integrate with actual seed choices and eliminate residual odd cycles or bounded palette critical witnesses uniformly. Upper bound remains12.
