# Iterated frozen stripping: exact Kempe inheritance and unguarded boundary payment

2 January 2027, 04:25 UK cycle. **Universal bound remains 12.** All-order obligation for arbitrary globally order-minimal edge-maximal biplanar non11 G and unrestricted high H: force the stripped graph or its actual port constraints to contradict colourability/degree capacity. This cycle uses the same actual minimum-palette P=A+x, S=G-P from GLOBAL_FROZEN_CLIQUE_STRIPPING_AND_EFFECTIVE_PORTS (or the previous harmonic forest version with tight ports in place of x). No BK, no finite-order search. The main new result charges every unguarded frozen-clique boundary edge to an actual repeated colour at its original exterior endpoint, simultaneously; these endpoints remain universally frozen after stripping. This enables arbitrary rounds of propagation.

## 1. Genuine indefinite stripping of one common residual

For any 10-colourable induced R, call a vertex frozen if in EVERY proper 10-colouring it sees all nine other labels. Let B(R) be the frozen vertices of degree exactly9 in R. Prior proof: B(R) has disjoint clique components C of size c<=8, neighbours outside B(R) have degree>=10, every proper colouring of R-B(R) extends, each outside boundary row N_{R-B(R)}(w) for w in C is rainbow of size 10-c and identical colour set Q_C across C in EVERY colouring. Each clique has independently permutable list J_C=[10]-Q_C of size c. Moreover removing B(R) does not separate any connected component of R.

Starting R_0=S, let B_i=B(R_i), R_{i+1}=R_i-B_i, stop at first empty B_i. This is a finite process for every arbitrary finite G, not a finite-order restriction. Each nonempty B_i has nonempty outside boundary (c<=8, degree9) and each clique attaches to a single connected component of R_{i+1}. Since S is connected by the two-page separator argument, every R_i is connected and the terminal R_* is nonempty, 10-colourable, with NO frozen d9 vertex. Every proper 10-colouring of R_* extends through all the prior layers. No assumption that R_* is 9-colourable or bounded in size.

Fix one proper 10-colouring f of S and restrict it to all R_i. For any two distinct labels a,b and a removed clique C:
* If both a,b in J_C, their two C vertices form an isolated edge of the current a-b graph (outside all colours Q_C).
* If exactly one, its single C vertex is a leaf of the current a-b graph, with exactly ONE neighbour of the opposite label in the later graph, by the rainbow boundary row.
* If neither, nothing is removed from that pair graph.
Thus no stripping round merges/splits surviving Kempe components or deletes a cycle. In reverse, every a-b graph of S is obtained from that of R_* by adding isolated edges and attaching leaves. In particular ALL its two-colour cycles lie entirely in R_*, and every connected a-b component of S intersects at most one such terminal component. If k_ab(R) denotes number of connected components of its actual a-b induced graph (isolated vertices counted), then
    **k_ab(S)=k_ab(R_*) + #stripped cliques C with {a,b} subset J_C**,
    sum_{a<b} k_ab(S)=sum_{a<b}k_ab(R_*)+sum_C binom(c,2).
This holds for every f, not just one chosen state. A component disjoint from terminal R_* originates as one isolated edge, with only leaf attachments thereafter. This is exact all-length Kempe inheritance, not a bound on path length. A tight port requires all relevant two-colour neighbour pairs lie in the same component, so those carriers must either reach one terminal pair component or share a single originating clique edge.

In degree terms a stripped C has c(10-c) edges to later vertices, and each v in C has exactly d_G(v)-9 edges to EARLIER vertices (original P plus older layers). Let l_C count original d11 in C, Q_C^excess=sum original q=d_G-12 over highs in C (distinct notation from the boundary colour palette Q_C). Its outgoing minus incoming incidence is
    c(7-c)+l_C-Q_C^excess.
For U union all stripped vertices, R_* terminal, telescope earlier-to-later contacts:
    **e(P union U,R_*) = e(P,S)+sum_C[c(7-c)+l_C-Q_C^excess]
                       = 10|P|+sum_{p in P}r(p)+sum_C[c(7-c)+l_C-Q_C^excess].**
Only original contacts, no reuse across layers. Two bipartite planar pages give e(P union U,R_*)<=4|V|-8 when |V|>=3; small cliques have positive flow while c=8 can consume it. This does not by itself contradict arbitrary residual size.

## 2. Partial boundary exposure propagates universal freeze to the next layer

At any stage R, write B=B(R), R'=R-B, boundary palette Q_C and clique list J_C as above. For any w in R' adjacent to at least one vertex of C, its label b belongs to Q_C. In EVERY proper colouring g of R', w sees all other labels of Q_C among its R' neighbours: if some such d were absent, recolour w alone to d. One boundary row of C containing w already contains another d vertex and would cease to be rainbow, impossible since every R' colouring extends. If w touches C partially, it also sees ALL J_C labels in R': otherwise recolour w to some absent a in J_C. The touched row would change its palette b->a while an untouched row retains Q_C, impossible. Consequently

    **Every partial boundary vertex of any stripped clique is universally frozen in the next graph R'.**

This remains true when simultaneously stripping ALL B cliques. If its degree in R' is 9 it must be stripped in the next round; degree<=8 is impossible. At the final stripping round, any partial boundary endpoint in R_* must therefore have degree>=10. If an original low terminal vertex has too many earlier contacts for that, it can only be completely adjacent to last-round cliques it touches. This is forced propagation, not an independently chosen artificial list.

## 3. Stronger unguarded exposure from the actual tight port

Return to first-stage S, B, S0=S-B, P actual minimum palette. T={p in P:d_S(p)=10}; x in T. (In the 02:25 harmonic-forest partition take T to be its actual tight nonroot ports; same universal rainbow assumption and same proof. Do not import unrelated harmonic exchange objective into minimum palette.) Every p in T sees exactly one neighbour of each label in EVERY proper 10-colouring of S. For each pair a,b these two neighbours lie in the SAME a-b component: otherwise swap that component and free one colour at p, violating universal rainbow. By clique permutation, any C it touches in B is completely touched.

Fix C with at least one such p complete to C. For w in S0 adjacent to C but NOT p, fix ANY proper colouring of S0, let b=g(w) in Q_C. Pick one row vertex u of C adjacent w and ANY a in J_C, extend to S and choose a permutation giving u colour a. It is p's unique a-neighbour. Its unique b-neighbour in S is w, which differs from p's b-neighbour z, since w misses p. By the pair-component property there is an a-b path from u to z. It begins u,w, and the NEXT vertex after w is an a-vertex outside B: a vertex in B has degree1 in that pair graph and cannot be internal to this simple path (the target z is b). Therefore w has an a-neighbour in S0, for every a in J_C, in the original fixed g. Section2 already forces all other Q_C labels at w. Thus

    **If w touches C and misses ANY tight port p complete to C, then w is universally frozen in S0.**

This is stronger than partial exposure: it holds even when w is complete to C. All such w see *every* J_C colour on actual remaining neighbours in EVERY colouring of S0. No paths from separate colourings are added as disjoint; only their existence forces actual local contacts for the same fixed g.

Define T_C={p in T: p complete to C}. For T_C nonempty define guard set
    W_C={w in S0: w complete to C AND w adjacent to every p in T_C}.
All boundary vertices outside W_C are universally frozen in S0, by Section2 if partial, Section3 if missing a port. They see every J_C colour on actual S0 neighbours. If d_{S0}=9 they are in the NEXT stripping layer, if <=8 impossible. If c=7 then W_C is EMPTY: C plus such w plus any p in T_C would form K9. For c=6, W_C is independent (two adjacent guards plus C and a fixed p form K9); if C and p all original lows, no-low-K8 from repo additionally forces every guard originally high (this last only depends on that repo proof). No assumption any size6/7 clique actually occurs.

## 4. One common, non-reused boundary debit

For EACH C with T_C nonempty, mark all actual edges C-w for boundary w outside W_C. Also for any C with T_C empty, mark all its edges to partial boundary vertices (Section2). All edges counted once, in the SAME graph and partition, independent of which port/path proved they are marked. Every marked endpoint w in S0 is universally frozen in S0, and for every marked neighbouring vertex v in C, its f(v) is already used on a neighbour of w in S0 in every proper original colouring. In particular deleting all these marked contacts leaves every one of the nine neighbour labels still seen by w (w is outside B but adjacent to it, hence universally frozen in S). Therefore if M(w) counts its marked B contacts,
    **M(w) <= d_S(w)-9 = d_G(w)-9-d_P(w).**
Even if many B cliques have overlapping palettes or share w, this charge is EXACTLY non-reused: each marked edge removes a separate incidence while its colour survives on an actual S0 neighbour. The stronger degree formula is M(w)<=d_B(w), and d_{S0}(w)>=9 itself. Define M total marked contacts, W endpoints. Summing gives
    **sum_{C:T_C nonempty} c(10-c-|W_C|)
       + sum_{C:T_C empty} e(C,partial boundary)
       = M <= sum_{w in W}(d_G(w)-9-d_P(w)).**
Original d11 pay at most 2-d_P, d12 at most3-d_P, original high at most q+3-d_P. At any marked endpoint NOT stripped in the next layer, universal freeze requires d_{S0}>=10, so its total B contact capacity tightens to d_G(w)-10-d_P(w). In particular complete contact from a size7 clique with a tight port costs seven edges at one marked w, forcing d_G(w)>=16+d_P(w), genuine original high excess q>=4+d_P(w). Any low endpoint must use at most two or three (less its P contact count) of that clique's contacts.

This is an all-order actual incidence constraint, not the claim that paths provide disjoint capacity or a local sufficient repair. It strengthens the prior partial-contact budget on ports by charging the OTHER side, including fully adjacent boundary vertices which fail even one actual tight-port guard.

## 5. Limitation and next universal obligation

The residual stripping can stall immediately (B empty), and original degree12 vertices may pay many separate small guarded/unguarded incidences. The cut identity and marked-edge charge do not yet contradict Euler L-Q>=24. Need force propagation to encompass original excess, show enough tight-port-anchored blocks escape any low capacity, or switch to a genuinely different global argument. No assumption large clique occurs, no proof of 11, no bounded-order progress.
