# Deficit-minimized exterior: full original branch charge and five-pair cycle-rank overload

2 January 2027, 12:25 UK cycle. **Universal upper bound remains 12.** Direct arbitrary-order obligation: for every globally minimum-order edge-maximal biplanar non-11-colourable G, with arbitrary original high-induced graph H, extract a simultaneous paired-palette cover whose required cycles cannot be paid by original non-tight degree units. The preceding research bounded branch surplus only near true sole-obstruction roots, leaving interior junctions uncharged. This note **closes that original-degree charging gap throughout an entire original lift** by choosing a common exterior colouring via a different potential, and counts all five pair groups including those with no nontrivial candidate comparison. No BK, no no-low-K8, no graph-order enumeration.

## 1. A common exterior minimizer charging all eligible-root contacts

Fix ANY nonempty independent R contained in original degree-11 set L. Put S=G-R. Fix ANY partition of the 11 labels into groups K_1,...,K_t of sizes k_i. S has a proper 11-colouring by minimum order. For a proper f of S, let n_i(r) be the number of neighbours of r in S whose label is in K_i. Since R independent and every r has original degree 11, sum_i n_i(r)=sum_i k_i=11. Define
    p_f(r)=min_i (n_i(r)-k_i) <= 0,
    A_f={r∈R:p_f(r)=0}.
Thus A_f is exactly the set of roots whose neighbour group counts agree with the group sizes. Call these GROUP-ELIGIBLE, not necessarily rainbow-capable within the particular component product. The distinction matters: a within-component duplicate can make an eligible root's event impossible, but it is still in A_f.

Choose f minimizing over ALL proper 11-colourings of S the integer potential
    Φ(f) = e_same(f) + sum_{r∈R} p_f(r),
where e_same counts original edges of G[S] whose endpoints are in the SAME palette group, once per edge. No assumed sole-obstruction state; actual criticality ensures that EVERY f blocks at least one root (else fill R independently), so A_f is nonempty at the minimizer.

For any exterior w of group K_i, write d_j(w)=# S-neighbours of w in group K_j and
    D(w)= d_i(w) + |N_G(w)∩A_f|.
All edges of w to group-eligible roots are counted in D, regardless of which roots will be in a minimal cover and whether their candidate comparison is currently satisfied.

For each j≠i, define b_j(w) as the number of adjacent ineligible roots r in R-A_f for which j is the UNIQUE index attaining p_f(r). The b_j count disjoint neighbour sets. Suppose some label c in K_j is absent from the S-neighbourhood of w. Recolour w to c; this is a proper colouring of S. The edge-energy change is d_j(w)-d_i(w). For EVERY eligible adjacent root, the old deficits were all zero, and transferring one contact from i to j makes the new minimum -1, so its potential change is exactly -1. For an ineligible adjacent root, the minimum can increase by at most 1, and can increase only when j was the UNIQUE minimizing deficit: if some other index attains the old minimum, its deficit is unchanged or decreases. Therefore
    0 <= Φ(f')-Φ(f) <= d_j(w)-D(w)+b_j(w),
    hence d_j(w)+b_j(w) >= D(w).                     (1)
If instead all k_j labels of K_j occur at neighbours in S, then d_j(w)>=k_j.

Consequently, if D(w)>=max_{j≠i} k_j, then EVERY j≠i satisfies d_j(w)+b_j(w)>=k_j. All these charges are disjoint ORIGINAL edges, and disjoint from the D(w) edges; there is no repeated counting even if many roots are outside a chosen cover. Thus
    **D(w)>=max_{j≠i} k_j ⇒ D(w)<=d_G(w)-(11-k_i).**  (2)
More generally the same proof gives the exact inequality
    **d_G(w) >= D(w) + sum_{j≠i} min(k_j,D(w)).**     (3)
This also follows when D(w)=0, and makes no assumption on the degree of w or on private states.

Specialize henceforth to five pairs and one singleton. For a pair vertex, if D>=2, (2) gives D<=d_G-9; if D<2 this bound holds automatically since d_G>=11. For singleton vertices similarly D>=2 implies D<=d_G-10, and D<=1 otherwise. Hence throughout the entire exterior
    **D(w)<=d_G(w)-9 for every paired w,**
    **D(w)<=d_G(w)-10 for every singleton w.**       (4)

This resolves the previous branch-surplus charge everywhere, including remote interior junctions, roots outside a minimal cover, and vertices never adjacent to an actual sole rainbow root. It is a simultaneous bound in ONE actual exterior colouring, obtained without assuming the desired inequality on arbitrary colourings. Crucially the potential counts deficient group contacts with a negative sign and a MINIMUM, so each ineligible root can be used as a positive-cost contact for at most one alternative group. A potential using total absolute group deficit would not have this disjoint-charge proof.

## 2. Exact consequences at original degree 12

If paired w has d_G(w)=12 and D(w)=3, equality holds in the outside-group budget (3). In a group j≠i with any absent colour, (1) would force d_j+b_j>=3>k_j; this would make d_G(w)>=3+9+1=13, contradiction. Thus
* every one of the nine outside-group labels occurs EXACTLY ONCE on original S-neighbours of w;
* all original neighbours in R are group-eligible and counted in D(w), since D+9 already exhausts the original degree;
* all three D edges are either own-group S edges or eligible-root contacts.

For original degree11 paired w with D(w)=2, all eight outside-pair label-group budgets and the singleton budget are exact (total nine). In particular its singleton label occurs at a genuine S neighbour: if absent, (1) would require >=2 rather than the singleton budget 1. Any missing outside pair label can be paid only from that pair's disjoint b_j allocation. Every singleton vertex of original degree11 has at most one eligible-root contact, and d12 singleton at most two.

The degree12 saturation statement applies to every branch of degree three in any actual paired lift below: such a branch has D=3, ALL D edges must be retained in that lift, and it cannot have ANY original neighbour in R outside the retained cover roots. This is stronger than a numerical branch-unit charge.

## 3. Full five-pair lift, INCLUDING fixed pair comparisons

At the same minimizing f, take the actual product of independent pair-component label permutations (the singleton is fixed). Every state has at least one rainbow root of R. Choose any inclusion-minimal cover C of these events, m=|C|>=1. Each root r∈C is group-eligible; within a pair its two neighbours either lie in DISTINCT actual S components (a nontrivial candidate comparison), or lie in the SAME component and have distinct labels (fixed rainbow contribution). The third possibility, same component equal labels, would make the event impossible throughout the product, incompatible with irredundancy.

For each of the five pairs, construct a multigraph Γ_i on actual S pair-component nodes. Include precisely ONE edge per r∈C for this pair, between the components of its two neighbours. If both neighbours are in the same component include a LOOP, indicating the fixed distinct-label contribution. Thus there are exactly 5m edges across all Γ_i. The previous rank theorem GLOBAL_KEMPE_PERMUTATION_COVER_RANK applies to the nonloop candidate-edge families, and therefore to the rank h of the full disjoint union too (loops have rank zero):
    h <= m-1,     δ=m-h >=1.
This also holds if C is a singleton whose event is always true, when h=0 and all its pairs fixed. Every nonloop edge lies on a cycle, because its endpoints remain connected by the families of all OTHER roots (strict rank inequality); each loop is already a cycle. In particular no represented node has degree less than 2, counting loops twice.

For each represented component, choose a minimal subtree of a spanning tree connecting ALL its actual neighbour terminals from C. Expand each edge, including every loop, into its two ORIGINAL attachment edges from a root copy r to its distinct terminal vertices. Let F_i be the resulting original subgraph for pair i. Contracting the exterior trees and suppressing the degree-two root copies recovers Γ_i, including the loops. F_i has minimum degree at least two: every exterior leaf of a minimal connector tree is a terminal with an attachment, and a one-vertex tree has at least two attachment incidences because its represented component node has degree>=2. Root copies have degree exactly two. All vertices of different pair lifts are disjoint except the IDENTICAL original roots, whose copies are counted separately for the ranks. This produces the exact simultaneous total cycle rank
    **sum_i β(F_i)=5m-h=4m+δ >= 4m+1.**          (5)

This is stronger than counting only nontrivial comparisons, which could have very small total rank. The fixed pair contributions cannot be discarded when accounting for original degree resources. The proof is not an assertion that every candidate or fixed cycle is an independently selectable recolouring.

Every exterior vertex of F_i has degree <=D(w), since the lift contains only own-group S edges and original contacts to the eligible roots C. By (4) this gives the formerly missing inequality at EVERY actual exterior vertex:
    **d_{F_i}(w)-2 <= d_G(w)-11.**              (6)
No need to pass to a smaller list-critical lift, with its possible loss of abstract rank. In particular all original d11 exterior vertices in the full lift have degree exactly 2; there are no uncharged internal branches.

## 4. Simultaneous exact good-cycle versus excess accounting

Call a paired connected component of some F_i GOOD if it is entirely original degree11. By (6) and root degrees it is then a simple cycle. Every cycle in F_i uses at least one original root, since the deleted-root exterior is a forest. Every original tight cycle lies in an actual Gallai block of G[L]. If that block is a nonclique odd cycle the cycle must be exactly that block. If the block is a clique, the independence of R and the proper two-colouring of its S vertices imply the cycle has exactly one root and two exterior vertices, hence is a triangle. Thus good cycles are all odd. No cycle in a component containing a non-tight vertex can itself avoid all non-tight vertices: all original tight vertices have degree 2 in that group, so a cycle of them could not have any edge leaving the cycle.

Let g count good components, z_2 count branch-free components containing at least one original non-tight exterior vertex, and z_3 count components with exterior branch vertices. All non-tight vertices in all groups are original distinct vertices, as each exterior vertex has exactly one group. Put W equal to their set in the full lift, W_2 the non-tight vertices of the z_2 components, W_3 the exterior branch vertices. These latter sets are disjoint, and all W_3 original non-tight by (6). Degree sum gives exactly
    4m+δ = g + z_2 + z_3 + (1/2) sum_{w∈W_3} (d_{F_{i(w)}}(w)-2).
Each z_2 component uses at least one distinct vertex of W_2. Each branch-containing component has positive EVEN degree surplus, at least two; thus z_3 <= half total branch surplus. It follows that
    **4m+δ <= g + sum_{w∈W_2}(d_G(w)-11) + sum_{w∈W_3}(d_G(w)-11)
                 <= g + sum_{w∈W}(d_G(w)-11).**   (7)
This is the required uniform, original excess-unit charge, with no path-length factor, no use of original tight vertices, and no reuse across pair groups. A long d12 path can still pay ONE cycle using one of its vertices; it is not counted repeatedly. The actual total rank (5) does not diminish by replacing the original cover with an induced list-critical subcover.

Every good cycle uses at least one root, and every incidence of a good cycle at a root uses two distinct original L neighbours (distinct groups have disjoint labels at exterior neighbours). Thus
    g <= sum_{r∈C} floor(d_{G[L]}(r)/2).
Combining gives the following actual all-order overload:
    **sum_{w∈W}(d_G(w)-11)
        >= δ + sum_{r∈C} (4-floor(d_{G[L]}(r)/2)).**  (8)
Optional sharp refinements can use original block ownership to count g (a clique block contains at most one independent root, a nonclique odd block can contain multiple roots) and the almost-alternating page restrictions, but (8) needs no such refinements.

For example choose ANY independent R of original degree11 vertices whose original L-degree is at most 7. Such a nonempty R exists: a nonempty G[L] Gallai forest has a leaf-block nonarticulation vertex, and its clique blocks have size <=8 (standard non-biplanarity of K9, not the edge-count bound alone); isolated vertices also qualify. For EVERY minimizing exterior and EVERY irredundant cover C therein, (8) then forces at least **|C|+δ >= |C|+1 distinct excess-units on non-tight exterior vertices of its actual full paired lift**. If every root of R has L-degree <=5 the bound is 2|C|+δ, and if <=3 it is 3|C|+δ. For R a singleton of small L-degree, each pair lift is one odd cycle and non-tight requirements fall on distinct pair groups. For arbitrary larger C this is a rank count, not a claim of vertex-disjoint entire original cycles.

Audit of assumptions: R independent ensures every root retains all eleven actual neighbours in S, and that no lift clique cycle contains multiple roots. Criticality used to colour S and ensure a cover at every product state; edge maximality/page structure not needed for the potential. The earlier rank theorem uses only finite component products and forest consistency, hence applies at arbitrary size. Original Gallai forest is the standard degree-list consequence of vertex criticality, not a statement about all non-tight vertices. Each charged w appears in only one group and W_2,W_3 disjoint. No BK is used and no novelty/publication claim is made.

## 5. Remaining universal contradiction

The important advance is *not* another sufficient repair: it proves the missing uniform branch budget and an unavoidable cycle-rank overload throughout a suitably optimized exterior, for arbitrary original R and G and all high graphs. In particular the preceding note's unchecked interior branch set is completely resolved for this choice of state. The global upper bound is nevertheless still 12: the resource in (8) includes original degree12 units as well as high q(h)+1, and we have no proof that the minimal cover C captures a fixed fraction of all original degree11 roots. Different choices of R/f cannot be summed as independent expenditures. A degree12 three-branch's nine distinct actual outside labels and absence of omitted root contacts are now forced in the SAME state, and may support a global synchronization or page-incidence argument excluding payment by degree12 vertices. The next target is to force the excess demand (8) to outstrip the available ORIGINAL resources, or pivot to an alternative universal contradiction if d12 saturation permits reuse across covers. Do not infer 11-colourability simply from the fact that all branches are now charged.

## 6. Stronger minimum-deficit degree bound and arbitrary reinsertion, still in the common minimizer

The degree estimate in Section1 can be strengthened without changing the minimizer or re-optimizing. For each exterior w currently in group i, define
    D*(w)=d_i(w)+|{r∈N_G(w)∩R : n_i(r)-k_i=p_f(r)}|.
This includes not only all eligible roots (all their deficits equal zero) but also **every adjacent root for which this current group i attains its minimum deficit**, unique or not. Under a move of w to any outside group j, each such root's minimum decreases by EXACTLY one: index i decreases by one from the old minimum, and no other coordinate decreases. All other adjacent roots can increase minimum only when j was the unique minimum. The same disjoint-charge proof works, since the positively charged roots for j≠i are disjoint from those counted by D*. Therefore (3)-(4) hold for D* in place of D. In particular
    **D*(w)<=d_G(w)-9 (pair), and D*(w)<=d_G(w)-10 (singleton).**

These bounds, group memberships, and all deficit values are invariant under the original component-permutation product. Take ANY point of that product and any subset T⊂R of roots unblocked in this point. Reinsert the roots of T with proper labels as follows:
* For an ineligible r∈T choose a group attaining the negative minimum deficit. It has strictly fewer neighbours than labels, hence a missing label. A pair provides at most one attachment; a singleton none.
* For an eligible r∈T, every group attains the minimum zero, and some group has a missing label because r is unblocked. Its group counts equal the sizes. It cannot be the singleton; the missing label lies in a pair, and both neighbours of r in that pair have the identical other label. Insert r with the missing label, yielding exactly two same-group contacts.
All reinsertions are simultaneously proper because R independent. Each of the original exterior vertices has new own-group S-degree plus contacts to ALL still-deleted roots for which its own group attains minimum at most its original D*: moving a root to S uses at most the very edge previously counted by D*, and only if it was indeed counted. The group deficits of remaining roots are unchanged (they are nonadjacent to the inserted roots), as is the original group assignment of every old exterior vertex. Every newly inserted r has degree at most two in its selected group and no contacts to remaining R. So (4) HOLDS OVER THE ENTIRE ENLARGED EXTERIOR for the stronger D*, without asserting it minimizes the new potential.

Ineligible roots can therefore ALL be reinserted first, with no merging of old group components (each inserts a leaf or an isolated vertex). The original product of component permutations extends, and the new exterior product restricts onto exactly the old choices for the old components; new isolated vertices have no effect on events of remaining R. Eligible but intrinsically impossible-event roots (a pair of equal-labelled neighbours in a single actual component) can likewise be reinserted with the missing label in that pair without merging any old components. Thus we may remove all such irrelevant roots while preserving every original possible event and the uniform branch bound.

For eligible unblocked roots with a nontrivial falsifying comparison satisfied at the selected point, reinsertion may merge a pair of old components through a path of length two. Such a merged component has a fixed coherent proper two-colouring in the selected point. All future independent permutations of the NEW actual components restrict to old product states that preserve the equality of those two neighbour labels. Hence the reinserted root remains unblocked under all those restricted exterior permutations; no assumption of independent old-component flips after merging is made.

One concrete consequence: choose any root x of an original irredundant cover C and a C-private point. Reinsert ALL C-x (and optionally any other unblocked roots), applying the preceding construction. In the new actual smaller deletion set R' containing x, the event of x is IDENTICALLY TRUE throughout the new pair-component product: every original event in C-x stays false, and C covered every old state. Therefore the two original neighbours of x in each of its five pairs MUST now belong to the same actual component and have distinct labels. This forces five simultaneous ORIGINAL odd cycles at x, obtained by taking one simple pair-coloured path between its terminals in each enlarged exterior. Their exterior vertex sets are disjoint across groups and still respect the strengthened degree budget. They need not be disjoint between different choices of x. R' may contain other rainbow roots; the argument does NOT assert a proper colouring of G-x. It resolves the private-among-cover versus full-deletion contact-charge difficulty through actual reinsertion, and shows the cover rank can be materialized into five fixed loops for any selected private root in a smaller genuine product. The full joint rank bound of Section4 is still the stronger aggregate charge because reinsertion can merge component nodes and collapse the multi-root cover.

A useful saturation consequence before reinsertion: if original d12 paired w is a degree-three branch in the full C lift, then D*=D=3; no ineligible neighbour r can have the current group of w as one of its minimum deficits. In fact Section2 already forces no ineligible adjacent roots at all in this case. For an original d11 exterior vertex whose two lift edges both stay in S, no adjacent root in R can attain its minimum deficit at w's group; in particular no eligible neighbour is possible. This is an exact incidence restriction on interior tight paths if R is chosen maximal independent, not a proof that such paths cannot occur.

The global gap remains as stated in Section5: (8) is unavoidable at every size but not known to exceed the original non-tight supply. This reinforcement removes the need to assume genuine sole-root states when enlarging the exterior, and supplies actual group merges that can be exploited for unavoidability; it does not establish a universal colouring.

## 7. Simultaneously freezing EVERY remaining root by minimum rainbow count

There is a second useful consequence of arbitrary reinsertion that does NOT use minimal-cover irredundancy. Within the fixed component-permutation product of the common minimizer, choose a point minimizing the number t of rainbow roots of ALL R (t>=1 by original criticality). All group memberships and deficits are invariant in this product, so the original D* bound still holds. Reinsert EVERY unblocked root as in Section6. The remaining independent set R' has exactly t roots, all rainbow in the selected point. Each new component permutation restricts to an old product assignment and leaves every reinserted root unblocked: its assigned missing label continues to certify it in the new group component, since either it had a deficient group or its two equal-labelled terminals are connected through that reinserted vertex. If even one root of R' could become unblocked in a new product point, the restricted old assignment would have fewer than t rainbow roots in ALL original R, contradicting the choice of t.

Therefore **EVERY root of R' is identically rainbow throughout the entire new product**, jointly, not only one root private in C. Every paired root's two terminals lie in one actual new group component with opposite labels. Construct the full five-pair lift with all R': all 5t abstract edges are loops, so its total cycle rank is EXACTLY 5t. Minimum degree and uniform original excess charge apply as before, now with D* preserved by actual reinsertion. Thus
    **sum_{w∈W'}(d_G(w)-11) >= 5t - sum_{r∈R'} floor(d_L(r)/2).**
Here W' means all ORIGINAL non-tight exterior vertices in this new full lift, not the branch notation of earlier sections. For R of L-degree<=7 the demand is >=2t, for <=5 >=3t, for <=3 >=4t. This is a different simultaneous construction from the 4m+δ rank demand on the original minimal cover. It can materialize t locked roots without requiring any private point, but t may be one; no claim t>=m or that these two demands use independent resources. The genuine new product on G-R' has only identically rainbow root events, and retains the global degree bound at every exterior vertex, making the complete lock regime accessible by a deterministic optimization and reinsertion rather than an assumed local repair configuration.
