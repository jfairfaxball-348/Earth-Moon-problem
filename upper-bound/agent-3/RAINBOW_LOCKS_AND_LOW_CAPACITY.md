# Rainbow locks, neighbourhood excess, and capacity of shared low neighbours

9 December 2026 — Agent 3. **Proved all-order criticality-dependent neighbourhood inequalities, exact fixed-list rainbow-lock criterion, and a two-low capacity theorem.** Also a bounded exact structural checker. No improvement to the universal interval 9 <= chi_2 <= 12 and no external novelty claim. Initial main 65d64a32ce37b01b4f5c27d5e20f01361accefb6; read the concurrent Agent 4 BATCH_CLOSURE_AND_TRIANGLE_PROPAGATION (52e6458b9f42206c48d84faef332d3ba14e11147), which overcomes the earlier isolated-defect negative control by non-Gallai batch deletion and dual propagation. This note is complementary: it exploits actual proper-subgraph criticality rather than assuming a new biplanar quotient exists. Checker commit 2a083793db296541de2e86493872d70c54fa3f3a. No hosted jobs.

## 1. Fixed setting and exact rainbow-lock characterization

Keep the same minimum-order, then minimum-size non-11-colourable biplanar graph G. It is 12-critical; L, H, D and Q retain their previous meanings. Put q(u)=max(0,d_G(u)-12). All local lemmas below hold more generally in a (k+1)-critical graph with a vertex v of degree k, replacing 11 and 12 by k and k+1.

Take ANY proper 11-colouring phi of G-v. All eleven neighbours C=N_G(v) have distinct colours, else v can be coloured. Label the colours by these vertices, so phi(u) is colour u in the proof. Retain the colouring outside C and v; let A(u) be the list of colours absent among its neighbours outside C union {v}. The identity colour u is in A(u). Every proper A-colouring of G[C] must be injective, else it extends to v. Call this a rainbow lock. This is a different quantifier from universal arbitrary-list extension: we start from a proper colouring of G-v, not from an arbitrary fixed exterior colouring that may not extend even through C.

Define the directed graph J on C with an arc u->w when colour w is in A(u), including a loop at each u. Every nonloop arc must be an actual edge of G[C], else u could copy the colour of the non-neighbour w immediately. For each u the number r(u) of actual neighbour colours omitted from A(u) is at most d_G(u)-11: there are d_G(u)-1-d_C(u) exterior neighbours, so |A(u)|>=12-d_G(u)+d_C(u). With arcs only to neighbours, |A(u)|=1+d_C(u)-r(u). In particular low neighbours omit no arcs, and degree-12 neighbours omit at most one.

**Exact lock theorem (arbitrary finite graph F and lists on its n vertex-labelled colours containing the identity).** All proper list colourings of F are injective iff for every w and every eligible recipient z of colour w with z,w in the same strongly connected component of J, every other eligible recipient u of that colour is adjacent to z in F. This includes z=w and thus enforces that nonloop arcs lie on actual edges. The condition is polynomial in n for fixed lists.

Necessity: if z!=w, the arc z->w together with a simple directed path w->...->z gives a directed cycle. Rotate the identity colours around that cycle, leaving the others fixed; the colouring is injective and respects the lists. If u is nonadjacent to the new owner z, recolour u with w to obtain a proper noninjective colouring. For z=w use the identity itself. Conversely, any proper noninjective list colouring defines a function f from vertices to their chosen colour labels, with f-arcs in J. A nonpermutation functional digraph has a directed cycle (possibly a loop) with an incoming edge from outside that cycle. Indeed every component contains a directed cycle and if every vertex lay on a cycle f would be a permutation. At the first cycle vertex w entered by an outside edge, its cycle predecessor z and its outside predecessor u both receive colour w. They are nonadjacent by properness, although z,w are in the same SCC. Contradiction. This proof also constructs a literal noninjective recolouring whenever the condition fails.

The lock property is inherited by induced subsets U of C, restricting A(u) to the identity colours of U: any proper noninjective colouring of U extends to a proper noninjective colouring of C by leaving the distinct outside labels unchanged. The omitted outgoing arcs in U are bounded by the same original d_G(u)-11.

## 2. Local edge/excess inequality

**Theorem.** For every induced triangle-free U subset N(v), write l_U=|U intersect L| and p_U(u)=min(q(u),max(0,d_(G[U])(u)-1)). Then
    e(G[U]) + l_U/2 <= |U| + sum_(u in U) p_U(u).
In fact l_U may be replaced by Z, the number of vertices with zero omitted outgoing arcs in the restricted lock for ANY fixed phi. For general U, the same inequality holds on subtracting from e(G[U]) the number of its edges that belong to at least one triangle of G[U].

Proof: work in the induced restricted rainbow lock. Ignore loops. For a triangle-free graph, any nontrivial SCC is a directed cycle (including a digon) and has NO incoming arc from outside that cycle. Every vertex w of a nontrivial SCC has an incoming arc z->w within it; a second incoming arc u->w with u!=z would require uz adjacent by the exact lock theorem, a triangle. Thus indegree is exactly one at every vertex of the SCC and there are no incoming arcs from elsewhere. Strong connectivity and equality of total in/out degree give the directed cycle. In particular bidirected edges are disjoint digons.

Let e be the undirected edge count, b the number of bidirected edges, a the number of unoriented edges (neither direction present), and Z the number of vertices with r(u)=0. Counting missing arc directions gives
    sum r(u)=e-b+a <= |U|-Z+sum p_U(u).
The upper bound holds because for r>=1, r-1<=q(u) and r-1<=d_U(u)-1; for r=0 remove the vertex's unit contribution. A digon endpoint with r>0 must have a missing direction on an unoriented edge, because no other incoming arc is allowed at a digon vertex. There are at least 2b-Z such endpoints, whereas each unoriented edge has two endpoints. Hence 2a>=2b-Z, so b-a<=Z/2. Substitution proves
    e+Z/2<=|U|+sum p_U(u).
Every low vertex in U has r=0. For the general case, partition bidirected edges into clean ones not in triangles and triangular ones. A clean bidirected edge uv permits no additional incoming arc at either endpoint (it would force a triangle on uv); clean digons are disjoint. The same charge gives b_clean-a<=Z/2. The triangular bidirected edges are at most the number of edges lying in triangles, giving the claimed generalization. No planarity assumption was used.

Consequences:
* For all induced triangle-free U with no adjacent excess, e(U)<=|U|. Hence every connected component of the triangle-free induced neighbourhood is a tree or unicyclic (a connected component with >=2 independent cycles has more edges than vertices). Each component with e=|U| has Z=0 and no low vertices. In a tree component Z<=2.
* Every induced K_(r,s) in N(v) requires excess at least rs-r-s+l_U/2. In particular K_(2,3) with all five vertices of degree <=12 is forbidden. This is a genuine all-order reducibility restriction independent of hub contact counts.
* The omission bounds and exact lock criterion also test neighbourhoods containing triangles; the code below searches the finite orientation choices, not arbitrary exterior colourings.

## 3. Wheel defects and an overlap-safe global charge

Use Agent 2's completion defect t(v), sum_V t(v)=4D. Across the two completed links at a low v there are 11+s rim edges, where s is the number of added spokes. Removing all rim edges incident with missing spokes costs at most 2s occurrences; removing added rim edges costs at most t(v)-s. The remaining rim edges are actual distinct edges within N(v), since the actual pages are disjoint. Therefore
    e(G[N(v)]) >= 11-t(v)
for EVERY low v, not only when t<=1.

If N(v) is triangle-free, the local theorem yields
    d_L(v) <= 2t(v)+2 sum_(u in N(v)) min(q(u),9).
Indeed d_C(u)<=10 so the cap 9 is valid. More strongly for any phi the count Z(v) of zero omissions satisfies the same bound and d_L(v)<=Z(v).

In a full-wheel triangle-free neighbourhood with no adjacent excess, e(C)>=11 and e(C)<=11-d_L(v)/2, so d_L(v)=0, e(C)=11. The two actual rim cycles use disjoint vertex sets and already exhaust all edges. In the one-defect case with no adjacent excess, the supplied cycle and path use 10 edges; at most one extra edge is possible. No extra edge can go within the cycle component (that would create a bicyclic component). If any extra edge joins the path to the cycle or forms a cycle on the path, all components are unicyclic and contain no low vertices. Therefore if there is any low neighbour, C is EXACTLY the disjoint cycle and path, with at most two low neighbours, both on the path. (There is no possible duplicate rim edge because actual pages are edge-disjoint.)

For any A subset L consisting of vertices with triangle-free neighbourhoods, summing with the cap gives the valid overlap-safe global inequality
    sum_(v in A) d_L(v) <= 8D+42Q.
For each h with q_h>=1, its entire charge over A is at most min(q_h,9)d_G(h) <=21 q_h (check q<=9 and q>=9 separately); each defect occurrence is charged at most once per v before the factor two. If all low neighbourhoods are triangle-free this implies
    e(G[L]) <= 4D+21Q.
For arbitrary low neighbourhoods put tau_v equal to the number of edges in G[N(v)] that lie in a triangle of that graph. The general local theorem instead yields
    e(G[L]) <= 4D+21Q+sum_(v in L) tau_v.
Thus low-low incidences can be paid only by wheel deficits, capped nearby excess, or K4-related local structure. These are genuine all-order inequalities with unrestricted D; the constants do NOT yet force a contradiction. In particular the isolated-defect family has no low-low edges.

## 4. A hand-proved exclusion with triangles: induced cone over a triangle-free patch

Suppose U subset N(v) consists of a vertex h joined to every vertex of an induced triangle-free graph F of minimum degree >=2, and every vertex of U has degree <=12 in G. Then |F|<=4. In particular an induced wheel with rim C_l, l>=5, cannot occur in N(v) if its vertices have degree <=12. The double-cone graph on the low v and such a wheel is excluded regardless of its planar ownership.

Proof: restrict the lock to U. h omits at most one outgoing arc. Let T be the vertices of F with incoming arc to h. At most one of them is not mutual with h. Any two nonadjacent members of T with at least one mutual would violate the lock theorem. Since at most one is nonmutual, T is a clique of size <=2. All vertices O=V(F)-T spend their one omitted outgoing arc on h, so every arc from them to their F-neighbours exists. Any z in F with two distinct O-neighbours receives arcs from two nonadjacent vertices, at least one of which z must reciprocate (at most one omission). This violates the exact theorem. Hence every z has at most one O-neighbour. Counting oriented incidences of O with F gives 2|O|<=sum_(u in O)d_F(u)<=|F|. But |O|>=|F|-2, so |F|<=4. This proof also covers vertices of degree 11, for which the omission budget is even smaller.

More generally if h has excess q_h and the vertices of F have excess sum Q_F, the same argument gives |T|<=q_h+2 (the mutual incoming vertices form a clique; if two are mutual, no third member of T is possible because F is triangle-free; if <=1 mutual, at most q_h+1 others). Let O_0 be omitted-to-h vertices of zero excess. Every arc from them to F exists. At any z with >=2 O_0-neighbours, all corresponding reciprocal arcs must be omitted, hence at most q(z)+1 such neighbours. The same bound holds with <=1 neighbour. Thus 2|O_0|<=|F|+Q_F and |O_0|>=|F|-q_h-2-Q_F, proving |F|<=4+2q_h+3Q_F. This is another local excess requirement, not to be independently added to section 3 without checking overlaps.

## 5. Full clean neighbourhoods: frozen two-hop region

Call v **clean** if v is low, G[N(v)] is triangle-free of minimum internal degree >=2, and all neighbours of v have degree <=12. Full triangle-free wheels with no adjacent excess are clean. By section 2 the neighbourhood C is a disjoint union of simple cycles (all vertices degree 2), every vertex in C has degree 12, and Z=0. Consequently v is isolated in G[L]. The omission counts are all exactly one, so every vertex has exactly one outgoing nonloop arc to one of its two cycle neighbours. The nontrivial SCC property proved above implies this functional digraph is a permutation s of C: every vertex must eventually reach a directed cycle, and no outside arc can enter such a cycle. Write t(u) for the other cycle neighbour, also a permutation (each vertex has exactly two possible incoming neighbour arcs, one in s, one in t).

For any proper phi of G-v, each u in C has the precise two-colour list
    A(u)={phi(u),phi(s(u))}.
It has exactly nine exterior neighbours (degree 12 minus v and the two cycle neighbours). Their colours are rainbow and exactly the complement of this two-element list. In G-v, u has exactly one repeated neighbour colour, phi(t(u)), appearing at t(u) and at a unique exterior neighbour z(u).

**Frozen two-hop theorem.** In EVERY proper colouring of G-v no vertex at distance 1 or 2 from clean v can be recoloured alone to a different colour. For vertices in C this is immediate from the rainbow obstruction (or the two-colour list with occupied successor). For z outside C adjacent to at least one u in C, suppose z changes alone from a to b. Each affected u must still have nine rainbow exterior colours in the new G-v colouring. The new colour b must be absent from its old exterior palette, and cannot be phi(u) by properness, so b=phi(s(u)). Since s is a permutation, this is possible for at most ONE affected u. Its new successor must then change (the old successor colour b is no longer available), while all other successors stay the same (their lists and C colours are unchanged). A permutation cannot change at exactly one argument. Contradiction. Thus all such vertices z are universally frozen in G-v. This is a criticality consequence, not a statement that no multi-vertex Kempe swaps exist.

## 6. Hole transfer and overlap of clean low stars

General hole move: from a proper G-v colouring with v low, move the colour of any neighbour u to v and leave u uncoloured (proper G-u, since all colours at N(v) were distinct). If w is a nonadjacent-to-v low vertex adjacent to u, and its colour is UNIQUE among N(u)-{v}, move w's colour to u, leaving w uncoloured. This is proper G-w. Criticality and degree 11 force N(w) rainbow in the resulting colouring. Comparing with the original, only u's colour has changed among N(w), from phi(u) to phi(w); hence phi(u) was repeated among N(w) originally, and all ten other colours were present. There is only one such repeated colour. As phi(u) differs for distinct common neighbours u of v and w, at most one common neighbour can have the colour of w unique among N(u)-{v}. This argument does not assume any list sufficiency for a high hub.

As a general counting consequence, for each low v and low w nonadjacent to v with r_vw=|N(v) intersect N(w)|, at least max(0,r_vw-1) of these common neighbours must see w's colour repeated. Each u in N(v) is frozen in G-v (else v can be extended); among N(u)-{v}, all ten other colours occur. There are at most 2(d_G(u)-11) neighbours whose colour is repeated, since each multiplicity m>=2 satisfies m<=2(m-1). For any proper G-v colouring the incidences just counted therefore imply the uniform, colour-independent inequality
    sum_(w low, w!=v, vw absent) max(0,r_vw-1)
       <= 2 sum_(u in N(v)) (d_G(u)-11).
In particular for an isolated low v the RHS is 22+2 sum_N(v) q(u). The left counts incidences and not distinct colours; the multiplicity bound accounts for repetitions.

**Clean-star overlap theorem.** If v is clean and w is any other low vertex, then |N(v) intersect N(w)|<=2. If equality occurs, the two common neighbours are consecutive vertices of a four-cycle component of G[N(v)]; in the successor permutation of ANY proper G-v colouring they form a digon (they are each other's successor). In particular if C has no C4 component, every other low vertex shares at most one neighbour with v.

Proof: v is isolated in G[L], so w is nonadjacent to v. For a common neighbour u in C, the colour of w is repeated at u iff phi(w)=phi(t(u)), and t is a permutation. Thus at most one of the common neighbours is exceptional (w's colour repeated at u). By the hole move at most one is nonexceptional. This proves the bound two. If exactly two, denote the exceptional one by a and the other by b. w's original unique repeated neighbour colour is phi(b). Its other nine neighbours (outside C) must have nine distinct colours: the two C neighbours have distinct colours and w must see all ten other colours. Precisely phi(a) is missing from these nine colours among the ten colours other than phi(w).

Now rotate ALL C colours by s, i.e. phi'(u)=phi(s(u)), leaving the exterior fixed. This is a proper G-v colouring from the two-colour lists. Its successor is s'=s^{-1}; its other-neighbour permutation is t'. The nine outside colours at w are unchanged. The new exceptional site a' must supply the same missing colour phi(a) (the other common neighbour has the repeated colour by hole transfer), hence s(a')=a. Since s has no fixed points, a'=b, and s(b)=a. Let x in C have original colour phi(w). Original exception gives t(a)=x, and new exception gives s(t'(b))=x. Put z=t'(b)=s^{-1}(x). Thus C has the four cycle edges a-x, x-z, z-b, b-a. They are distinct vertices: x cannot be a or b by properness at w, z differs from x and b as a cycle neighbour, and z cannot be a since s(a) differs from t(a)=x. Since C consists of cycles this is a whole C4 component. Its successor permutation contains b->a and z->x. Also s(a)!=x=t(a), so s(a)=b, and then s(x)=z by permutation. Therefore the common pair forms a digon. All reasoning works for every initial phi.

## 7. A criticality-dependent two-low support capacity

Let A be the set of clean low vertices whose neighbourhood has NO four-cycle component. (For a full wheel with degree split 5+6 and triangle-free C, this condition holds.) Then EVERY vertex h of G has at most TWO neighbours in A. Moreover every neighbour of A has degree exactly 12.

Proof: fix v in A and h adjacent v. Let phi colour G-v. At h the unique repeated neighbour colour appears at t_v(h) in N(v) and at a unique exterior neighbour z of h outside N(v) union {v}, by section 5. For any other w in A adjacent to h, the clean-star overlap theorem gives N(v) intersect N(w)={h}. Let R_w(h) denote the two rim neighbours of h in N(w). The triple B_w={w} union R_w(h) is entirely outside N(v) union {v}. If the colour of w is repeated at h, then w=z. Otherwise move the hole v->h->w. The two neighbours t_v(h),z of h retain their old equal colours unless one is w; t_v(h) is outside N(w) and differs from w. In the resulting G-w colouring, h is a neighbour of clean w, so its nine exterior neighbour colours (outside N(w) union {w}) must be rainbow by section 5. Consequently z must lie in B_w: if it is not w and not one of the two N(w)-neighbours of h, the duplicate persists among exterior neighbours. Thus for EVERY such w, z in B_w.

But the triples B_w for distinct w in A adjacent to h are disjoint: the low centres are isolated and all their rim vertices have degree 12; an overlap of rim vertices would give two common neighbours of those two centres, forbidden by section 6. A single z can lie in at most one triple. Therefore there is at most one other w besides v. QED.

This improves the immediate geometric capacity four (each centre uses one spoke plus two distinct rim edges at h) to TWO, using actual criticality and hole transfer. It is not merely an edge-count argument. Write H_0={h:d_G(h)=12}. Double-counting gives
    11|A| <= 2|H_0|,
    n >= |L| + |{h:d_G(h)>=13}| + (11/2)|A|.
In particular if every low vertex is in A, n >= (13/2)|L| + |H-H_0| >= 156+13D+(13/2)Q+|H-H_0|. This is a lower bound on order, not an upper bound or global contradiction. In the special D=Q=0 all-clean case, Agent 4's independent even-wheel propagation theorem already excludes the class; do not mistake the conditional order bound for a stronger exclusion there. For arbitrary D and Q the new capacity limits overlap of seeds, but many clean low centres may still have disjoint stars. The construction of isolated defects satisfies the capacity vacuously, yet is not critical.

## 8. Exact finite structural checker and replay

The new standalone [rainbow_lock.js](rainbow_lock.js) implements section 1, constructs the explicit noninjective list recolouring on failure, and classifies potential rainbow locks on an induced neighbourhood U for supplied omission budgets b_u=d_G(u)-11 (or any safe larger upper bounds). Only orientations of actual edges need be considered. It suffices to omit exactly min(b_u,d_U(u)) outgoing arcs at each vertex: if any lock exists, shrinking its lists while retaining identity keeps the lock. Thus enumeration is complete for the specified budgets. Partial choices are pruned only by a sound local condition: two nonadjacent in-neighbours of a vertex cannot include one reciprocated arc. At a complete choice, the full SCC theorem decides the lock. Finite node-budget exhaustion is UNKNOWN.

Replay:
    node upper-bound/agent-3/rainbow_lock.js
    node upper-bound/agent-3/rainbow_lock.js --scan validation/degree11_witness.json
    node upper-bound/agent-3/rainbow_lock.js --classify input.json 1000000

Input for --classify: {n, edges, omission_budget}, using local vertex labels 0..n-1. Implementation n<=16 (bitmasks). REDUCIBLE_FROM_G_MINUS_V means no rainbow lock is possible under these budgets: ANY proper colouring of G-v can be extended by changing the neighbourhood colours, not arbitrary exterior colourings that do not initially extend to G-v. ABSTRACT_RAINBOW_LOCK means an identity-based abstract list witness, NOT actual global noncolourability.

Results from executing the exact JavaScript library committed above:
* Every graph on 1..4 labelled vertices and every list profile on its vertex-labelled colours containing the identity: 262,665 profiles; 11,732 locks and 250,933 recolourable; exact agreement with independent direct list-colouring enumeration. Every constructed noninjective witness checked for properness and list membership.
* Additional 5,000 deterministic tests on 5..7 vertices, exact agreement.
* Eight named cases, all completed. K2,3 with omission budgets all 1 excluded; with one of its degree-2 vertices allowed budget 2 an abstract lock exists: edges 0,1 joined to 2,3,4; lists [0,3,4],[1,2,4],[2,1],[3,0],[4]. Thus the edge/excess inequality is sharp. Induced wheels on rim lengths 5 and 6 excluded. C5+C6 admits locks with all budgets 1; a low neighbour (budget 0) or a single cross-rim edge makes it impossible. A near-wheel C5+P6 with one edge from the cycle to the path admits an abstract lock at budget 1: lists [0,1,5],[1,2],[2,3],[3,4],[4,0],[5,6],[6,7],[7,8],[8,9],[9,10],[10]. This explicitly illustrates the unicyclic-plus-path edge bound and why near-wheels alone do not extend every exterior colouring.
* Archived actual biplanar 42-vertex min-degree-11 seven-colourable graph: ALL 24 degree-11 vertices have impossible rainbow locks, all within the node budget, all rejected by the local reciprocated-arc constraint even before the full SCC test. First site v=0, neighbour labels [2,12,13,14,15,16,22,25,33,34,38], omission budgets [0,0,1,1,1,0,1,0,1,1,0]. This is a positive reducibility control, not a proof that some such site exists in a critical graph.

## 9. Remaining obligation

The previous all-zero signature and several-patch theorem remain useful for connected low patches. The present route is different: it acts even at one isolated low vertex, imposes an overlap-safe local-to-global charge, forces universally frozen distance-two sites, and proves the first strong criticality-dependent capacity bound on overlaps of full clean low stars. Together with Agent 4's batch propagation, it motivates a new geometric problem: can the actual high-excess and added-edge blockers separate all the reachable clean seeds in both layers, subject to their restricted star overlap and forced rainbow/frozen structure? The answer is not established by the present inequalities. In particular, the inequality on n is a lower bound and cannot close the problem for arbitrary order. No new universal chromatic bound has been proved.
