# One-contact dense-core extension through deficit14

30 Dec 2026, 14:32 UTC. New unconditional all-order extension theorem. In contrast to the prior twice-contact theorem, a single P contact per exterior vertex suffices if the core is closer to the biplanar density limit. Elementary complement matching + Hall, no NWWZ, BK, finite graph tables or external small-order colorability theorem.

**Theorem.** Let G biplanar, P any properly 11-colored induced subgraph with rho(P)=6|P|-e(P)<=14, and suppose every exterior vertex has at least one neighbor in P. Then any given proper 11-coloring of P extends to G. Core and exterior sizes are arbitrary. No restriction on the number of distinct colors seen in P at an exterior vertex is required.

## 1. Actual minimal list obstruction and fixed global excess

If the extension fails, choose inclusion-minimal uncolorable exterior list subgraph X, n=|X|. Each v in X has r_v>=1 contacts to P, write e_v=r_v-1>=0 and E=sum e_v. List L(v) consists of eleven colors except those seen at v in P; d_X(v)>=|L(v)|>=11-r_v=10-e_v by minimality. Put s_v=d_X(v)-(10-e_v)>=0, S=sum s_v, s=#vertices with positive s_v. Using biplanar Euler on P union X, r=n+E and e(X)=(10n-E+S)/2 implies

    E+S <= 2rho(P)-24 <=4.

For |P union X|<3 the assertion is automatic; otherwise Euler applies. Hence E<=4, all actual lists >=6, and n>=11 because for n<=10 the degree bound demands E>=n(11-n)>=10. Let T be vertices with s_v=0, t=n-s; their actual lists have size d_X(v). For every component of G[T], coloring the rest then applying the degree-list characterization forces it to be a Gallai tree (clique or odd-cycle blocks).

Because biplanar graphs contain no K9, the maximum possible number of such Gallai-forest edges on t>0 vertices is bounded by

    g(t)=28 floor((t-1)/7) + (1+(t-1) mod 7)((t-1) mod 7)/2.

Indeed each block with p vertices adds p-1 new vertices and at most binom(p,2) edges if p<=8 (odd cycles of longer length have even smaller density per added vertex than clique packing). Partition these added-vertex units in blocks of size<=7 to maximize the convex clique cost, greedily using full size7 then remainder. For an odd cycle p>8 its p edges do not exceed the clique-packing bound on its p-1 units; splitting into 7-blocks and remainder proves this directly. For disconnected forest t-1 is a conservative bound on total block-added units. In particular g(t)<=4(t-1).

Cross edges from T to the positive-slack set are at least 10t-E_T-2g(t), and at most the sum of positive-slack degrees 10s-E_{outside T}+S. Therefore

    10(n-2s)-2g(n-s) <= E+S <= 4.

Here s<=S<=4 and t>=7. Using g(t)<=4(t-1) gives 2n-12s+8<=4, so s>=3 (since n>=11), and n<=6s-2. For s=3, n<=16, direct substitution of g for n=13,14,15,16 gives LHS 8,12,14,14 >4. Thus n=11 or12, E<=1. For s=4, n<=22 and E=0; n=20,21,22 give LHS 6,12,16>4. Consequently **every** minimal obstruction has n=11..19, E<=1 when n=11/12, and E=0 for n>=13. This is forced local list-obstruction arithmetic, not an original graph-order restriction. At rho<=13 there is not even a feasible scalar profile.

## 2. Complement matching into ten groups

Let Q=complement of X. Each d_Q(v)<=n-11+e_v. Repeatedly delete an incident edge at any vertex of degree above n-11; at most E deletions, since summed positive excess falls by at least one each deletion. Result Q' has maxdegree<=n-11, and

    e(Q') >= binom(n,2)-5n-2.

This follows from e(X)=(10n-E+S)/2<=5n+2-E. By Vizing, Q' edge chromatic number<=n-10, so its largest matching size>=ceil(e(Q')/(n-10)). For n=12,...,19 the lower numerator is4,11,19,28,38,49,61,74; ceilings by denominators2,...,9 are2,4,5,6,7,7,8,9, respectively, each at least n-10. For n11 choose one complement edge (no K9 in X). Hence for any of the forced orders a matching of size n-10 exists in Q.

Group each matching pair together and leave other vertices single, exactly TEN independent classes with common available list in each pair of size>=9-(e_u+e_v) because both list sizes>=10-e in a palette of eleven. Each singleton list has size>=10-e_v.

## 3. Hall

For n>=13 we have E=0: pairs list size>=9, singles>=10, at most9 pairs. All subsets of at most9 groups have at least as many available labels (each individual has >=9), and all ten groups contain a singleton of list size>=10. Hall holds.

For n11/12 we have E<=1, at most two pairs; every list intersection has size>=8. At most one pair can have list size8; all other group lists>=9. At most three groups have fewer than10 labels (the at most two pairs and at most one positive-extra singleton). Thus sorted list sizes dominate 1..10 and Hall holds.

Assign different labels to the ten groups, giving a valid list coloring of X, contradiction. Therefore any fixed coloring of P extends, with no original degree/order cap.

## Consequences and direction

In a vertex-minimal counterexample no proper induced P of rho<=14 can dominate all exterior vertices even ONCE, since P is colorable by minimality. This is a pure arbitrary-size structural exclusion (stronger domination threshold than rho22 twice-contact exclusion). Moreover such a P can be expanded by adding vertices with >=6 contacts (rho nonincreasing), as long as it stays proper; if it first reaches a dominating proper P' the theorem contradicts minimality. Near-maximally dense P cannot have a small complement of order2..9: rho(P)-rho(G)>=5n-binom(n,2)>2 for n=1..10 except? n10 gives5>2, so indeed EVERY nonempty complement of size<=10 impossible under minimum degree11, including singleton. Thus from any such proper dense P, nondecreasing-density closure can never reach the whole graph through a last vertex; it stops at a proper core with some anticomplete exterior vertex and all remaining contacts<=5.

For deficit15+, the same one-contact arithmetic gives E+S<=6 or more and allowed local obstructions larger (at C6, n<=39 by coarse linear bound). No claim of extension beyond rho14; can exploit the actual small positive-slack set against Gallai forest, rather than original order enumeration.

Universal upper bound remains12; goal now is forcing such a one-dominating dense core or a twice-dominating one of rho<=22.
