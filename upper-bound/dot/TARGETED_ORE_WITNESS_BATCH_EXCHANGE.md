# Targeted Ore-witness exclusion and batch cross-palette contact

30 Dec 2026, 14:25 UTC. All-order consequences of ORE_PALETTE_WITNESS_FORESTS and AMPLIFIED_HARMONIC_SLACK_FORCED_RANK_SEEDS. No new finite graph enumeration.

## Exact local targeting

At a weighted optimum with the three quotas q3=13/8, q4=q4'=35/16, write sigma_v=12-2 L(v)>0. The assigned deficit delta(v) is the maximum of the three palette deficits, whose sum is sigma_v/2. Therefore

    delta(v)>=sigma_v/6,
    sum_{v in W} sigma_v < 6 s(W)

for any witness W, with <= instead of < permissible if all exterior same-palette contacts vanish and own deficits equal sigma/6. More precisely sum sigma_v <=6s(W); a strict marked lower bound will suffice below. This follows from exact witness load conservation: sum delta(v)<=s(W).

Use the established harmonic marking theorem: for integer target m_v>=0, sum m_v<=23, every nonempty cut f(X)>m(X) (automatic under the cardinality/pair assumptions in AMPLIFIED_HARMONIC_SLACK_FORCED_RANK_SEEDS), weights can be chosen with L(v)<6-m_v/2. Then every actual witness necessarily satisfies

    sum_{v in W} m_v < 6 s(W).

Thus the marks needed to *exclude* a witness containing that entire marked mass are

    4-Ore order       4  7 10 13
    ceiling(6s)       3  3  2  1
    5-Ore order       5  9 13 17
    ceiling(6s)       6  5  3  2

In particular an arbitrary designated vertex with m=6 cannot lie in ANY bad palette witness. Any three arbitrary vertices can simultaneously be made witness-free (m=6 each, total18 and strict cuts), no hypothesis on their degrees. Seven designated vertices m=3 (total21) exclude all 4-Ore witnesses from intersecting them, and all large (n>=13) 5-Ore witnesses. For any specified vertex set X of size <=23, m=1 on X excludes witnesses with sufficient intersection with X. This is a theorem for arbitrarily large original graphs; it constrains actual optimal partitions obtained after adapting the harmonic weights.

It does not eliminate witnesses at unknown other locations. In particular, choosing marks on old witnesses and recomputing weights can shift witnesses, so extension of this local action into global termination is still open. Total mark supply is constrained by global Euler slack, which may be constant24 even at enormous order.

## Batch simultaneous interchange

Let i,j be distinct palettes and X subset palette i, Y subset palette j. Swap all vertices of X to j and all Y to i simultaneously. Let M(v,t) be single-move cost as defined in ORE_PALETTE_WITNESS_FORESTS. Exact change is

    sum_{u in X} M(u,j) + sum_{v in Y} M(v,i)
    +2 w(E(X))+2 w(E(Y))-2 w(E(X,Y)).

Internal edges within X or within Y were subtracted twice by the individual moves but are preserved after the simultaneous swap; cross edges between the two sets were added twice individually but remain cross edges. All other edges pay exactly one or zero changes. Consequently for nonempty X union Y,

    2 w(E(X,Y)) - 2 w(E(X)) - 2 w(E(Y))
       < 3 sum_{v in X union Y} c_v delta(v).

For independent X and Y, this is a weighted bipartite contact budget. In particular take X,Y independent representative sets of any family of witnesses from each respective palette, possible by the within-palette forest theorem, even with two allowed choices per witness. The entire selected cross-contact set must pay from actual endpoint deficits, each contributing just once regardless of its degree. This is stronger than summing the individual-edge inequality around a star.

A useful scale-free consequence: if all selected endpoints have weights in [c,Rc] for some c>0,R>=1, then every edge has weight>=c/2 and the vertex cost is <3Rc delta(v). So the number of cross edges between independent X,Y is <3R sum(delta(v)), which in turn is <=3R times the sum of witness slacks if each selected endpoint lies in a distinct witness (sum of all selected deficits in a witness is <=s). No assumption on number of witnesses. If the chosen endpoints all have delta<=epsilon, the cross graph between them has hereditary average degree <6R epsilon, as every subset is again an independent pair. This gives an actual sparse cross-contact graph at bounded relative weights, not just an estimate on individual contacts.

For all endpoints at equal weight, if delta<=1/6 the graph is a forest (strict e(V)<|V| for all subsets); if delta<=1/12 it is even a matching plus isolated vertices (three vertices incident to two edges would violate e<|V|/4, and indeed any edge impossible since two endpoints have sum delta<=1/6 and 1<3sum delta is necessary). For general bounded ratio R, delta<=1/(3R) suffices for a forest, and delta<=1/(6R) forbids any edge. These are conditional sufficient graph properties of independent representative choices, not assertions that ratios are globally bounded.

## Alternative unbalanced quotas

We can simplify the 3-palette further while keeping the entire same-palette witness forest structure:

    q3=8/5, q4=q4'=11/5.

By same KY computation, k=4 non-Ore n<5, impossible; Ore n<10 so n=4,7 only, slacks 2/5,1/5. For k=5 non-Ore n<10: n5 K5; n6 complement matching rules out e13 at quota13.2; n7 lower ceil(15.25)=16 >15.4; n8 ceil(17.5)=18 >17.6; n9 ceil(19.75)=20 >19.8. Ore n<25 so n5,9,13,17,21, slacks 1,4/5,3/5,2/5,1/5. Because the density bound is strict, even s=1 cannot allow an additional induced edge.

Here 4-Ore proper intersection bound as before; for 5-Ore use d=1/20 and 2b-a=1/4, |union|>=6 yields negative. Thus witnesses remain disjoint, 3-palette witnesses anticomplete, both 4-palette inter-witness multigraphs forests (strict <m even when some s=1). The tradeoff is a simpler 3-palette at cost of slightly larger 5-Ore witness orders. This can enable direct layout analysis of the 4-Ore class (only K4 and a single Ore composition of two K4) without changing the all-order nature of the reduction.

Universal 11-color proof still open. Next objective: simultaneous exchange/reinsertion for all witness forests, exploiting the true normalized deficit budget and independent cross-contact graph, or connect forced marks to a canonical actual counterexample witness that cannot move arbitrarily.
