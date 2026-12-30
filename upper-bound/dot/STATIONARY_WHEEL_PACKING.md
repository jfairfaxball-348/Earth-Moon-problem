# Global packing of interacting stationary clean wheels, via actual high-hub constraints

30 Dec 2026, 00:38 UTC. This is the first use of the new actual affine/lock machinery to strengthen an **all-order occurrence/packing theorem**, rather than merely add a sufficient local repair. Builds on [Agent 4 GLOBAL_CLOSURE_PACKING](../agent-4/GLOBAL_CLOSURE_PACKING.md), [AFFINE_CONNECTOR_CONSTRAINTS.md](AFFINE_CONNECTOR_CONSTRAINTS.md), and [WHEEL_AFFINE_INTERACTIONS.md](WHEEL_AFFINE_INTERACTIONS.md). All stated results unconditional (the tiny three-colour relation lemma is exactly replay-checked, not a graph-order search). Still no universal upper bound: roots whose even link is not clean or whose wheel activates further vertices remain the actual bottleneck.

## 1. One high hub and an arbitrary cycle of clean wheel regions

Let u have degree 12+q, q>=1. Let r>=3 disjoint induced clean even wheels be attached to u by exactly two edges each, at distinct rim vertices of each wheel (no center contacts). Suppose their interface graph is an induced cycle on the r wheel labels, each interface edge a single physical rim-to-rim edge, no other cross contacts among these wheels. In particular r=3 permits a triangle. Fix ANY exterior coloring outside u and these wheels. If

    2r−q−1 >= 4,                                          (H)

the whole patch is list-reducible. Note no restriction on individual rim lengths, and no BK assumption.

Proof. u has at least 2r−q−1 colors available. A wheel is colorable if any one of its baseline lists has an extra color; hence if any vertex's list before any other patch vertices are colored exceeds its actual degree lower bound, that wheel can be colored last, after choosing u and coloring the other wheels greedily towards this paid wheel (each other wheel has an uncolored neighbor giving a rim bonus). So assume all lower bounds on wheel lists are tight.

If some available u color c is absent from the list of a u-contact rim vertex, fix u=c; that vertex retains an extra color even after its wheel neighbors are colored, so the same argument applies. Therefore in a nonextendible patch every available u color is present at each of the 2r contact vertices. A contact vertex's augmented list has size 2+1+its number of cross edges to other wheels. Each wheel has exactly two inter-wheel edge incidences. By (H) each of its two u-contacts must have at least one inter-wheel incidence. Thus EACH has exactly one; they are the two inter-wheel ports. Their lists all have size4 and equal the same 4-element list of u. (If u has more colors the earlier immediate repair already works.)

Choose any u color, remove it from the port lists. All ports now have the same 3-element list T, all other vertices have baseline lists. If a wheel's two ports are nonadjacent in its rim, it is always colorable last regardless of the other wheels' colors: if neither neighbor color removes a port list color, a bonus remains; otherwise both residual lists are 2-subsets of T and intersect. The classification in WHEEL_AFFINE_INTERACTIONS requires any color appearing twice to occur at adjacent rim vertices, so such a nonadjacent pair cannot lock. Again finish greedily towards that wheel.

It remains that the two ports are adjacent in every wheel. For each wheel label orient its two ports as left and right according to the interface cycle. Let R_i be the relation of attainable ordered pairs (a,b) of their colors in a proper coloring of the whole wheel (from current lists). Since the two ports are adjacent, a!=b, both in T. For any external neighbor colors c,d in T, a pair with a!=c,b!=d exists unless the wheel becomes noncolorable with those two colors removed from its port lists. The exact palette-balance identity (or affine interpolation with two same-sign rim weights) implies that the bad ordered pairs (c,d) are contained in ONE unordered pair of colors, hence at most two and if two they are swapped distinct pairs. This is because the sum of the label vectors of c and d must equal the one fixed vector obtained from the root palette and the lists before the two removals. No assumption of every pair being attainable.

**Finite relation lemma for arbitrary cycle length:** On a 3-element set T, suppose each R_i is a subset of the 6 ordered unequal pairs and has this bad-rectangle property. Then on ANY number of cyclically arranged relations one can choose a pair (a_i,b_i) in each with b_i!=a_{i+1} cyclically. Proof by exact Boolean-semigroup closure: encode R by M(c,b)=1 iff some (a,b)∈R has a!=c. There are 42 admissible relations/matrices. A cyclic assignment exists iff the Boolean product of these matrices has a nonzero trace. Direct enumeration of the 42 matrices yields 42 products at power1 with nonzero trace, 40 at power2 with nonzero trace, and the power3 set equals power2. Thus all higher powers equal this set. Saved independent exact verifier [verify_wheel_cycle_relations.js](verify_wheel_cycle_relations.js); executed in hosted V8, output:

    power 1 distinct products 42 all have Boolean trace
    power 2 distinct products 40 all have Boolean trace
    stable at power 2 therefore every subsequent power has trace

The fixed alphabet is the three actual colors of T, not a bound on graph or interface cycle length. This lemma chooses consistent port colors for all wheels, and each internal wheel can then be colored separately. H follows.

An even simpler special case: with THREE wheels in a triangle, any given u-contact vertex's initial list is at most5. If u has at least6 colors before wheel coloring, choose an absent contact color and pay the whole connected triangle, regardless of whether each wheel has two or three u-rim contacts.

## 2. Stationary clean wheel repeated-contact hub bounds

Fix a minimum-order non-11-colorable biplanar graph G. For this section use any fixed EDGEdISJOINT planar page decomposition, not necessarily complete. Define a stationary clean wheel W at an original degree-11 center as follows:
* W is induced, even chordless rim, all rim vertices degree12,
* all its spokes and rim edges are on ONE page, and ALL center-neighbors on that page belong to W (no exterior center spokes on that page),
* after deleting W, every exterior vertex has current degree>=11 (singleton stationarity; stronger batch stationarity is not needed).

Any two such wheels are disjoint: distinct centers cannot be in a rim, and if they share a rim vertex then the other degree-11 center outside a wheel loses at least one neighbor, contradicting stationarity. Nor can a center touch another wheel at all, for the same reason. Thus inter-wheel contacts are rim-only. By WHEEL_AFFINE_INTERACTIONS, every pair has at most ONE contact, so their interaction graph is simple. We do not assume it is independent.

Let u be outside a family of these wheels. Write q=d_G(u)−12. Low11 u cannot touch a wheel; low12 u can touch each wheel at most once. For higher u, each wheel has at most q+1 neighbors of u by stationarity. Let s(u) be the sum of duplicate contacts lost when each wheel is contracted in its own page, counting only duplicates at exterior u. A wheel contributes max(0,k_{page}−1) if u has k_{page} actual spokes on that wheel's page. IMPORTANT: every such same-page contact is a rim contact, because the center has no exterior spoke on that page.

**Claim:** s(u)<=4q for every high u, with no triangulation deficit correction and no anticompleteness hypothesis on the wheel family.

* q=1 (d=13): if s>=5, select five wheel labels each having precisely two rim contacts to u (the only way a wheel can contribute a duplicate). In their simple contact graph, an independent triple is reducible: delete the three wheels and u, which has >=4 colors; each wheel's linear forbidden equation at u has nonzero aggregate −2, hence at most ONE bad color by affine interpolation. A triangle is reducible by Section 1 with r=3, q=1. If no triangle and no independent triple, every vertex degree<=2 (otherwise three independent neighbors), and the complement has the same bound, so every vertex degree2. The five vertices form C5. Then Section 1 with r=5 reduces it as well. Contradiction.
* q=2 (d=14): if s>=9, let a=#wheel groups with three own-page contacts, b=#groups with two. Then 2a+b>=9, 3a+2b<=14, forcing a=4,b=1 and all fourteen contacts are rim contacts in those groups. In particular take the four triple-contact wheels. If any two anticomplete, delete them and u; u has >=3 colors, each wheel forbids at most one (nonzero aggregate −3), contradiction. Otherwise they form an interface K4. Choose any three: a triangle. Their nine contacts give u >=6 colors. Each u-contact list before u and the three wheels are colored has baseline 2 plus one u contact plus at most two interface contacts, i.e. lower-bound size<=5. If any actual list larger than its lower bound, pay that wheel and greedily color the others towards it. Otherwise choose a u color absent from a contact list and similarly finish. Contradiction.
* q>=3: each positive group k<=q+1 has k−1<=q k/(q+1). Thus s<=q(12+q)/(q+1)<=4q, degree-only, as in Agent 4's packing.

The first two bullets are actual-coloring arguments eliminating local worst-case overlap at high vertices, not a bound on overall order or graph density.

## 3. Global packing, with interacting wheel regions

Let the number of stationary clean wheels be r>=1 (already proved disjoint); r=0 is trivial. Write D=6n−12−m for original total page deficit (edge-disjoint split), Q=sum_{high}(d−12). Independently contract each wheel in its wheel page to a vertex; in its other page its vertices remain singletons. These are purely counting contractions. Each wheel contributes F_i=3(|W_i|−1)−e(W_i)=l_i (rim length) to the sum of contraction charges. Across distinct wheels, at most one physical cross edge exists per pair, so no cross-wheel duplicate edge is lost in either page contraction. All duplicate losses counted in S arise at exterior u. Each contracted page has >=3 vertices. For r>=3 this is immediate. For r=2 each center has an exterior neighbor (even rim length<=10, center degree11) and no center touches another stationary wheel, so the contracted page retains at least two wheel representatives and one exterior vertex. For r=1, original rim degree12 forces n>=13, and contraction loses at most 10 vertices. Exactly as in Agent4's Euler subtraction identity,

    S = sum_i l_i − D + D',      D'>=0,
    S <= 4Q.

We obtain

    sum_i l_i <= 4Q+D,
    r <= Q + floor(D/4).                                   (P)

This improves the earlier separated stationary-region packing bound in this specific meaningful case: clean even wheels are allowed to INTERACT, and small-high-degree duplicate costs use actual coloring and have no added-spoke/transition error. It does not apply to arbitrary stationary regions, nor to a wheel whose own-page center spokes extend outside the patch / whose wheel edges lie on mixed pages.

The original critical Euler identity is L=#degree11 vertices=24+Q+2D. Therefore at least

    L−(Q+floor(D/4)) = 24+ceil(7D/4)

degree-11 roots cannot be centered at stationary clean even wheels of the stated type. In the exactly saturated all-low case Q=D=0, even a single stationary clean wheel is impossible by the same contraction count.

This creates an all-order structural obligation: there must be many degree-11 roots with either no suitable clean even page wheel OR an outside vertex that becomes greedily eligible upon its deletion. In particular if all roots have clean even page wheels, there must be many activation gateways, not merely more excluded graph orders. To finish, use the nonzero-transfer overlap/affine payment mechanism on actual enlarged free regions, or derive impossibility of the nonclean/high-rim alternative. This is not yet a reducible-configuration unavoidability theorem.

## 4. Scope and next work

The nonzero signed aggregate at a hub used here is not assumed; it is exactly −2 or −3 because all repeated contacts in a wheel's own page are rim contacts. The stationary condition is used to forbid all center-center/center-rim inter-wheel interactions and limit per-wheel degree losses. Nonstationary wheels can still be paid by the earlier multi-contact or overlap lemmas, but cannot be counted under (P) without a new charging argument. A promising next step is to grow free wheel regions while retaining nonzero boundary transfer and use the hub cycle argument to prevent shared activation at multiple regions. No claim all roots have a clean wheel, or that (P) alone proves 11.
