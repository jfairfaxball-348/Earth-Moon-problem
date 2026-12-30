# Full all-order 11-color extension over any twice-contacted clique cap

30 Dec 2026 ~13:51 UTC. **Unconditional family theorem, no BK, no external small-order colorability premise, no generic graph-order enumeration.** Extends UNSCONDITIONAL_PRECOLORED_CLIQUE_CONTACT_EXTENSION and CAP_TWO_CONTACT_GALLAI_BOUND. Arbitrarily large exterior with arbitrary degrees and high graph allowed.

**Theorem.** If G is biplanar and contains a clique P such that EVERY vertex outside P has at least two distinct neighbors in P, then G is 11-colorable, extending ANY proper precoloring of P from eleven labels. (P size2..8; larger impossible in biplanar.) All sizes of P settled here. Previous file handles p2 adjacent domination, p3 and p4, and c>=3 for all p. We finish p5..8, c>=2.

## 1. Forced local arithmetic, not graph-order search

Let X be a minimal actual list obstruction after precoloring P, n=|X|, r_v=|N(v)∩P|>=2. Lists are exactly [11] minus r_v distinct boundary colors, size11-r_v, containing common 11-p labels. Define e_v=r_v−2>=0, E=sum e_v. By min-list degree and biplanar cap, as in CAP_TWO_CONTACT_GALLAI_BOUND,

    S=sum_v[d_X(v)−(9−e_v)]>=0,   E+S<=C_p−n,

where C_p=16 for p5,8, C_p=18 for p6,7. s=#vertices with positive S term <=S. Tight T=X−U (|U|=s), its induced graph Gallai forest with clique blocks size<=8 by no K9. For t=n−s>=1, e(T)<=g(t)=28 floor((t−1)/7)+binom(1+((t−1) mod7),2), from block-increment convexity. Summing tight to slack edges gives

    9(n−2s)−2g(n−s)<= C_p−n,
    0<=s<=C_p−n−E,
    E>=n max(0,10−n), n>=12−p.

The previous file derives these, including odd cycle blocks and t0. Plugging the forced scalar ranges (n<=C_p<=18) gives n=10..13 for C16, n=10..14 for C18. For safety use C18 bounds for both:
n10 s>=2 => E<=6;
n11 s>=2 => E<=5;
n12 s>=3 => E<=3;
n13 s>=3 => E<=2;
n14 s>=3 => E<=1.
These are elementary inequalities on n,s (check g formula), not a classification of X graphs or original G order. For example n>=15, s<=3; at n15,s3,t12, LHS81−2*38=5>C18−15=3, smaller s only worsens; higher n impossible similarly. All prior derivations direct.

## 2. Complement matching gives precisely nine independent groups

Let Q=complement X. For n=10..14, need a matching of size m=n−9. Then group each matched nonedge pair and other singleton, exactly 9 independent classes. Each vertex Q-degree

    d_Q(v)<=n−1−(11−r_v)=n−10+e_v.

Cap edge count e_X<=6n+rho(P)−12−sum r_v, rho(P)<=21 for p5..8, hence

    e_Q >= binom(n,2)−4n−9+E.

Prove matching:
- n10: Q nonempty because X has no K9, let m1.
- n11: if max matching <=1, its at most two endpoints cover all Q edges and remaining at least9 form clique X, impossible.
- n12 or13: suppose max matching size a<=m−1. Its endpoint set W size2a covers all Q edges, contains >=a internal edges. Thus
      e_Q <= sum_W d_Q−e_Q(W) <= (2(n−10)−1)a+E.
  n12 gives <=6+E vs lower9+E; n13 gives <=15+E vs lower17+E. Contradiction.
- n14: E<=1, so maxdegree Q<=5 and e_Q>=26+E. By Vizing edge-coloring theorem Q admits proper edge-coloring in <=6 labels, so one matching has size>=ceil(26/6)=5=m. Standard Vizing only, no small graph catalog needed.

Trim any larger matching to exactly m. Every group independent; no cross-group assumption needed since we will assign distinct labels to all nine groups.

## 3. Actual lists of groups always have SDR

A singleton has available set size>=9−e_v. A pair uv has intersection of available labels size>=11−r_u−r_v=7−(e_u+e_v), as well as common 11−p>=3 labels. Write e_group=sum its e_v, total across nine groups E. Then for EVERY j=1..9, number of groups with available set size <j is LESS THAN j:

- j<=3: all groups have common at least3.
- j=4,5,6,7: any such group must spend at least 8−j units of E (singleton needs even more); count <=floor(E/(8−j)), with E<=6 gives respectively <=1,2,3,6, strictly less than j.
- j8: all m pairs pessimistically counted plus singletons with e_v>=2; count <=m+floor(E/2). With (n,Emax)=(10,6),(11,5),(12,3),(13,2),(14,1) this at most5 (indeed values4,4,4,5,5), <8.
- j9: all m pairs plus singletons with e_v>=1; count<=m+E <=7 across above cases, <9.

Thus sorted list sizes ell_(j)>=j for j=1..9. Greedily choose distinct representatives from these group lists in nondecreasing size order; each step j has at least j labels and at most j−1 already used. Assign group label to its one or two vertices. Proper X coloring from actual lists, contradiction. QED.

This proves all cap sizes p=2..8 with EVERY exterior vertex contacting at least two cap members, arbitrary exterior order/high degrees. No constraint on overlaps, exterior component count, or individual lists beyond actual outside P. No BK. Local vertex witness bound <=14 is mathematically forced by contact/density/Gallai; no finite candidate graph enumeration, matching proof uniform across all local cases. Prior n14 uniform/mixed exclusion via Ohba not needed; Vizing handles directly. Result aligns with literature on precolored caps; no exhaustive novelty claim.

**Remaining global issue:** a minimum Earth–Moon counterexample need not possess a clique P contacting every outside vertex twice (could have no K4 at all in high graph). This is a real all-order class extension but cannot be represented as universal bound11. All-degree harmonic and criticality reductions remain primary for general H. Universal bound remains12.
