# Exact simultaneous tight-separator capacity and its biplanar equality case

1 January 2027, 07:37 UK. **Universal upper bound remains 12.** Follow the connected tight-region nonseparation theorem, now allowing arbitrarily many disconnected tight components to block different shore permutations. This establishes a stronger global necessary inequality (and an exact classification at its equality) for EVERY minimal original degree-11 separator. No finite-order enumeration, no BK. The last refinement from K9-free to no-low-K8 is explicitly dependent on the repository's no-low-K8 theorem.

## 1. Component-weight strengthening of the mixed-cut inequality

General graph: G vertex-critical (k+1)-chromatic, S consists of degree-k vertices. Assume partition A,S,B has no A-B edge, both shores nonempty, and EVERY s in S has a neighbour in BOTH shores. This applies in particular to an inclusion-minimal a-b vertex separator: take A the component of G-S containing a, B the remaining components (every s also touches the component containing b, by a-b minimality). Components of G[S] are Gallai trees, possibly singleton.

Write C for one such component, d_v=d_C(v), δ(C)=min d_v, and a_v,b_v for exterior neighbour counts in A,B, so a_v+b_v+d_v=k and a_v,b_v>=1. Fix ANY proper k-colourings f_A,f_B. Independently permute the colours of A relative to the fixed B-colouring (uniform random permutation pi). Let E_C be the event that C cannot colour from the residual lists. Noncolourability of G means the events E_C COVER the entire permutation space; the same tuple of exterior colours is used for every component.

By tight degrees, a bad event E_C requires that at EVERY v in C all exterior neighbours have distinct colours. One duplicate gives a surplus list somewhere and the connected C greedily colours. If f_A or f_B already repeats at a vertex, E_C is empty. Otherwise for each v,
    Pr(E_C) <= Pr(pi(F_A(v)) disjoint F_B(v))
            = binom(k-b_v,a_v)/binom(k,a_v)
            = (k-a_v)!(k-b_v)!/(k! d_v!).
For fixed d_v and a_v+b_v=k-d_v with both positive, this is at most (d_v+1)/k, achieved at a_v=1 or b_v=1 (factorial log-convexity; strict otherwise). Taking the best vertex in each C, then the union bound over ALL actual components, gives

    k <= sum_C min_{v in C} [ k * (k-a_v)!(k-b_v)!/(k! d_v!) ]
      <= sum_C (δ(C)+1).                                      (1)

Unlike main upper-bound/mixed-cuts/NOTE.md's |S|>=k for an all-tight separator, (1) charges the MINIMUM INTERNAL DEGREE of each entire component, not its order. This can be much stronger for an arbitrarily long block tree. E.g. a component with a leaf edge contributes at most 2 regardless of size before geometry. A connected tight separator excluded by the previous ownership theorem, independently of this inequality.

## 2. Exact simultaneous permutation masks, not independent local bad patterns

The bound above can be sharpened without any assumption of independence of E_C. For the same fixed actual exterior colourings, form the k-by-k matrix M_C, indexed by colour i on A and colour j on B. For each v let n_i^A(v),n_j^B(v) count exterior neighbours carrying those labels. Put M_C(i,j)=1 iff BOTH:
- for every v, n_i^A(v)+n_j^B(v)<=1;
- the vertices v with n_i^A(v)+n_j^B(v)=0 are precisely a disjoint union of whole blocks of C (each such block contributes all its vertices). For a singleton C the block collection is empty.
In other words, the indicator of this residual colour's presence is exactly a sum of disjoint block-incidence columns; that collection is unique by leaf-block elimination.

Then E_C holds for pi **iff M_C(i,pi(i))=1 for EVERY i**. Forward: tight degree-list obstruction supplies those block palettes. Reverse: all exterior labels are distinct at every vertex and each colour supplies a disjoint block collection, giving block membership palettes with disjoint union equal to residual lists at EVERY vertex. Summing incidence equations over all k colours gives d_C(v) at each v. The vector of block required palette sizes (s-1 for clique K_s, 2 for odd cycle) also gives d_C(v), so incidence column independence forces exactly those prescribed sizes. The standard bad degree-list characterization gives noncolourability. Singleton handled by empty list. Thus exact necessary global condition for EVERY pair of shore colourings:

    union_C {perfect matchings of M_C in the k-by-k palette bipartite graph}
        = all k! permutation matchings,
    sum_C permanent(M_C) >= k!.

Equivalently a full colouring would be obtained by ONE permutation matching hitting the complement (forbidden pair matrix) of EVERY C. This captures shared colour alignments across arbitrarily many components, rather than multiplying separately favourable events. All matrices are derived from actual exterior colourings and the original Gallai trees; no enumeration of graph orders or assertion that the hitting matching is unavoidably present yet.

## 3. Page geometry discounts singleton and leaf-edge components

Now G is a globally vertex-minimal edge-maximal biplanar non11 graph; k=11, completed spanning simple triangulations T0,T1. S as above subset original L (degree11), A-B no edges. Every s touches both shores.

If d_v=0, in each page the entire cyclic link of v lies in a SINGLE shore: it is connected by consecutive facial edges, no A-B edges. Both shores touched, so one page link each, at least 3 neighbours in each shore. Therefore for singleton C, the bad event has probability at most 1/binom(11,3)=1/165, contribution at most 1/15 to (1), as opposed to nominal 1.

If d_v=1, each page link has at most one S-position; remove it and remaining cyclic path must lie in just one shore (nonempty, page degree>=3). Both shores touched, so each side has >=2 neighbours. Now a_v+b_v=10, both >=2, giving maximum at a=2,b=8, probability 3/55. Thus any component with δ(C)=1 contributes at most 3/5.

If n_0 and n_1 count separator components with minimum internal degree 0 and 1, we obtain the new arbitrary-size simultaneous capacity constraint

    **n_0/15 + 3 n_1/5 + sum_{C:δ(C)>=2}(δ(C)+1) >= 11.**      (2)

This uses actual criticality plus ORIGINAL completed page topology. Every minimal all-degree11 separator must satisfy (2), must be disconnected by the previous nonseparation theorem, and by the previous exclusivity theorem must support two edge-disjoint page-exclusive cycles (more generally beta>=2(c-1) for c shores). In particular components with arbitrarily many pendant-block vertices can contribute less than a single ordinary separator unit in (2). Not a charge over separately chosen separators.

## 4. Exact equality in the coarser component inequality

Suppose sum_C(δ(C)+1)=11 in the arbitrary minimum biplanar setting. By (2), n_0=n_1=0. In fact the next argument only needs no singleton components, so is worth recording for all nontrivial components.

For EVERY fixed pair of actual shore-colourings, all inequalities in (1) and the union bound must be equalities. Each event E_C is exactly the disjointness event at a minimum-degree vertex v. At that vertex, exactly one of a_v,b_v equals 1: both counts positive, extreme split necessary; δ(C)<=7 by Gallai forest plus no-K9 (leaf block bound), so exterior count>=4 and the orientation is unique, fixed by actual degrees, not the chosen colouring. Say A is the singleton side, its neighbour colour is a, D is the complement of the B-neighbour labels, |D|=δ(C)+1>=2. Thus
    E_C = {pi : pi(a) in D}.
(The opposite orientation is a column event pi^{-1}(b) in E of the same size.)

For every w in C, all exterior neighbours must have distinct colours for every pi in this event. If an A-neighbour has label a' different from a, choose c in D and a B-neighbour label b' different from c (possible since |D|>=2 and w touches B); extend pi(a)=c, pi(a')=b'. This causes a duplicate at w in the supposed bad event. Hence every w in C has exactly ONE A-neighbour, colour a; the labels of B-neighbours at w avoid D (vary pi(a) over D). In particular the boundary towards A is monochromatic throughout C for this f_A. Also the whole-block partition of C exists: for c in D and another c' in D, choose pi(a)=c, then c' belongs to ALL residual lists and thus the blocks whose palette contains c' partition all vertices of C. Those blocks have palettes containing all δ(C) colours of D-{c}, by unique incidence decomposition.

Because the events cover all permutations and their probabilities sum to 1, they are pairwise disjoint. Two non-singleton row events with different row indices always intersect (choose distinct images from their sets of size>=2). A row and a column event of sizes>=2 likewise always intersect: choose image for the row other than the specified column, and preimage for the column other than specified row, extend the two disjoint pairs. Therefore ALL components have the SAME singleton-neighbour orientation, say A, and SAME A-colour a; their allowable sets D_C partition the 11 labels. Orientation is determined by actual counts at the minimum-degree vertices, hence same for every pair of shore-colourings. Thus all vertices in N(S)∩A receive a common colour in EVERY proper 11-colouring of A (not necessarily same named label across different colourings).

## 5. Biplanar equality classification by isolated-page edge augmentation

At any a0 in A adjacent to s in S, in a page containing a0s, the two consecutive neighbours of s in the cyclic link of a0 are adjacent to s. Neither can lie in A (s has exactly one A neighbour), nor in B (no A-B edges). They are therefore in the SAME S component as s. Repeat along the link: EVERY page neighbour of a0 lies in that component. In particular a0 is isolated in that page of G[A].

If distinct a0,a1 lie in N(S)∩A, they are nonadjacent (always same colour in proper A colourings). Add edge a0a1 in that page of G[A], repositioning isolated a0 if necessary. The resulting graph is biplanar, strictly smaller than G, but non11-colourable by the forced equality of a0,a1. Contradicts global minimum order. Thus N(S)∩A consists of ONE vertex x.

Every s touches x, and if A contains any other vertex, deleting x separates A-x from S union B, contradicting ordinary vertex-critical 2-connectivity. Thus A={x}. This also handles the possibility the initially grouped shore was disconnected (G connected and every component must touch S).

In each page the cyclic link of x lies in a single S component. Since S=N(x), there are at most two S components, and at least two (by (1) and Gallai/no-K9, or the prior tight-region nonseparation theorem). The links are disjoint and each is a spanning cycle of its respective component. Thus each of the two components is one Gallai block, a clique or odd cycle. An odd cycle of length >=5 contributes δ+1=3, requiring the other component a clique K8 (weight 8) to sum to 11. But together with x that is a K9, impossible in biplanar G. Hence both are cliques with sizes summing to 11, each <=7 since joined to x. The possibilities are 4+7 and 5+6. x has degree11, so invoking the repository's no-low-K8 theorem rules out 4+7 (x joined to K7 all original degree11). The only remaining equality is

    **S=N(x)=K5 disjoint union K6, x original degree11**, 
    with disjoint page links, and every vertex of S also original degree11.

This is the paired-clique tight root (not asserted reducible by this argument). Thus EVERY inclusion-minimal all-degree11 separator of EVERY arbitrary-order candidate, other than this neighbourhood type (4+7 also without no-low-K8), has strict sum_C(δ(C)+1)>=12. Equality forces a SINGLE isolated shore with that neighbourhood, not a general large separator. The proof uses only criticality, simultaneous shore permutations, Gallai lists, original completed pages, and minimum order; no conditional BK.

## 6. Limit

We have not shown an all-L separator exists in every counterexample or that its component capacity must be <=11. Nor does the exact permutation mask cover alone force a matching hitting all forbidden masks. These are universal restrictions on an actual arbitrary-size separator; (2) and equality classification are strict new capacity conditions, not a proof of the Earth–Moon bound. Next global direction: derive existence of a forbidden matching or a too-small component capacity from the original Euler deficit / high contact overload, or use actual root palette-class residual supports to bypass separator existence. Upper bound remains 12.
