# BK9 max-degree equality fan-out barrier for list augmentation

30 Dec 2026. Conditional on owner BK9. Complements NEAR_SATURATED_SEED_ORBIT_BK9. This is an arbitrary-order limitation of the palette augmentation strategy: cannot bypass large forbidden-label groups simply by building more equality gadget copies at degree<=9. Also gives exact limited palette clone capacities.

## 1. Equality pairs force a common K7

Let A be ANY K9-free graph with maxdegree<=9. BK9 gives an 8-coloring. Suppose distinct terminals u,v are forced SAME color in every proper 8-coloring, and both have degree<=8 (each has spare capacity for at least one later contact). They are nonadjacent. Adding uv raises maxdegree to<=9 and creates a non-8-colorable graph. BK9 implies it contains K9, necessarily using uv, so N(u)∩N(v) contains a K7. In particular both terminal degrees>=7. This uses BK9 ordinary only.

## 2. Any set of mutually forced-equal spare terminals has size<=3

Let T be a set of >=2 mutually forced-equal endpoints each of degree<=8. T independent. Every pair has a K7 in its common neighborhood.

If any member degree7, all other T members adjacent to all its K7 neighbors. Those K7 vertices have >=6+|T| neighbors, giving |T|<=3.

Otherwise every member degree8. Their 8-element neighbor sets pairwise intersect in >=7.
- If all share a common 7-set, it is a K7 when at least two sets differ (their intersection exactly7); if all identical, some K7 in it by equality-pair theorem. Again |T|<=3.
- In the remaining case select distinct sets A0=C∪{a}, B0=C∪{b}, |C|=7. Any set omitting any point of C must contain exactly six C vertices and both a,b (intersection with A0 and B0 >=7). Thus it is inside U=C∪{a,b}, |U|=9. Once such a set exists, no other neighbor set containing C may have its eighth point outside U, since intersection would be only6. Thus all neighbor sets lie inside U. They are 8-subsets, each U minus one point, with >=3 distinct missing points p,q,r (if only two distinct patterns they share7, contrary to regime). Each intersection from distinct patterns is an actual K7. The six vertices W=U−{p,q,r} are therefore a clique and adjacent to all of p,q,r (for each of p,q,r choose the other two patterns). Every terminal of one of these three patterns adjacent all W, and there are >=3 such terminals. As terminals independent, U contains no terminals (all U vertices are neighbors of at least one terminal). Each W vertex therefore has degree at least5+3+3=11, contradicting maxdegree9.
Thus <=3 always. Each terminal has spare capacity <=2, so a collection of interchangeable same-color terminals has at most SIX total spare incidences, even if gadget is arbitrarily large. A K7 with three independent universal terminals realizes all three and six contacts, maxdegree9. Connections of more than six forbidden-label positions to supposed forced-equal reference copies with degree<=9 are impossible within this encoding model. This does NOT rule out other direct list-coloring arguments or gadgets using constraints besides forced equality in every ordinary 8-coloring; it is a precise barrier to this tempting BK9 workaround.

## 3. Refined small-support palette encoding (arbitrary orbit size)

For a near orbit O in the previous file, each restricted vertex x forbids exactly one of eight labels, and d_O(x)<=8 if restricted. Write n_j number forbidding label j. Use reference K8, with c_j extra independent clone vertices for label j each adjacent to the other seven ORIGINAL reference vertices (and no other clones). All copies forced label j by reference clique. Let C=sum c_j. Each original reference j degree7+(C−c_j); it has remaining contact cap 2−C+c_j; its c_j clones each cap2. Total cap label j =2−C+3c_j, all original caps must nonnegative. Summing forces C<=2. Assign each restricted x one edge to an available copy of its forbidden label. Added graph maxdegree<=9 and no K9: palette part is 8-colorable, cross clique uses only one palette vertex (each x has only one contact) and that vertex contacts at most2 O vertices. BK9 implies valid L-coloring, contradicting orbit obstruction.

Hence forbidden-label multiplicity vector of an actual near orbit cannot fit any of:
- each n_j<=2 (no clones);
- one n_j<=4, all other n_i<=1 (one clone);
- one n_j<=6, all other n_i=0 (two same-label clones);
- two labels each n_j<=3, all other n_i=0 (two different-label clones).
The all-order fanout theorem in §2 shows why the one-large-label condition cannot just be extended past six using arbitrary bigger equality gadgets.

Status: improves exact anchor-support restrictions of the 8-reserve near orbit at arbitrary order. It is a negative design constraint, not a universal coloring proof. Need direct use of actual list-critical structure and high/low root incidence, rather than increasing number of finite order cases or engineering unbounded equality fanout. Upper bound remains12.
