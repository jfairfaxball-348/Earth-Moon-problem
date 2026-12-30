# All-order precolored cap extension at 11 colors by contact density

30 Dec 2026 ~13:46 UTC. Unconditional all-order class result for a precolored clique boundary, using actual list-critical remainder and hereditary biplanar edge cap. No BK/no-low-K8; no searches. May be related to prior rooted cap work for 9 colors; not claiming historical priority. Does not force one cap to dominate arbitrary counterexample.

## 1. General density / minimum-degree interface

Let G biplanar, P fixed precolored induced subgraph, rho(P)=6|P|−e(P). For v outside P put r(v)=#P neighbors, t(v)=#DISTINCT boundary colors among them, available list size>=11−t(v). Suppose no extension of given P coloring to G. Let X be induced vertex-minimal residual list obstruction, n=|X|. Every v∈X has d_X(v)>=11−t(v). If |X|+|P|>=3, hereditary Euler gives

    e(X)+sum_X r(v) <= 6n+rho(P)−12.

Combining min list degree yields

    sum_X [2r(v)−t(v)] <= n+2rho(P)−24.             (*)

For clique P of order p, distinct labels, t=r. In addition d_X(v)<=n−1 implies r(v)>=12−n. If each outside vertex r>=c>=2, get

    n[max(c,12−n)−1] <= C_p=12p−p(p−1)−24,
    n<= floor(C_p/(c−1)), n>=12−p.

Thus bounded residual witness size is forced by contacts, despite arbitrary exterior order and degrees. Use K9-free universal property only.

## 2. Any precolored K_p (3<=p<=8), every exterior vertex >=3 contacts

For p=3 impossible by min-degree-list bound or n<=3 (C3=6). For p=4 C4=12, n<=6 vs n>=8. For p=5 C5=16, n<=8 vs n>=7; at n7 max(c,12−n)>=5, requiring n*4>=28>16; at n8 requires >=4, giving24>16. For p=6,7 C=18; n<=9, n>=6 or5. At n<=8 the inequality requires n(11−n)>18 across the permitted n (5..8 or6..8). At n9 all r=3 by total contact bound n+C=27, so lists min8 force X=K9, impossible. For p8 C8=16, n<=8,n>=4; n(11−n)>=24 over4..8, impossible. These small inequalities are local proof consequences, not classification of G orders.

Therefore **every biplanar graph with a clique of size3..8 such that every exterior vertex has at least three neighbors in it is 11-colorable, extending any distinct precoloring of that clique.** Arbitrary exterior graph/order/high degrees. For a clique3 or4 can weaken contact requirements below.

## 3. Every exterior vertex has >=2 contacts to precolored K4

Here C4=12, n>=8,n<=12. n8,9 excluded by n(11−n)>12. Consider only forced local sizes10,11,12; no enumeration. All lists on X contain the SAME seven colors not used in P. If X is 7-colorable, any such coloring extends exterior contradiction.

- n10: total r<=22, base r>=2 on all10, so at least8 vertices have r=2. Each such vertex min list-degree >=9, hence universal in X. Eight universal vertices plus another vertex form K9, impossible.
- n11: total r<=23, so all but at most ONE vertex r=2 (comp-degree<=1), exceptional one r=3 (comp-degree<=2). e(X)<=6*11+rho(K4)−12−22=50, hence complement at least5 edges. Complement maxdegree1 except one possible degree2 means maximum matching size>=edgecount−1>=4 (only nontrivial component possible is length2 path, rest isolated edges). Four nonadjacent pairs plus remaining singles color X in seven classes using common outside-P palette. If no exceptional, even stronger.
- n12: total r<=24, all r=2; comp-degree<=2. e(X)<=72+6−24=54, complement at least12 edges. Hence complement exactly2-regular on12, disjoint cycles. Cover triangles by one clique each, other cycles by ceil(length/2) cliques (pairs/single). Number of cliques <=7: if all nontri cycles even, <=6; if odd nontri cycles, at most two (length>=5), add <=1 above half; each triangle saves half vs half-size count. Thus X proper7-colorable. Contradiction.

**Every biplanar graph with a precolored K4 such that each exterior vertex sees at least TWO members is 11-colorable**, any precoloring, arbitrary exterior order. For K3 and c2 n<=6 vs min9, even easier. This is a broad unbounded family, although not all arbitrary H.

## 4. Pair domination and general boundary repeated colors

A dominating vertex or adjacent dominating pair can be precolored and extended by the same density/list-min-degree argument (or earlier harmonic cap). For nonadjacent dominating pair P, give same special color, U=G−P has e(X)<=5|X| for every X by e(X∪P)−cut (|X|>=1). So any 11-critical U witness min degree10 and avg<=10 is 10-regular, Brooks/small clique no K11 implies 10-colorable. Thus any biplanar graph with domination number<=2 is 11-colorable. No novelty claim; useful baseline.

For general P arbitrary size/precolor, (*) charges repeated boundary colors as EXTRA beyond ordinary cut. If every X∈obstruction has average 2r−t>1, then n bounded in terms rho(P), sometimes strong even when one contact alone allow unlimited order. This is compatible with earlier root-covered cap proofs. Remaining major gap: arbitrary high H does not guarantee dense clique P with coverage; cannot assert universal occurrence. For t>=5, c2 still has n up to16/18; these are forced local interface sizes but not yet analytically closed. Full universal bound remains12.
