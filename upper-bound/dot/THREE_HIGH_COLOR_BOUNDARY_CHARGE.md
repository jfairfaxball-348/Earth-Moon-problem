# Three-color high boundary coverage charges stationary fan rims

30 Dec 2026, 03:02 UTC. Uses the conditional BK9 high-color coverage conclusion in [FREE_REGION_EULER_POTENTIAL.md](FREE_REGION_EULER_POTENTIAL.md), and [HUB_SATURATED_FAN_LOCKS.md](HUB_SATURATED_FAN_LOCKS.md). Conditional only on the owner's BK9 assumption; no order restriction, and all degree counts explicit.

Let D be a stationary saturated private-fan macro, h its high rim hub, f=q_h+1 wheels, R the total number of private path rim vertices (R>=3f). Each such rim v has original degree12 and exactly THREE internal neighbors in D (full wheel spokes and its two rim cycle neighbors, one may be shared h). Thus exactly9 distinct exterior neighbors. Assume exterior original highs H_out are 3-colorable, with fixed classes C_1,C_2,C_3.

For any j and any private rim v, the set of its original-low exterior neighbors that have no neighbor in C_j must be a clique: if a,b in this set were nonadjacent, combine {a,b} with independent C_j in the first of three maximal independent sets, cover the other high classes in the next two, then BK9-color the remaining degree≤9 graph with8 colors. This gives exterior 11-coloring with a,b equal, paying D at v. Since v low, this clique has at most six vertices (v plus seven such neighbors would be a forbidden all-low K8).

Hence for EACH class j and EACH private rim v, at least three of its nine exterior incidences go either to an original high vertex or to an original-low vertex adjacent to some member of C_j. Stationarity of D makes each exterior low adjacent to at most ONE D vertex (degree12), and no degree11 exterior neighbor at all. Thus low incidences in this count are at most the number of distinct exterior low neighbors of C_j, at most the sum of their degrees to exterior lows. High incidences across D at most d_D(h') for each high h'. Consequently

    3R <= sum_{z∈C_j} [d_G(z)−d_Hout(z)] + sum_{z∈H_out−C_j} d_D(z)
       <= sum_{z∈C_j} [d_G(z)−d_Hout(z)] + sum_{z∈H_out−C_j} (q_z+1).      (C)

Here d_Hout is degree inside the exterior high graph, and the d_D term for class C_j cancels against subtracting D contacts from its exterior-low-degree budget. This inequality applies to each j separately; an empty class would give an even simpler low boundary obstruction. Summing:

    9R <= 14 |H_out| + 3 Q_out_total − 2 e(H_out).

Since R>=3(q_h+1), any such stationary saturated macro requires exterior high budget at least 27(q_h+1) in this expression. It is not simply a bound on the number of high vertices; their excess and internal adjacency both matter.

## Four-high K4 application

Suppose original high graph is K4 and h is a maximum-degree high, q_h>=1. If h had a stationary saturated private-fan macro, the other three highs form a triangle, one per exterior color class. Choose any one k as C_j in (C). Then

    3R <= d_G(k)−2 + sum_{z∈H_out−{k}}(q_z+1)
       <= 3 q_h+12.

But 3R>=9(q_h+1)>3 q_h+12 for q_h>=1. Contradiction. Thus **no stationary saturated private-fan macro at the largest high vertex in the four-high K4 case**, regardless of how many low vertices G contains. (If a full-payment macro is NOT stationary, this proof does not apply: a low exterior vertex could supply multiple counted incidences, and new affine activation must be pursued.)

More generally for a low-only full-payment region leaving 3-colorable exterior highs, the same neighborhood argument gives for any low v in D at least max(0,d_{G-D}(v)−6) incidences to a high vertex or a low neighbor of each high class. If region stationary, sum over all such v to obtain (C) with LHS sum of these max terms, replacing 3R. This can charge stationary clean wheels or other regions with many original degree12 vertices of small internal degree. It is a genuine unavoidability restriction on stationary regions, not yet a proof every four-high counterexample yields one or that remaining active/high-rim cases reduce.
