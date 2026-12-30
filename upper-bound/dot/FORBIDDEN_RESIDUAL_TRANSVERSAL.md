# One-extra-residual-color repair via forbidden critical-support transversal

30 Dec 2026, 03:36 UTC. A direct coloring bridge for the four-set optimum residual programme; no BK or graph-order hypothesis. Complements CRITICAL_SUPPORT_OPTIMALITY, FIXED_BOARD_CRITICAL_SUPPORT and main Lemma20, and uses actual 8-colorings rather than only counting critical members.

Let G be hypothetical min non-11-colorable, original high graph 4-colorable. Let Y=I_1∪...∪I_4 four independent sets containing all highs, residual R=G−Y with Δ≤8 and no K8 (in particular optimal/maximal sets). For ANY proper 8-coloring of R, at least one vertex in EACH I_j must see all eight R colors: otherwise color the other three I classes with three reserved new distinct labels, and each vertex of this I_j independently with an available one of R's eight colors. All proper, 11 total, contradiction.

For fixed j define B_j={u∈I_j:d_R(u)≥8} and T_j=N_R(B_j). Only vertices in B_j could see all eight colors. We get:

**Forbidden-transversal criterion.** If there is an independent S⊆R−T_j such that R−S is 7-colorable, G is 11-colorable. Indeed color S with the eighth R color, other residual with seven. No u∈B_j meets S, so misses eighth color; d_R(u)≤7 for every other u∈I_j, so misses some one of eight. Color I_j individually from missing residual colors, other three independent sets the reserved colors.

Thus in a counterexample NO such independent set exists, for every j. Equivalently no independent subset of R−T_j hits ALL induced vertex-8-critical members of R (since absence of any implies 7-colorability, R itself ≤8-colorable by Brooks plus no K9). A sufficient degree-only condition would be an independent subset of R−T_j dominating every R-vertex of degree8: residual maximum degree≤7 and no K8, so Brooks gives seven. For t=4 and arbitrary order this is an actual graph-independent-set target, not another finite F classification.

Consequences:
- If R itself vertex-8-critical, every vertex v of R must lie T_j for each j, since R−v 7-colorable. More generally if R has a unique induced critical member F (other R components or overlap-free noncritical material allowed), then F⊆T_j for each j.
- If every 8-chromatic component is itself critical and each has a vertex outside T_j, pick one from each (independent because components disjoint), contradiction. Thus at least one such F lies entirely in T_j for each j. Its vertices need high-row neighbors in all sets (the particular F can depend on j).
- For general overlapping members, choose maximal independent S of R−T_j. Every residual v outside T_j loses >=1 neighbor or is itself S; every degree8 vertex left in R−S lies in T_j and has no S neighbor. An induced 8-critical member of R−S still exists; its intrinsic degree8 vertices must lie in T_j, and any intrinsic degree7 vertex outside T_j has lost at least one original residual edge to S. This gives a way of selecting critical supports with a new boundary restriction while keeping original optimal four-set board fixed.

Under main Lemma20 every intrinsic F8 v sees each I_j uniquely, with low unique neighbor necessarily d_R=9, so above restrictions mainly constrain high neighbors and intrinsic F7/slack/exterior vertices. Need exploit H incidence budgets / fixed-board exchanges to force independent transversal avoiding T_j, not assume it. This criterion is a new possible unavoidability route, not yet universal proof.
