# Arbitrarily large dense precolored core: 11-color extension with twice-contacted exterior

30 Dec 2026 ~13:52 UTC. **Unconditional all-order generalization of ALL_CLIQUE_CAP_TWO_CONTACT_EXTENSION beyond cliques or small precolored cores.** No BK, no theorem of small-order coloring. The core can have arbitrarily many vertices and eleven actual precolors.

**Theorem.** Let G be biplanar, P induced precolored proper subgraph, with rho(P)=6|P|−e_G(P)<=21. Assume EVERY vertex outside P has >=2 distinct neighbors in P and sees at most NINE distinct precolored labels on them. Then given precoloring from eleven labels extends to G. In particular any proper <=9-coloring of such a twice-dominating dense P extends, at arbitrary core/exterior order and degrees. P need not be complete nor connected. This is a sufficient family theorem, not a statement every minimum counterexample contains such P.

## Actual variable-list critical minimum

For v in minimal list obstruction X outside P, r_v=#P neighbors >=2, t_v=#distinct precolored labels <=min(r_v,9). Lists actual size 11−t_v>=2 and >=11−r_v. Therefore n=|X|>=3, and d_X(v)>=11−t_v>=11−r_v. e_v=r_v−2 nonnegative, E=sum e_v. Define BASE slack S=sum[d_X(v)−(9−e_v)]>=0. Biplanar cap

    e_X <=6n+rho(P)−12−sum r_v <=4n+9−E.

It gives E+S<= 2rho(P)−24−n <=18−n. Let s be number of vertices positive BASE slack, s<=S. Tight T consists of vertices d=11−r_v, so necessarily t_v=r_v (otherwise d<actual list size) and they are genuine degree-list tight. Thus same Gallai forest proof from CAP_TWO_CONTACT_GALLAI_BOUND applies, e(T)<=g(|T|), maximum clique block8. For n>=3, min degree implies r_v>=12−n. Plug in scalar inequalities as before with C=18: n3 cannot satisfy E>=3*(10−3)=21>15; n4..9 excluded by same arithmetic/Gallai as earlier. Only n=10..14 survive, with E maxima 6,5,3,2,1 respectively. We did not use any cap cardinality here, only rho and actual list size>=2.

## Matching and variable lists

Same proof as ALL_CLIQUE_CAP_TWO_CONTACT_EXTENSION: complement has matching of size n−9 using noK9 for n10/11, endpoint degree sum for n12/13, Vizing for n14 (E<=1). Form exactly nine groups (matched pairs and singles). Lists on singleton have size>=9−e_v; pair intersection size>=7−(e_u+e_v), because forbidden union size<=r_u+r_v. **No assumption of common outside-P palette needed.** For j=1..7, any group with list size<j costs >=8−j units of E, so #bad<=floor(E/(8−j))<j since E<=6. Check j1: denominator7, count0; j2 denominator6,count<=1; j3 denominator5,count<=1; others likewise. For j8 count<=m+floor(E/2)<8, j9 <=m+E<9, m=n−9 and E maxima above. Hence sorted nine group-list sizes >=1..9. Greedy SDR; proper list coloring contradiction.

This strictly strengthens the clique case: P can be arbitrarily large, any structure/density provided deficit rho<=21, and exterior sees repeated colors or many contacts harmlessly; even P may use all11 labels provided each exterior neighborhood sees at most9 of them. No high-graph restriction, no BK. The only reason to require <=9 observed labels is exclude n=1,2 obstructions with actual lists <=1. If rho(P)<=20, n2 with d_X<=1 requires r_v>=10 each, E>=16>2rho−24−2<=14, impossible; n1 even if all11 forbidden has E>=9, possible by density alone, so must still ensure each actual list nonempty. With all lists nonempty and rho<=20, same theorem works (t<=10), since n1 cannot be a list obstruction and n2 ruled out. For rho21 and list singleton possible, n2 exact tight case can exist and not ignored.

**New real unavoidability target:** find an induced dense core P with rho<=21 that twice-dominates the rest and has an 11coloring with observed exterior palettes<=9 (or for rho<=20 merely nonempty). In a minimum critical G, P proper already 11colorable, but dense 2-dominating occurrence and compatible boundary palettes not guaranteed. Could seek P via harmonic closure/terminal cores instead of a clique. This theorem handles arbitrary P order, which is especially relevant to user's all-size priority. No universal proof; bound remains12.
