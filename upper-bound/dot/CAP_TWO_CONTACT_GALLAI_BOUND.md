# Sharpened actual list-critical cap remainder bound by Gallai forest slack

30 Dec 2026. Complements UNCONDITIONAL_PRECOLORED_CLIQUE_CONTACT_EXTENSION for K5..K8 two-contact exterior. No original graph order bound; analytically forces remaining actual minimal list witness to <=13/14 local vertices. Does not close these palette interfaces yet. No generic enumeration.

Let P precolored clique order p=5..8, each outside vertex sees >=2 P members. In minimal uncolorable list witness X (n vertices) write r_v=d_P(v), exact lists L(v) size 11−r_v (choose only those boundary colors removed; no additional external fixed colors). Let E=sum(r_v−2)>=0, and S=sum(d_X(v)−|L(v)|)>=0 ("slack" in critical list degree). C_p=12p−p(p−1)−24 equals16 for p5,8, equals18 for p6,7. Previous density gives

    E+S <= C_p−n.

Every v also r_v>=12−n from min list-degree, hence E>=n*max(0,10−n). Let T={v: d_X(v)=|L(v)|}, U=X−T, t=n−s, s=|U|<=S. The induced T graph is Gallai forest by degree-list theorem/criticality (if some component nonGallai, color X−component by minimality, then extend degree lists). Every clique block size<=8 since biplanar no K9.

For t>=1, max edges in such forest bounded by

    g(t)=28 floor((t−1)/7) + binom(1+((t−1) mod 7),2).

Indeed each block on k<=8 vertices contributes at most binom(k,2), cost k−1 (odd cycles of larger size can be split into costs of <=7 with no smaller edge total; cycles length>=9 have edges l <= g(l) and elementary replace by clique/edge chain). More directly each odd cycle block size>8 can be replaced, same vertex-increment budget, by a chain of K8's plus one remainder clique, with >=l edges. Convexity of binomial increment maximized by filling as many size7 increments as possible; merging components with bridges only increases e bound. No assumption attainable under degree caps; upper bound safe.

Write E_T, E_U portions. Sum degrees T=9t−E_T, internal e_T<=g(t); thus cross T-U >=9t−E_T−2g(t). Sum degrees U <=9s−E_U+S. Combine and substitute S<=C_p−n−E_T−E_U:

    9(n−2s)−2g(n−s) <= C_p−n−2E_U <= C_p−n.       (G)

If T empty, require s=n<=S; no need g. Together with s<=C_p−n−E and n>=12−p, this is exact necessary arithmetic. Evaluating the tiny integer range FORCED by previous cap bound (n<=C_p<=18) gives:
- p5 or8 (C16): n in {10,11,12,13}; required slack s ranges: n10 s>=2 <=6, n11 s>=2 <=5, n12 s>=3 <=4, n13 s=3 (thus E=0, all lists size9).
- p6 or7 (C18): n in {10,11,12,13,14}; n10 s>=2 <=8, n11 s>=2 <=7, n12 s>=3 <=6, n13 s>=3 <=5, n14 s>=3 <=4.
These follow by plugging g(t) into G, no graph generation. For n<10 the contact minimum from degrees already incompatible except some tiny possible ranges, direct inequality excludes them. This is a stronger local-interface bound from actual list criticality (not ordinary KY, variable lists).

Useful next: near n=13 (C16) all lists exactly9, n=14 (C18) E<=1. Known biplanar ordinary chromatic <=9 at these orders plus general small-order choosability results could settle uniform9-list cases; for smaller n E allows mixed r, need actual common outside-P palette/matching and Hall. Do not rely on a list theorem without checking hypothesis. The result is not a generic original graph order scan; exterior G can be arbitrarily large, only its hypothetical minimal CAP extension obstruction forced small. Remaining main unavoidability still arbitrary H and no assured precolored cap coverage. Universal upper bound remains12.

## Uniform-list and largest mixed-interface regimes eliminated (13:49 UTC)

Use Noel–West–Wu–Zhu [Beyond Ohba's conjecture](https://arxiv.org/abs/1308.6739): ch(X)<=max(chi(X),ceil((n+chi(X)−1)/3)). All biplanar graphs of order<=14 have chromatic<=9 (existing Santos small-order result; see main shared literature and [rStation paper 1](https://rstation.ai/problems/earth_moon/papers/1), stronger through18). Thus for n<=14 every such X is 9-choosable (second term <=ceil(22/3)=8). If E=0 all lists size9 and no bad witness, independently of list colors. Consequently n13 at C16 impossible, and uniform-list cases throughout excluded.

For C18 and n14 remaining mixed case E>=1: previous inequalities force s>=3 and S<=4−E, so E=1, S=s=3, t=11. Inequality (G) has left 9(14−6)−2g(11)=72−68=4, right 18−14−2E_U=4−2E_U. Hence equality, E_U=0, and e(T)=g(11)=34. Maximum 34 edges in an 11-vertex Gallai forest of max clique8 requires one connected component with block increments 7 and3, i.e. K8 and K4 sharing one cut vertex. Convex packing strictly less for any other increments (7+2+1 gives32; 6+4 gives31; and splitting components loses budget). That shared cut vertex has INTERNAL degree 7+3=10, contradicting T vertices' exact list degrees <=9. Thus n14 impossible even mixed.

Updated forced ranges: p5/8 C16 only n10..12, E>=1; p6/7 C18 only n10..13, E>=1. At n13 C18, s>=3 and E<=2. Such arithmetic bounds are necessary, not proof all cap c2 cases closed.
