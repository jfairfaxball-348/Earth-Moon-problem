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


## Nonstationary improvement: no saturated macro at the largest high of four-high K4

The stationarity restriction can be dropped for the original saturated fan macro D, using its independent parity profiles and tight list bounds. This yields a stronger arbitrary-order global charge.

For ANY exterior vertex u, original d=12+q_u (q_u=-1,0 for lows), let k=d_D(u). If some profile aggregate nonzero then k>=d−9=q_u+3 would pay D+u (u has ≥2 colors and affine equation forbids at most one). Hence surviving nonneutral has k≤q_u+2. If all profiles neutral, MULTIPROFILE_MACRO_PACKING shows k=3*c where c is total number of center contacts, and negative port contacts p=2c. Any nonempty neutral set must include a private rim vertex (hub h alone cannot account for 2c). At such rim, the list before coloring u has at least baseline2+1=3 colors, and if oversized already pays D once u colored. If u has >3 available colors, choose one missing at this rim, leaving extra and paying D. Thus fully neutral surviving k≤q_u+4.

In particular every outside ORIGINAL LOW u has at most TWO private-rim contacts into D: nonneutral k≤1 or2, neutral k≤3 or4 and multiple3 forces k=3 (exactly one center and two noncenter). This holds even if u is an actual nonstationary activation gateway. Every exterior high has k≤q_u+4, regardless of whether active. No assumption on adjacency among exterior vertices.

As before each private rim v has 9 exterior neighbors, ≥3 of them either original high or original low adjacent to the chosen exterior high color class C_j (else ≥7 low nonneighbors of that class form forbidden K8 with v). But now each exterior low contributes at most TWO incidences to private rims, instead of one. Hence the actual nonstationary charge is

    3R <= 2 sum_{z∈C_j}(d_G(z)−d_Hout(z)) 
             − sum_{z∈C_j} d_D(z) + sum_{z∉C_j} d_D(z)
       <= 2 sum_{z∈C_j}(d_G(z)−d_Hout(z))
             + sum_{z∉C_j}(q_z+4).

Summing over three classes and retaining cancellation of low-contact terms:

    9R <= 2 sum_{H_out}(d_G−d_Hout) + sum_{H_out} d_D
        <= 28 |H_out| + 3 Q_out_total − 4 e(H_out).

Since R≥3(q_h+1), this bounds saturated macro size regardless of stationarity.

**Four-high K4, max h.** Other three highs form triangle, choose a singleton class {k}. All q_z≤q_h=q and d_D(k)≥1 (edge to h because original H=K4). Thus

    3R <= 2(q+12−2)−1 + 2(q+4) = 4q+27.

But 3R≥9(q+1). By main FOUR_HIGH_VERTICES Proposition2 (conditional on BK and its checked finite degree-pattern reduction), maximum degree is at least16, i.e. q≥4. Then 9(q+1)>4q+27. Contradiction.

**Thus in any minimum counterexample with exactly four highs forming K4, the largest high h cannot be the sole high rim of q_h+1 pairwise disjoint anticomplete private clean even fans, even with completely arbitrary exterior activation and high degrees.** q_h+2 such fans were already excluded by the simpler fan payment. This removes the +1-per-hub deficit for that largest high in the four-high case. It is conditional on BK9 and the already existing maximum-high-degree result; no order assumption or new finite enumeration. Still must show enough clean disjoint private fans arise, or exploit other high/nonclean source configurations.


## Audit correction: largest-high K4 special case is already vacuous by incidence

The displayed high-color boundary inequalities are valid, but the special claim for largest h in a four-high K4 is NOT a new exclusion: f=q+1 private fans require 3(q+1) DISTINCT ordinary-low neighbors of h, whereas h in K4 has only d(h)−3=q+9 such slots. Thus already q≤3, contradictory to existing maximum q≥4. Do not present that special application as new removal of a genuine obstruction. More generally a saturated f=q+1 family can exist only if d_High(h)≤9−2q, so q≤4 (q4 requires <=1 high neighbor; q3 <=3, q2 <=5, q1 <=7). The new high-color charge is meaningful only where that simple incidence inequality allows saturation (or in generalized grown regions where degree/contact tradeoffs differ). The full-payment affine macro theorem and nonstationary charge remain valid. This also shows any hub of high-induced degree≥8 never supports >q clean private fans by the elementary incidence bound, and for a family of disjoint private fans assigned to highs, only saturation-eligible low-q hubs can create the +1-per-hub loss in the global source count.
