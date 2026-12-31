# Global face-projection of every original low root to the high wrap sector

31 Dec 2026, ~20:40 UK. Direct all-order bridge between GLOBAL_COLOUR_GRADIENT_CURRENTS.md and the original degree budget. **Upper bound remains 12.** All deductions below are unconditional for an arbitrary globally minimum-order edge-maximal biplanar counterexample whose high-induced H has an edge. The repo's BK premise implies H is not 3-colourable, hence in particular contains an edge; applying the deductions to *every* hypothetical counterexample via that premise is explicitly conditional on BK. No maximum-degree or order bound, and no finite graph enumeration.

## 1. Actual all-order obligation

The earlier current construction coupled original roots but could end at degree12 relays or form flat cycles. The target here is to force **all degree11 and degree12 vertices except one prescribed original root to be algebraically forbidden as wrap endpoints, in one and the same original graph-polynomial residue**. If successful, high excess is the only endpoint budget for an orientation transfer from the root, rather than a sum over incompatible actual vacancy paths. For a universal contradiction one still needs a way to enforce simultaneous transfers of enough roots into this budget. Section 5 gives that exact numerical target and identifies the remaining issue rather than claiming an individual transfer proves eleven colours.

## 2. Coefficient-band projection lemma for any size, using an actual coloring

Use k=11, canonical ordinary colour ring on distinct complex kth roots. For a variable x_w let Pi_w^t retain just its canonical exponents t,...,k-1. These linear projections commute. They act on coefficient arrays; they are NOT ring homomorphisms.

**Lemma.** Let F be a graph polynomial canonical representative, or any function on the colour grid vanishing at every nonproper assignment of a graph K. Fix an actual proper assignment f with F(f)!=0. Take fixed exterior T and order its complement S as w_1,...,w_s. For each w_i set 0<=t_i<=k-1, and suppose it has earlier neighbors in T union {w_1,...,w_(i-1)} whose f-colors include at least t_i distinct labels. Then, after fixing the T variables to f(T),

    (product_i Pi_(w_i)^t_i) F != 0.

In particular some coefficient of the *original* full canonical F has exponents >=t_i simultaneously at every w_i. This need not be a highest-total-degree coefficient.

Proof: if this projection were zero, consider the first variable w_1. In the original function restricted at f(T), it vanishes whenever w_1 equals any of its at least t_1 fixed earlier-neighbor colors, irrespective of the variables still free. Projections on other variables preserve those vanishing conditions. A univariate polynomial killed by Pi^t has degree <t; if it also vanishes at t distinct roots it is zero. Therefore Pi_(w_1)^t is injective on this restricted subspace and can be dropped from the zero equation. Now substitute w_1=f(w_1), which commutes with every remaining projection, and repeat. At the end the asserted zero reduces to F(f)=0, contradiction. For t_i=0 the projection is the identity. This argument avoids assumptions that projections preserve the full proper-colouring support; only vanishing at FIXED earlier colors is used at each step.

This is not restricted to independent sets, Gallai components, or a particular color class. The critical distinction from top-staircase arguments is that this can enforce a small positive exponent on arbitrarily many vertices, all in ONE residue monomial.

## 3. Face propagation eliminates ALL other original degree11/12 vertices as wrap endpoints

Take ANY original root u of degree11. Let L=original degree11, B=original degree12, H=original degree>=13. Fix ANY actual proper G-u coloring f. Let F_u be the canonical P_(G-u); it is nonzero on f. Complete the two original planar pages to simple spanning triangulations, allowing edges already in the other page to appear on both. By edge-maximality of G, completion adds no edges to the union. Pick a high-high edge e and a completed page containing it.

The closed star of u in that page is a disk; deleting u and its incident faces leaves a triangulated disk with simple link boundary. The remaining triangular faces have connected edge-adjacency dual, and e borders at least one remaining face (u is not an endpoint). Begin with all of H fixed at f(H), in particular the two endpoints of e. Starting with a remaining face incident to e, propagate through the connected triangular-face dual: whenever two endpoints of a face edge are already fixed or previously ordered, process the third endpoint if still unprocessed. Those two f-colors are distinct since the edge belongs to G-u. This constructs an order of EVERY remaining original low vertex (L union B)-u such that it has at least TWO distinct earlier f-colors, irrespective of arbitrary high degrees/overlap and with no restriction on which low components meet the high seeds.

Apply Section2 with T=H and t_i=2 for all these low vertices. The result is

    (product_{w in (L union B)-u} Pi_w^2) F_u evaluated at f(H) != 0.   (1)

This holds for EVERY high-color assignment which is the restriction of some proper G-u coloring. In particular choose a full canonical monomial x^a of F_u with nonzero coefficient and

    a_u=0,  a_w>=2 for EVERY w in (L union B)-u.                       (2)

We do NOT claim a is necessarily the top-degree monomial, or that the same a serves every choice of u.

Unlike the previous high-free hypothesis in GLOBAL_COLOUR_GRADIENT_CURRENTS, this construction works also for original roots with arbitrarily many high neighbors. It bypasses isolated low components and shared page edges using a single triangulation's face propagation. The reason for t=2 is exact: no residue exponent >=2 at a vertex of degree<=12 can conceal even one wrap of size11. Equivalently, in the earlier ordinary color-gradient notation, D_w has degree at most1 in its own variable for every degree12 vertex and degree0 for degree11. Thus all these other low derivatives have coefficient zero at (2).

### Single common exterior-color coefficient flow

From D_u=Q_u=+/- F_u for degree11 and div(J)=D, apply the product projection on all low variables other than u and retain the constant residue at u; fix high variables at f(H). The projected D_u is nonzero by (1), and all other low D_w vanish. High-high currents vanish as functions at this fixed f(H), since their diagonal support demands equal endpoint colors and f(H) is proper. Taking a nonzero low-variable coefficient therefore gives a numerical current with exactly ONE original low source/sink u, all other low vertices conserved, and all other source/sink endpoints among original highs, in one actual fixed high-color state. With complex fixed labels the coefficients may be complex; take a nonzero real or imaginary part of the selected current. The next step uses a full residue instead, and has a stronger integer-lattice interpretation.

## 4. Actual pair of ORIGINAL edge orientations: 11 edge-disjoint routes from each prescribed low root to H, and no other low wrap change

This is a global algebraic reachability statement stronger than the prior top current path/cycle alternative in its endpoint restriction. It is not a valid sequence of vacancy recolorings.

In the unrestricted graph polynomial P_G, expand each edge factor by choosing one of its two endpoint variables. Identify the choice with an orientation towards that endpoint; monomial exponent is indegree. Write x^b=x^a prod_v z_v^(w_v), z_v=x_v^11, 0<=a_v<=10. Thus the coefficient of x^a is a homogeneous polynomial C_a(z) whose z-monomials correspond to orientation indegree vectors

    b_v=a_v+11 w_v,  0<=b_v<=d(v).

The signed coefficient counts orientations of that indegree vector. Since G is not eleven-colourable, reduction z=1 makes C_a(1)=0. For the monomial (2) the partial derivative with respect to z_u at z=1 is nonzero: it is precisely the x^a coefficient of D_u by the earlier gradient theorem. At u degree11 and a_u=0, w_u is 0 or1. Therefore the signed sum over orientations with w_u=1 is nonzero and the signed sum with w_u=0 is its nonzero negative. Choose an orientation O_1 of the first kind and O_0 of the second (one can choose opposite coefficient signs, although the path argument needs only their existence).

At every other original degree<=12 vertex, a_w>=2 forces w_w=0 in BOTH orientations. Thus **u is the ONLY original low vertex at which the orientation indegree changes**. Let R be the graph of original edges on which the orientations differ, directed towards the chosen endpoint in O_1. At each original vertex v its net indegree minus outdegree in R is exactly

    11 (w_v(O_1)-w_v(O_0)).

At u it is +11, so all 11 original incident edges reverse and enter u. Every other low vertex is balanced. Every other unbalanced vertex is in H; total high wrap change is -1. Decomposing this unit-capacity integral flow into edge-disjoint paths and cycles proves:

**For EVERY original degree11 u there is a pair of actual original graph orientations with identical residues and exactly one changed original low vertex (u), whose reversal network carries ELEVEN edge-disjoint directed routes between u and original high vertices.** They may terminate at the same high, may pass through other high vertices, and may share internal vertices. No other low can be an imbalance endpoint. This is simultaneous for all eleven routes of a given u, NOT for all different choices of u.

High sites of degree13 through21 have at most one wrap unit in either orientation; those of larger degree can have more. If W is the set of changed vertices, every W vertex has reversed degree at least11. A same-sign reversed edge among W consumes a minority-direction incidence of at least one high changed endpoint; total such incidences bounded by sum_{h in W intersect H} floor((d(h)-11)/2)<=sum_{h in W intersect H} q_h. For |W|>=3 the cross-sign reversed edges among W form a simple bipartite biplanar graph with <=4|W|-8 edges. Hence, with Z=V-W,

    |E_R(W,Z)| >= 3|W|+16-2 sum_{h in W intersect H} q_h.

(This standard bipartite planar bound also covers isolated vertices when summing two pages; for |W|=2 there is at most one internal edge and at least20 boundary reversed edges.) This gives an arbitrary-size necessary relay requirement for a multi-endpoint reversal network. It does not prove that these relays permit actual legal color exchanges.

## 5. Explicit all-order high-excess target, and why separate transfers do not close it

The ORIGINAL budget is L=|{d=11}|, Q=sum_H q_h, q_h=d(h)-12. Euler yields L-Q>=24. At every high h the capacity for wrap DECREASE between two orientations is at most floor(d(h)/11)<=q_h (including q=1). Thus if a single pair of orientations with shared residue vector were forced to gain one wrap at more than Q roots, with every remaining nonhigh wrap unchanged and no compensating low wrap losses, it would be impossible, independently of graph size:

    total gain at degree11 vertices <= sum_H floor(d(h)/11) <= Q.

In particular this would close the isolated-low-root case if the individual orientation transfers could be made jointly in one pair for all L. Our new lemma gives each u exactly this transfer WITHOUT an extraneous low endpoint, but the residue vector and orientation pair can vary with u. Adding flows or capacities inferred from different pairs is invalid.

Also all degree11 wrap-gain endpoints of one pair must form an independent set (each receives all its incident original edges in O_1, so adjacent roots cannot both gain). Even for independent roots one cannot simply assume there is a proper exterior coloring making all blocked simultaneously. As a purely algebraic criticality barrier, take the abstract (not biplanar) 12-critical join K9 + C5. The cycle roots have original degree11. Delete two nonadjacent cycle vertices at positions 1 and 3. The K9 uses nine colors, leaving two for cycle vertices 2,4,5, with 4 and5 adjacent. The first deleted vertex is rainbow-blocked iff vertex2 differs from vertex5, the other iff vertex2 differs from vertex4. Exactly ONE is blocked in every proper exterior coloring. The join is indeed vertex-critical: deleting a clique vertex leaves K8+C5 (11 colors), deleting a cycle vertex leaves K9+P4 (11 colors). This is NOT a biplanar counterexample or a lower bound search, only a direct disproof of a generic simultaneous-rainbow premise based on criticality. Its high excess Q=9 exceeds L=5, so it does not defeat a possible biplanar/Euler-specific synchronization theorem.

The next precise all-size target is now to make ONE residue/orientation object carry enough root gain into H to exceed Q, or find a different contradiction to the simultaneous projection identity. The biplanar geometry was genuinely used to eliminate ALL degree12 endpoints in the individual transfer, not merely to test a local pattern. But no synchronization theorem has been obtained and no successful colouring follows yet. No finite-order enumeration or conditional repair construction.
