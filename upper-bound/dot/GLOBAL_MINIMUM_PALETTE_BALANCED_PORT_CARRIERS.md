# Global minimum-palette balanced port carriers, multiplicity charge, and unavoidable non-tight membership

1 January 2027, 09:31 UK. **Universal upper bound remains 12.** Return to GLOBAL_MINIMUM_PALETTE_PORT_SYSTEM with a nonseparator, arbitrary-size all-colouring argument. No BK, no finite-order search. Here the choice of minimum class is over ALL original degree11 deletion roots, rather than one fixed root; the secondary extremum forces a genuine global consequence.

## 1. One extremum and all colour-pair component inequalities

Let G be arbitrary globally order-minimal biplanar non11, L its original degree11 vertices (nonempty by Euler). Among EVERY x∈L, EVERY proper 11-colouring f of G-x, and EVERY label class A, choose minimum cardinality m=|A|; subject to this maximize
    W(A)=sum_{v∈A}(d_G(v)-11).
We may use lexicographic maximum of original-high count first and W second when specified. Denote colour a of A, a0 its unique neighbour at x. P=A union {x} has exactly the edge xa0; S=G-P properly 10-coloured. For every proper 10-colouring of S, the same A with label a extends G-x and retains the global minimum m. Every p∈P sees all ten other labels: x by noncolourability/rainbow and other ports by minimality of m.

For any other label b, B its colour class in S. In EVERY connected component C of the original bipartite A-B interaction graph, swapping the labels in C is legal in G-x. Hence
    |B∩C| >= |A∩C|,
or the global minimum class shrinks. If equality, the swapped class is also globally minimum, so by secondary choice
    W(A∩C) >= W(B∩C)
(and high count inequality if that was selected first). This is a simultaneous Kempe component inequality for every b and every colouring of S, not merely a singleton exchange.

Let l_C=#A-vertices of degree1 into B in C, and r_C=sum_{p∈A∩C}(d_B(p)-2)_+. Connected edge bound and e(C)=2|A∩C|-l_C+r_C give
    l_C <= 1+r_C-(|B∩C|-|A∩C|) <= 1+r_C.
Components consisting of isolated B vertices satisfy this too; no isolated A. Thus in a component with no degree>=3 A port, at most ONE singleton A-contact in the entire component, not just per neighbour. If there is one, the component is a tree and balanced.

## 2. Aggregate multiplicity rather than only number of overlapped neighbours

For w in B, consider how many adjacent A ports have w's label singly vs multiply represented at that port. The overcount of singleton contacts beyond one at a vertex, summed over the vertices of C, is at most r_C: if l_C>0 there is at least one occupied singleton-neighbour position, so excess <=l_C-1<=r_C. Add all repeated contacts. Across ALL ten other labels in the same f,
    sum_{w∈S} (|N(w)∩A|-1)_+
       <= sum_{p∈A,b:m_b(p)>=2} m_b(p)
          + sum_{p∈A,b}(m_b(p)-2)_+
        = 2 sum_{p∈A}(d_S(p)-10).
Here m_b(p)=number of b neighbours; every label occurs. This charges total excess multiplicity at ORIGINAL contact vertices, not simply their number. In particular
    |N(A)∩S| >= 20m-e(A,S).
Weights and contacts are not independently chosen per root. The upper bound on m and growing degree budget still prevent this alone implying contradiction.

## 3. Actual rooted colour-pair carriers connect the two conflicting ports

For every label b, form the bipartite P-B graph (IGNORE the sole internal edge xa0). Its component C_b containing x MUST contain a0: otherwise swap the pseudo-class a and b on that component, turning x to b, its a0 neighbour staying a, all other P-B adjacencies proper by component swapping. This would fully colour G (only initial conflict was xa0). Since x has just one b-neighbour r_b, removing x leaves the connected A-B component of G-x containing r_b and a0. Write A_b=A∩C_b, B_b=B∩C_b. The above size and balanced-weight inequalities apply to these sets.

Call b simple if a0 has exactly one b-neighbour and NO A-vertex in C_b has three or more b-neighbours. In the A-B component all A degrees into B are 1 or 2 and at least a0 is singleton. Therefore C_b-x is balanced, its only singleton A vertex is a0, and it is a tree. In particular every other A vertex of this component repeats its b-label exactly twice. The unique path from x to a0 runs through duplicate A ports; if x's b-neighbour and a0's b-neighbour differ, at least one such port lies on the path. These are actual simultaneous ten rooted components, not independently chosen Kempe links.

Every nonsimple label must be a repeated label at a0, or a label of multiplicity >=3 at some other A vertex. With δ_p=d_G(p)-11>=0, a0 has d_S-10=δ_{a0} repeat excess, and other ports have d_S-10=δ_p+1. Thus the number of nonsimple labels is at most
    δ_{a0}+sum_{p in A-{a0}} floor((δ_p+1)/2)
    with zero term when δ_p=0
    <= W(A).
Indeed each count of a label of multiplicity>=3 consumes at least two repeats; for δ>=1 floor((δ+1)/2)<=δ, for δ=0 no such label (floor(1/2)=0). This uses actual repeat incidence counts in the SAME fixed f.

For each SIMPLE b, balanced swapping is available, so W(B_b)<=W(A_b). In particular every high r_b forces weight inside A_b. In the variant maximizing high count first, if A contains no original high, B_b cannot contain a high. Hence for every x with this globally extremal class high-free,
    #original high neighbours of x <= #nonsimple labels <= number of d12 vertices of A
(the a-labelled neighbour is in A, not high). This applies also to every new actual low-root colouring attained by low-only singleton moves preserving the class extremum.

## 4. Universal unavoidable non-tight vertex in an extremal minimum class

Suppose W(A)=0 in the globally maximum-excess minimum-cardinality class. Then ALL A vertices have original degree11. Every other port has exactly one duplicated label in S, a0 none. Hence EVERY b simple and balanced. W(A_b)=0 forces W(B_b)=0, in particular all ten r_b original degree11. The a-labelled neighbour a0 too. Thus N(x) entirely original degree11.

Vacancy transfer along ANY original L-L edge preserves a proper deletion colouring, since an original degree11 vacancy sees all 11 colours exactly once. It preserves the cardinality of every colour class and the total W of A: if the transferred label is a, swap a low vertex into A and another low vertex out; otherwise A unchanged. Therefore at ANY root reached through the connected original L component of x, the transported A is still globally minimum and maximizes W=0. Reapply the simultaneous simple-carrier conclusion to that root: ALL its neighbours are original L. Consequently the whole original L component has NO exterior neighbour, so by connectedness it equals G. Then G has maximum degree11 and is non11-colourable, contrary to Brooks (would require K12, impossible biplanar).

Thus **for EVERY globally minimal cardinality m there exists a proper original degree11-deletion colouring whose m-element class contains an original degree>=12 vertex**, and any maximum-W tie choice has W(A)>0. This is an actual all-order contradiction to the hypothesis that optimum classes were purely tight, derived via arbitrarily long compatible low vacancy moves. It does not establish a high vertex of degree>=13 in A and is not a bound on the total number of such classes.

For maximum-high-count then maximum-W tie selection, if the optimal A is high-free, its d12 vertices must pay the nonsimple-label budget at EVERY root in the entire reachable original L component. Those non-L members of A are unchanged by low-only movement. More general high-containing A controls simple rooted carrier weights, and repeated port p≠a0 can occur in simple components only for its duplicated labels. Thus the simple root-neighbour weight is at most 10δ_{a0}+sum_{p≠a0} min(10,δ_p+1)δ_p (no cross-root summation). This keeps the obstruction as explicit class-wide degree-excess resource rather than unquantified port graph order.

## 5. Limit and next direct target

Need show the forced non-tight membership and exceptional-label payment itself violates Euler or make an actual optimal balanced move that removes the exception. The class size m can grow, and d12 ports may pay W without consuming original high Q; high ports may be reused in different roots. No globally bounded charge across all original L components has been established. The user wants a universal contradiction, so do not treat the positive W conclusion as completion. It is a rigorous obstruction to a whole all-tight minimum-palette route, and the nonsimple carriers give a sharper all-size target. Upper bound remains12.

## 6. At least four root-neighbour labels need actual repeated A contacts

For any actual ten-colouring of S from the minimum port system, call w in N(x)∩S clean if EVERY A neighbour of w sees f(w) exactly once among its S neighbours (vacuous if none). Every clean w must be adjacent to a0: otherwise the singleton exchange J={w} moves x and all touched A ports independently to f(w), assigns w label a, and leaves a0 at a, yielding a full proper 11-colouring. Thus clean w are common neighbours of x,a0, with singleton label at a0.

Two distinct clean w,z cannot be nonadjacent in G. If so choose J={w,z}, independent, recolour both to a and move all touched ports to a captured singleton label. They have distinct initial labels because N(x) rainbow. Both x and a0 are touched by both w,z and can take DIFFERENT labels f(w),f(z), respectively; other A ports independent, can take whichever touched singleton label. This is a full colouring, contradiction. Therefore clean root neighbours are a clique in the common neighbourhood of adjacent x,a0; by no-K9 at most6.

Consequently **in EVERY such actual colouring, at least 4 of the 10 root S-neighbours carry a repeated label at some A port.** Their four different labels require at least four repeated-label groups among ports, all in the simultaneous rooted A-B components (the neighbour itself is r_b). Each port has <=d_S(p)-10 such groups, so
    4 <= sum_{p in A}(d_S(p)-10)=m-1+W(A),
or m+W(A)>=5. This is stronger than counting only missing-a0 contacts; uses an actual two-vertex independent exchange and no-K9. In particular if m=1 the sole port a0 must have d_G>=15. More importantly combined with Section3 it forces at least four genuine duplicate-carrier labels even if the two endports nearly have identical neighborhoods. No fixed-order assertion: m grows with G, and upper W remains unresolved.

## 7. Simultaneous ALL root choices and block permutations retain the same global palette extremum

Let R be the original L component of the chosen root x, fix exterior f outside R. Its canonical bad Gallai block palettes are unique. Root the block-cut tree at ANY y in R and independently bijectively colour outward clique vertices or alternate outward odd-cycle paths, as in GLOBAL_COMMON_STATE_BLOCK_CONTACT_DEFICIT. Every such actual G-y colouring has EXACTLY the same cardinality of EVERY colour class: each clique uses each of its palette labels once among outward vertices, each odd cycle uses each of two palette labels (length-1)/2 times, regardless of entrance vertex or orientation. The exterior remains fixed. Since all vertices of R are d11, the weighted degree-excess W of class a (and high count) is also unchanged.

Thus ALL these colourings are simultaneously globally extremal. In particular every fixed exterior A-port p must see all ten other labels for EVERY rooted orientation and every independent block assignment, even when the vacancy root is NOT adjacent to p. The missing-exterior-label guarantee theorem applies for ALL y in R, not only y in N_R(p): with t=|N_R(p)|, structural t_B,g_B as in that note, 
    max_{y∈R} [1_{y∈N_R(p)} + sum_B(t_B(y)-g_B(y))]
           <= t-|M_p| <= d_G(p)-10.
This accounts for all possible extremal root positions in the same fixed low block forest.

A particularly concrete consequence: take ANY clique block D of R. Vary the vacancy y over D, keep all OTHER block outward assignments fixed (their entrances towards D are unchanged), and independently assign the palette P_D bijectively to D-y. All these colourings remain extremal; every vertex outside D retains its colour. For ANY exterior port p of colour a:
* if a∈P_D, p must have NO neighbour in D, since any D vertex can receive a in a generated proper colouring;
* if a∉P_D and p touches D PARTIALLY, then every one of the ten other labels must occur on its neighbours OUTSIDE D. Indeed any b∈P_D can be assigned to a nonneighbor of p in D by choosing another vertex as vacancy and permuting, while outside D unchanged; if b missing outside, p would have an unused colour, violating minimum m. Labels outside P_D necessarily occur outside D anyway. Hence |N(p)∩D|<=d_G(p)-10.
* If p original d12 and has exactly two partial contacts in D, its ten exterior neighbours (outside D) must be rainbow in the ten other labels. Thus in any rooted block colouring with root y in D all its repeats are precisely labels of its currently coloured D neighbours, never labels outside P_D. Such a port cannot pay a repeated contact of colour outside P_D at a private D-root.

This is genuine simultaneous control over ALL root positions and permutations at an arbitrary original L component, not optimisation over mutually incompatible states. For a whole L component which is a clique D with a in its palette, all A ports exterior to D have no D contacts, so their repeated-contact status is FIXED while the root and assignments vary. The unique internal A vertex is low11 and has no repeat in S (it is a0). By Section6 every root y in D has >=4 neighbours in the fixed set Z of exterior vertices whose own label repeats at some exterior A port: e(D,Z)>=4|D| in ONE original graph. If a not in P_D instead, every vertex of D has exactly one exterior a-coloured neighbour, and either one full A port covers D or the distinct partial A ports partition its vertices into sets of size <=d(p)-10. These give explicit block/global contact obligations; no inequality yet makes all of them impossible under Euler, especially for singleton low components or high-free roots.
