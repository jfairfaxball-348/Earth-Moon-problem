# Twice-contacted dense precolored core extension up to deficit22

30 Dec 2026 ~13:54 UTC. Strengthens DENSE_PRECOLORED_CORE_TWO_CONTACT_EXTENSION rho<=21 to rho<=22. Entire exterior can be arbitrarily large; bound on minimal LIST witness forced by density. No BK, no external small-order colorability theorem, no enumeration of actual graphs.

**Theorem.** Let G biplanar and P properly precolored induced subgraph from [11], with rho(P)=6|P|−e(P)<=22. Every exterior vertex has at least two neighbors in P and sees at most NINE distinct colors there. Then this coloring extends to G.

## 1. Minimal obstruction arithmetic

Same notation: X minimal list-uncolorable remainder, n, e_v=r_v−2>=0 (r_v=#P contacts, actual forbidden t_v<=min(r,9)), E=sum e_v, baseline slack S=sum(d_X−(9−e_v)), s=#positive baseline slack, other vertices degree-list-tight Gallai forest with max clique8. C=2rho−24<=20, E+S<=20−n. Same G inequality using convex block packing g(t):

    9(n−2s)−2g(n−s) <=20−n  if n>s,
    s<=20−n−E, E>=n max(0,10−n), n>=3.

Scalar range n3..20 yields (n,s_min,E_max):
(9,1,10), (10,2,8), (11,2,7), (12,3,5), (13,3,4), (14,3,3), (15,3,2), (16,3,1), (17,3,0). 
For n9, E>=9, so all except at most one vertex r=3 => d_X>=8 universal; 8 such plus remaining gives K9. Thus n10..17. At n17 E=0, all lists size>=9; existing biplanar n<=18 ordinary 9-colorability ([rStation Paper 1](https://rstation.ai/problems/earth_moon/papers/1)) and Noel–West–Wu–Zhu [Beyond Ohba](https://arxiv.org/abs/1308.6739) give choice number <=max(9,ceil((17+9−1)/3))=9, so this forced LOCAL witness impossible. This imports a known small-order theorem only because n17 is rigorously forced by the all-order reduction. Rest n10..16. This is exact arithmetic not a G-order restriction. In lower rho cases these bounds conservative.

## 2. Matching via deleting excess complement edges first

Let Q=complement X, d_Q(v)<=n−10+e_v. Delete edges incident to any vertex whose current degree exceeds n−10 until none; each deletion decreases aggregate positive excess above n−10 by at least one, hence <=E edges deleted. Q' maxdegree<=n−10. Biplanar edge budget gives

    e(Q)>=binom(n,2)−4n−10+E;
    e(Q')>=binom(n,2)−4n−10.

Vizing proper edge-coloring of Q' in <=n−9 labels => maximum matching at least ceil(e(Q')/(n−9)). For n12..17 the respective lower edge numbers are8,16,25,35,46,58, whose ratios by 3,4,5,6,7,8 have ceilings3,4,5,6,7,8, exactly n−9. For n10,11 use noK9 as in previous theorem to get matching1,2. Thus always can choose m=n−9 disjoint nonedge pairs, group into exactly nine independent classes.

## 3. Group Hall with E slightly larger

Singleton list size>=9−e_v, pair intersection>=7−e_group. No need common palette bound. For j=2..8, count groups with list size<j using costs: a bad pair requires e_group>=max(0,8−j), singleton >=max(0,10−j). Max count for j<=7 obtained by spending E first on cheaper pairs up to m, then singles; for j8 <=m+floor(E/2). Across n10..16 and table E_max, these counts strictly <j. For j1 need each pair nonempty; an empty-risk pair has e_u+e_v>=7, only possible n10 or11.
- n10, E<=8: if every Q edge had e_u+e_v>=7, no two disjoint edges could exist (would spend >=14). A graph with matching number1 is a star (leaves+remaining yield clique9 in X) or triangle; in triangle all three pair sums>=7 imply sum e over its vertices>=10.5>8. Thus some good nonedge with e_sum<=6 can be chosen.
- n11, E<=7: only E7 relevant. If all E on one vertex v, delete v in Q (other vertices have Q-degree<=1), must still have matching2, else independent set >=9 among10 remaining would yield clique9 X. If bad pair uses two positive vertices a,b, their extras use ALL seven, unique bad edge ab; Q without ab has matching2, for otherwise maxmatching1 gives star (independent set10 before restoring ab, >=9 after) or triangle (all three its vertices require Q degree2, but all vertices except a,b have Q degree<=1). Thus choose matching2 avoiding bad pairs.
- If a bad pair is impossible automatically no restriction on choice.

For j9 count<=m+E. This is <9 except n10 E8 (m1) or n11 E7 (m2), when potential failure requires ALL nine groups have size<9. In that event all singles consume >=1 E, total E exactly their count, all pairs zero extra, singles e=1. Thus if matching can be chosen with at least one e=0 singleton, full Hall solved.
- n10 E8: if number of e-positive vertices <8, any grouping has some zero-extra singleton, and choose good edge above. Otherwise exactly8 e1 and two e0. e0 vertices have X-degree>=9, universal. Nonedge exists by no K9 and necessarily among e-positive vertices. Pair them, leave both e0 singles; all pairs good.
- n11 E7: if #positive <7 any grouping works provided good pairs above. Otherwise exactly7 e1, four e0, all pairs good. Matching2 exists. If a matching2 covers all four e0, then its endpoints are these four, other7 vertices outside. Q contains some edge touching a positive vertex, otherwise seven positive vertices have degree0 in Q and two independent Q vertices from four e0 (comp degrees of e0<=1), giving K9 in X. Such an edge overlaps at most one of existing two matching edges (positive endpoint outside four matched), so replace that one or choose it with either disjoint edge. Now matching2 leaves >=1 e0 singleton.

Thus sorted group-list sizes >=1..9; choose distinct reps greedily, contradiction. This proves theorem for arbitrary precolored P with rho<=22, even P size arbitrarily large and uses all eleven colors globally so long as each exterior vertex sees <=9. For rho<=20 can even allow ten colors per outside neighborhood as previous note; rho22 allows possible n2 obstruction when lists size1 (not covered). No further extension claim.

This remains a sufficient dense-core condition, not an occurrence theorem for arbitrary high graph/counterexample. It suggests a new all-order target: find a proper dense twice-dominating precolored core P with deficit <=22 and boundary palettes not too large, perhaps via terminal bootstrap complement. Universal bound remains12.
