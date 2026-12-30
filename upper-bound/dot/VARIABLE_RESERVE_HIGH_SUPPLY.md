# Flexible one/two/three reserved colors for high supply and exact root masks

30 Dec 2026. Conditional on owner BK conjecture for maximum degree9,10,11,12 (as stated in owner preprint assumption). Extends MULTIPLICITY_SEED_HIGH_SUPPLY and GENERAL_HIGH_SUPPLY_CORE by NOT requiring exactly three seeded colors. This permits arbitrary H to trade smaller exceptional seed coloring against larger residual degree quotas. No order bound.

## 1. Exact variable-reserve degree criterion

Choose s∈{1,2,3} initial independent seed groups C_1,...,C_s in a proper induced exterior J of G, with prescribed ordinary seed subsets/I_j and masks F(u) of forbidden reserved labels, same compatibility conditions as MULTIPLICITY_SEED_HIGH_SUPPLY. Write n_j(u) actual number of initial seed neighbors. Extend sequentially maximally avoiding masks and later seeds. Every final residual u has degree at most

    d_J(u) − sum_j n_j(u) − #{j:n_j(u)=0 and j notin F(u)}.

If <=12−s for EVERY potential residual vertex, residual is original biplanar K9-free and BK gives <=11−s colors (Delta<=12−s≥9, using Brooks/smaller thresholds where needed), plus s reserved =11. Thus residual quota is 11 for s1, 10 for s2, 9 for s3. For sufficiently low max degree (<=11−s) use greedy/Brooks as needed. No high cardinality assumption. Masks requiring one absent reserved color at boundary after at least one D-neighbor deletion cost no extra ordinary degree budget beyond that contact, exactly as before.

A strongly sufficient root-batch criterion: choose arbitrary s-colorable induced subset C of original highs and retain high core K=H−C (not necessarily independent); delete D plus selected trimmed unique-root batch T avoiding designated common class C_z. For each remaining h in K require

    d_K(h)+lowRemaining(h) <=12−s.

This uses full multiplicity of high seed removals, independent of original high degree. If h misses some seed classes and not forbidden, can allow bonus for those guaranteed later losses. If h touches T and forbids reserved z, use exact formula; do not count losses from unavailable classes automatically. Root components without whole-block partition restore from common available label as before.

## 2. Variable high supply-good graph and root costs

For each unseeded high h let a_h count non-unique-root low contacts, r_h bound number of unique-root runs/components, c upper trim cost per actual selected union component. Then

    d_{H[K]}(h)+a_h+c r_h <=12−s

is sufficient. Existing s3 condition quota9 is only one member of family; s1 quota11 with independent seed core, s2 quota10 with bipartite seed core. If H 4colorable, previous three-class seed leaves one independent class; if choose s2, two unseeded high classes may have large bipartite internal degree, but if their mutual degree small enough this is less restrictive on low contacts. For larger χ(H) can use arbitrary high residual core, not whole-class requirement.

Define g_h=a_h+c r_h. For fixed s, a variable Lovasz quota partition of H into s independent seed classes and one residual K with d_K(h)<=12−s−g_h suffices. If g_h<=12−s and d_H(h)+g_h<=12 for all h, such partition exists by standard quota potential (total quotas +s >=d_H(h)); note latter condition independent of s. More useful may be to leave h with large g_h in one of selected seed classes, while high degree but small g_h retained in K with larger quota (s1/2). Need establish structural occurrence, not assume partition exists.

## 3. Ore-degree alternative stopping condition

For s∈{1,2,3} let d=11−s>=8. Instead of requiring residual Delta<=d+1 and BK, one may use published Kierstead–Kostochka/Rabern Ore-degree theorem (see [Ore-type versions of Brooks' theorem](https://kostochk.web.illinois.edu/docs/2012/jctb09k.pdf), and [KY Corollary/Theorem39](https://arxiv.org/abs/1209.1050)): if every residual edge xy has d_R(x)+d_R(y)<=2d+1, then no (d+1)-critical subgraph except K_(d+1) (within that critical graph min degree d, max<=d+1, degree d+1 independent). Biplanar no-K9 excludes K_(d+1) for d>=8. This gives an UNCONDITIONAL stopping criterion even without BK, especially when every maximum residual degree d+1 vertex has no edge to another such vertex. Ore criterion is NOT generally weaker than BK; it imposes extra restriction on high-degree residual edges; useful as a separate path, not replacing BK9.

More generally, if residual graph has some vertices above d+1 but every such vertex has only neighbors of degree too small to appear alongside it in a (d+1)-critical subgraph, one can iteratively discard them via d-degeneracy peeling (take actual d-core). In any hypothetical non-d-colorable residual, all vertices of witness have internal degree >=d; if every residual vertex of degree>=d+2 has <=d−1 neighbors with degree>=d, then no such vertex in witness, and BK applies to remaining witness (max<=d+1). This is a genuine relaxation of global max degree: highly connected hubs allowed if enough of their exterior neighbors become d-small. Can compute d-core after seed classes; any remaining high hub that falls below d later no issue. The mask quotas can be imposed only on surviving d-core candidates, but cannot assume ahead of time that degree peeling occurs.

## 4. Open

Main target remains unavoidability: find one variable-reserve high-core cover / root batch / low partial region in every counterexample. This framework broadens prior exact mask criteria and recognises low-core peeling, not new universal bound. In particular no theorem yet ensuring high graph residual after 1/2/3 seeds admits needed max-degree or Ore/peeling condition. Upper bound stays12.
