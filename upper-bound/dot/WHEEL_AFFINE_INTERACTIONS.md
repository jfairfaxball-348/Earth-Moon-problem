# Actual clean even-wheel locks and arbitrary rim-only interface edges

30 Dec 2026, 00:28 UTC. Builds on [AFFINE_CONNECTOR_CONSTRAINTS.md](AFFINE_CONNECTOR_CONSTRAINTS.md), [BATCH_SIGNED_TRANSFER.md](BATCH_SIGNED_TRANSFER.md), and [EVEN_WHEEL_OVERLAP.md](EVEN_WHEEL_OVERLAP.md). All proofs below are unconditional. This strengthens the earlier exact two-bridge result to **arbitrarily many cross contacts** of a natural type, and characterizes the actual exterior-color obstruction of any clean even wheel at arbitrary rim length. The occurrence of suitable wheel interactions remains open.

## 1. Unpaid wheel palette classification (actual lists)

Let W be a clean induced wheel with degree-11 center x, even chordless rim C_l, l>=4, every rim vertex originally degree12. Orient spokes from center, rim cyclically. Baseline a(x)=l, a(rim)=1; p(x)=2, p(rim)=−1. For any proper coloring of its exterior, if W cannot be colored then its center's list has EXACTLY l colors and every rim list exactly two (any extra color at any vertex pays the wheel by its nonzero p).

Apply the interpolation identity with no connectors and rationally independent real color labels: the exact necessary equation is

    2 sum_{c in L(x)} c = sum_{v in rim} sum_{c in L(v)} c.

Thus no color outside the center palette occurs on the rim; EACH of the l center colors occurs in exactly two rim lists. Construct a multigraph on the rim positions, with one edge per center color joining its two occurrences. Every position has degree2 (parallel edges possible).

Suppose the center chooses color c. Exactly its two occurrence positions u,v now have singleton lists, the other rim positions still have two colors. Since W is uncolorable, at least one of the two u-to-v rim paths is uncolorable with these forced endpoints. Greedily propagate from u along that path. At any internal vertex with two feasible colors, every subsequent internal vertex has both colors feasible, so the singleton endpoint could be satisfied. Hence failure means the entire path is forced, each successive rim edge shares the propagated color, and the final singleton conflicts. Each such shared color appears exactly twice and is distinct from c. They constitute the rest of the palette-cycle component containing c: each internal position uses its two path-edge colors, each endpoint uses c and its incident path-edge color. This includes an adjacent singleton conflict, the two-parallel-edge case.

It follows that for EVERY palette edge c, all other edges in its palette-cycle component are actual rim edges. Every color edge therefore lies on a rim edge (choose another edge of the same component). The edge multiplicities m_i around C_l satisfy m_{i−1}+m_i=2, m_i nonnegative integer. Exactly two cases:

* **Edge-palette pattern:** every m_i=1. Each rim edge has a distinct color; each rim list is the two incident edge colors.
* **Doubled matching pattern:** multiplicities alternate 0,2. Each pair in a perfect matching of the rim has the same two-color list, and the pair palettes are disjoint.

Both indeed obstruct every center choice by the path argument. This is a full necessary-and-sufficient lock description for any clean even wheel with baseline lists, not a bounded patch experiment. It imposes constraints on EVERY exterior coloring of a wheel in a hypothetical critical graph; in particular each rim's nine exterior neighbors are rainbow with colors exactly the complement of its two-element edge/paired palette. Each root's exterior neighbors are rainbow and their colors are absent from the entire rim palette. Need use criticality and two-page geometry to force a coloring violating these conditions, or an interacting pair.

## 2. Two disjoint wheels, exact auxiliary linear-factor coefficients

Let A,B be two disjoint clean even wheels; their union is induced (all cross contacts included). There are K actual edges between the two wheels. Fix an exterior coloring of G−(A∪B). Apply the region interpolation functional only to A, using its full lists before B is colored; this supplies one affine forbidden equation on B,

    h_0 X_0 + sum_{v rim of B} h_v X_v = C,

where 0 is B's center, k_j is its number of A contacts, and

    h_j=2*[j adjacent to A center]−#A rim neighbors.

If B is colored from its enlarged exterior lists while avoiding this equation, A extends. This is exact via (A) in AFFINE_CONNECTOR_CONSTRAINTS, even if there are arbitrary many contacts. Write l for B rim length, s_v=(-1)^v in cyclic order, H_s=sum h_v s_v. Its exterior caps are at least the one-defect profile b=(l−1 at center, 1 at each rim), plus k_j. Seek coefficient of P_B*(h·X−C) at b+e_j+e_k with two extra exponents allocated to cross incidences (same vertex permitted only with k_j>=2). This target has the full degree e(B)+1. The affine constant does not contribute. In the usual wheel polynomial sign convention, these exact coefficients are:

    center twice:                   2 h_0
    center and rim v:               h_v + s_v H_s − h_0
    distinct opposite-parity rims: −h_v − h_w + 2h_0
    same-parity rims, incl. twice: −s_v H_s − h_0.          (W)

Any nonzero gives a directly reducible union by CN followed by interpolation. No dependence on rim length or distances except parity.

Proof. Put S=sum X_v, H=sum h_v X_v, P_C=product_v(X_v−X_{v+1}). Extracting center exponent l−j in P_B produces (−1)^j e_j(X)P_C (j=0,1,2). Consequently for the three center exponents l+1,l,l−1 in P_B*(h·X−C), top-degree relevant rim polynomials are h_0 P_C, (H−h_0 S)P_C, and (−S H+h_0 e_2)P_C respectively.

The base all-ones coefficient of P_C is 2, and at 1+e_v−e_w for v≠w it is s_v s_w: select exactly the directed path from w to v in the cyclic edge expansion. For two plus positions v,w and two distinct minus positions z,t, the coefficient is s_v s_w s_z s_t if the minus positions lie one on each open arc between v,w, and zero otherwise. This follows by choosing the two disjoint selected intervals, each starting at a minus and ending at the next plus. If plus positions coincide, exponent 3 is beyond the rim's degree2.

Using sum s_v=0, the coefficient of S H P_C at a target with two extra rim exponents is h_v+h_w for opposite parity, and s_v H_s for same parity (including a doubled exponent). Explicitly in the distinct case, let A',B' be the open arcs and let their sign sums S_A,S_B and weighted sign sums H_A,H_B. The two-minus contributions total s_v s_w(H_A S_B+S_A H_B). For opposite parity the arc sign sums are both zero; for same parity both are −s_v. The other single-minus/base contributions give h_v+h_w+(s_v+s_w)(H_A+H_B). For a doubled exponent the direct calculation gives s_v H_s. Similarly e_2 P_C has coefficient 2 for opposite parity, −1 for same parity (including double). Finally H P_C at a one-extra exponent has coefficient h_v+s_v H_s, and S P_C coefficient1. These prove (W).

## 3. Unconditional arbitrary cross-contact theorem

**Two disjoint clean even wheels with at least TWO cross edges, all of which are rim-to-rim, are reducible regardless of how many extra contacts there are, and regardless of both wheel lengths.**

Here h_0=k_0=0 and h_v=−k_v. If there are contacted rim vertices in both parity classes, choose one of each. The opposite-parity coefficient is k_v+k_w>0. Otherwise all contacts are in ONE parity class; allocate two extra exponents to any two cross incidences (if same vertex then k_v>=2). The same-parity coefficient is sum k_v=K>0. Both exponents fit actual exterior lists. This uses the interpolation equation and not an induced unicyclic interface requirement, so the earlier two-bridge theorem is strictly extended to arbitrarily many contacts. Centers and all high exterior vertices are handled automatically by the given lists.

More generally (W) permits arbitrary center contacts and signs whenever one coefficient succeeds. If all contacts are at rim vertices of B but mixed weights, same-parity concentration can cancel if H_s=0. For three contact edges with A center once and two A rim contacts, all into B rim vertices of one parity, the total h sum is zero; swapping the wheels often helps but can fail if A rim contact positions are opposite parity. The constant C in the affine equation then has extra structure: after rationally independent labeling, 2Y_{z0}−Y_{z1}−Y_{z2}=C. For nonzero C, the positively weighted variable z0 must have one fixed color in any forbidden tuple, as its coefficient vector has a unique positive coordinate. Since B has at least two extra list incidences, exclude that fixed color from z0 and retain another extra at a nonzero-transfer B vertex; B can color, so C≠0 resolves. If C=0 the forbidden equation is exactly equality of all three connector colors. Need show these colors can be made nonidentical or handle the actual lock. If z0,z1,z2 include adjacent vertices this is automatic; same-parity rim contacts are nonadjacent.

**Real limitation of neutral one-port interactions:** do not assert all >=2 cross-edge wheel pairs universally list-reducible. Suppose three cross edges from A center and two ADJACENT A rim vertices all meet the same single port z of B. Give the two A rim contact vertices identical three-color lists T, give A center T plus l_A−2 other colors, and give each noncontact matched rim pair its own disjoint two-color palette (matching includes the contact pair). For any color from T at z, A's residual lists are the doubled matching lock, so A is uncolorable. Give B any baseline locked wheel assignment, enlarge the list at z by the three fresh colors T (disjoint from all baseline B palettes). Any coloring of B uses a color of T at z, since the baseline B assignment is uncolorable. Thus the union has a valid lower-bound list assignment not colorable. With l_A,l_B<=8 choose palette overlaps as needed within 11 colors (e.g. both rims length4, one common base palette of size4 and fresh T size3). This is a local list obstruction, not an Earth–Moon counterexample. It proves one needs actual exterior coloring or another region for neutral center-plus-adjacent-pair contacts; do not expand finite order to try to eliminate it algebraically.

## 4. Verification and next target

The coefficient formulas (W) independently checked by explicit expansion of every rim edge factor for lengths 4,6,8,10, 56 deterministic mixed-sign weight vectors, all doubled and two-position targets plus center-and-rim targets. All agree. The proof is at arbitrary l; tests only verify the algebra. Next: classify all neutral center-contact patterns with (W), actual wheel palette constraints and generic-label affine locking. Combine arbitrary rim-only interface payment with the global packing dichotomy, particularly attempt forcing two wheel regions to have >=2 rim-only interactions or a larger degree-feasible signed network. No universal upper-bound improvement yet.


## 5. Stronger generic-label avoidance: all nonneutral multi-contact pairs

30 Dec 2026, 00:33 UTC. This improves Sections 2–3 using actual lists. It does not require a new preprint.

For any free region with b=a−e_root, translation invariance of its graph polynomial gives

    sum_v (b(v)+1) p(v)=0.

Indeed sum_v partial_v P=0 and take its coefficient at b (provided b nonnegative; wheels have this). In the affine interpolation constant C, the coefficient-vector sum on the independent color labels is therefore sum_v p(v)k(v)=sum_z h_z, where k(v) counts cross contacts. In particular for a clean wheel A with K cross edges and a_0 center contacts,

    total coefficient-vector sum of C = 3 a_0−K.

Call A **neutral for this interface** if 3a_0=K. If not neutral, C is nonzero for EVERY choice of exterior lists and color labels. Label the eleven colors by rationally independent real numbers as in AFFINE_CONNECTOR_CONSTRAINTS.

**Deletion avoidance lemma (arbitrary free regions).** Suppose the other free region B has nonzero p_B at every contacted vertex. If any coefficient of a color c in the constant C is positive, delete c from all augmented B lists at vertices with h_z>0; if a coefficient is negative, delete c at all vertices with h_z<0 instead. Each deleted list color consumes at most one interface bonus there. After deletion the affine equality is impossible: its coefficient at c has the wrong sign or is zero. If ANY contact bonus remains, B is colorable by its one-extra-color transfer at that vertex, and A then extends. The argument also works with additional external list slack. In particular for C≠0, mixed positive and negative aggregate contacts always leave a bonus, as does any contact multiplicity causing K>number of nonzero h_z. This includes single-port interfaces with >=2 contacts and nonzero aggregate; no sign-cancellation calculation needed.

For two disjoint clean even wheels, all B transfer entries are nonzero. Suppose A is nonneutral and K>=2. By deletion avoidance the only remaining case needing the coefficient test (W) is K=number of nonzero contact variables B and all aggregates have the same sign. Then every B contacted vertex has precisely ONE contact; hence every nonzero h_j is the same number h, either +2 (all A contacts from its center) or −1 (all from its rim).

If B center is uncontacted, (W) immediately succeeds by choosing opposite rim parities if both present, otherwise any two contacts of the one parity. If B center has a contact and all other contacts are on rim, write n_+,n_- for the numbers of contacted rim vertices of each parity, so H_s=h(n_+−n_-). If n_+≠n_-, a center-and-rim coefficient h_v+s_v H_s−h_0=s_v H_s is nonzero. If n_+=n_-=q, then q>=1; when q>=2 choose two distinct contacted rim vertices of the same parity, with coefficient −h_0=−h≠0. This leaves just q=1, i.e. K=3 and B itself neutral (center and two opposite-parity rim contacts).

We conclude:

* **Every pair of disjoint clean even wheels with exactly TWO cross edges is reducible, including center contacts and mixed signs.**
* If K=3 and both wheels are nonneutral, the union is reducible.
* If K>=4 and at least one wheel is nonneutral, the union is reducible. In particular every pair with K>=2 not divisible by 3 is reducible.
* In a minimum counterexample, ANY nonreducible pair with K>=4 must be neutral on both sides: exactly K/3 contacts at each center, and K must be a multiple of 3. Since each center has only 11−l exterior edges, the charge is K<=3 min(11−l_A,11−l_B). For K=3 a nonreducible pair must have at least one neutral wheel. The exceptional one-side-nonneutral pattern just above requires B's 3 contacts at center and opposite rim parities, with all A contacts from centers or all from rim, and the contacts at B distinct. Swapping the argument can eliminate further cases.

This yields a precise degree-budget restriction for a large family of wheel regions: multi-contact interactions cannot be distributed only along rims; they require exact center participation, not merely an arbitrary unavailable sign. It still does not prove that the Euler packing produces disjoint clean wheels with a nonneutral interaction, nor that all neutral pairs are irreducible. The explicit list obstruction in Section 3 shows at least one neutral geometry really needs more than a local lists guarantee.

For a neutral wheel, C=0 is much stronger than merely its total coefficient sum being zero: its enlarged lists chosen for interpolation must still have every center-palette color occurring exactly twice in the enlarged rim lists, and no other colors. With generic labels, failure of deletion avoidance in all exterior colorings hence imposes actual palette balance even BEFORE the neighboring wheel is assigned colors. This is a promising new criticality condition, distinct from the original single-wheel lock.
