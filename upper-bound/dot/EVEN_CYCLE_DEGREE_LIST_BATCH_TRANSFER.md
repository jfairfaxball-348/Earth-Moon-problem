# Degree-list even-cycle batch absorption with half-weight transfer

30 Dec 2026. Unconditional arbitrary-order closure lemma for a non-Gallai degree-list batch (not ordinary tight greedy gateways). Complements BATCH_AFFINE_GATEWAY_GROWTH, AFFINE_GROWTH_AND_WEIGHTED_MACRO, and GALLAI_BOOTSTRAP_CLOSURE. Works for cycles of ANY even length; no claim all free closures force a uniform-aggregate cycle.

Let A be full-payment affine region (baseline lists 11−d_G(v)+d_A(v); any strict extra pays), with actual profile space P. Let B be a disjoint induced even cycle length l>=4, each u∈B having k_u=d_G(u)−11 contacts to A (residual degree exactly11 after deleting A). Thus before coloring A each B list at least2. For p∈P write w_u(p)=sum_{v∈A∩N(u)}p_v. Assume at least one p0∈P has w_u(p0)=a≠0 constant for ALL u∈B. Then unless A∪B already reducible:

* A∪B is full-payment at EVERY vertex, including the whole cycle B. This absorbs a degree-list batch whose vertices need only k=d−11 contacts, rather than the tighter k=d−10 greedy threshold.
* Every p∈P satisfying alternating balance sum_even w_u(p)=sum_odd w_u(p) extends to actual profile p' on A∪B with p'|A=p and p'_u=−w_u(p)/2 on B.
* At most one dimension of old profile space lost (one linear condition). A target profile with w≡0 survives unchanged by zero-extension, so cycles may add geometric connectivity without changing its support or total.
* Uniform p0 extends with total s' = s−la/2 (can become zero; cannot assume otherwise). No assumption A connected in either page.

## 1. Even 2-list cycle invariant lemma

Let C be an even cycle; each vertex u has a list of EXACTLY two distinct colors. Suppose real weights w_u are such that EVERY proper list-coloring of C has the same weighted color-indicator vector Z=sum_u w_u e_(color(u)). If the weights' sum on even positions equals their sum on odd positions, then

    Z = (1/2) sum_u w_u sum_{c∈L(u)} e_c.             (1)

In particular constant weights always meet balance.

Proof: if all lists identical, two alternating colorings are complementary (use both labels at every vertex over the two colorings), hence average gives (1). Otherwise partition cyclically into maximal consecutive runs of identical 2-lists. Each run has exactly two possible internal alternating states. Between neighboring runs, distinct lists share at most one color. If no shared color, no constraint; if one, prohibit precisely the one pair of states in which both endpoints use that color. Thus a cycle of binary runs with zero or one forbidden binary pair on every boundary; with two runs there are two boundary constraints between same pair. Call a run aligned if both its adjacent boundaries are constraints and their forbidden states at that run are DIFFERENT. If both constraints but forbidden states equal, call it a break.

Claim: either there are two complementary globally proper run assignments, or at most one run is forced to one state, and every other run is individually flippable in some pair of proper assignments which differ ONLY at that run. Here "forced run" means one of its two states never appears in any proper coloring.

To verify, fix a run i. If we require neighboring run states SAFE for both choices at i, each boundary with a constraint imposes that neighbor take its nonforbidden state for this edge. Removing i leaves a path of the other runs. With single forbidden pairs, a path with at most one fixed endpoint always satisfies. With both endpoints fixed, failure happens only when a unique forcing chain starting at one fixed endpoint propagates through entire path and contradicts other fixed endpoint. A disjoint-list boundary stops it. At each interior run, propagation requires incoming forbidden state DIFFERENT from outgoing forbidden state (forced incoming-safe state must be outgoing-forbidden). Likewise for its fixed endpoints to be mutually contradictory, both endpoint runs must have DIFFERENT forbidden states at their two boundaries. Hence failure of this safe-neighbor demand requires that ALL runs other than i are aligned, with constraints on all boundaries. This also holds for two runs: both safe demands on sole remaining run conflict only if its two forbidden states differ. If i aligned too, choose one forbidden state at each run normalized by its outgoing edge: since incoming state is opposite, consistency propagates around cycle and both complementary assignments exist. If instead i breaks, assigning its common forbidden state forces all other run states round cycle and contradicts itself; therefore i is forced to safe state. Unique such break, every other run flippable by safe-neighbor construction. In any other case safe-neighbor demand works at every run. (Cycle is always 2-list-colorable because even: if lists differ, start at a vertex with a listed color absent from its previous neighbor's list, color greedily through path.) This proves claim, including cycles with disjoint boundaries.

If two complementary assignments, average their equal weighted vectors gives (1). Otherwise each flippable run has equal weighted color vector in its two alternating states; subtract states, so its internal alternating weight sum is zero. There is at most one forced run; global alternating balance means its alternating sum also zero (each run inherits global parity up to overall sign). Therefore even a forced run contributes exactly half its weighted list indicator, and (1) follows. QED.

## 2. Apply to full-payment expansion

Fix a proper exterior coloring outside A∪B. Use list lower bounds (11−d_G+degree in A∪B), and choose exact subsets if needed. Whenever union locks, for EVERY proper coloring of B, A must fail with list bounds tight (otherwise a duplicate contact color or any unused augmented list entry is a strict extra and pays). For each p∈P this gives actual invariant on B colorings:

    C_A(p) = sum_{v∈A} p_v indicator(augmented L(v))
           = sum_{u∈B} w_u(p) e_(color(u)).         (2)

At baseline, B lists exactly2; (1) for every alternating-balanced p implies C_A(p)=1/2 sum_{u∈B} w_u(p) indicator(L(u)). Hence desired p' identity.

If there is any extra at A, color B first (even cycle 2-choosable), then original full payment pays. If there is any extra at a B vertex, choose two different 2-subsets there, exact 2-subsets at other B vertices, always same A augmented lists. If union locked, (2) holds on both restriction families and p0 uniform nonzero satisfies balance, so by (1) right side differs by a/2 times nonzero color-vector difference while C_A(p0) unchanged. Contradiction. Thus extra anywhere in B pays too. QED.

All these arguments are actual color-list identities; no need AT polynomial nonzero or list-BK. In particular a degree-list even-cycle closure can preserve full payment and transfer profiles even when none of its vertices individually meets greedy threshold.

## 3. Next occurrence direction

For singleton degree11 root x with low12 induced even page link, A={x}, p=1, B each contact1, uniform a=1; this recovers clean wheel profile (center1, rim−1/2). More generally after arbitrary full-payment region growth, in a stationary quotient any outside all-low cycle where each vertex has exactly one (or generic d−11) A contact is a degree-list batch. If its contact profile sums equal nonzero under one available profile, this lemma absorbs the full cycle. Then arbitrary gluing and tight-gateway growth reapply, preserving zero-target profiles when possible. Distinct cycles can be absorbed successively where actual induced/cut conditions hold. Chorded non-Gallai blocks and nonuniform contact profiles remain to be handled; cannot claim this replaces every degree-list batch. No universal result.

## Independent local audit

[verify_even_cycle_half_transfer.js](verify_even_cycle_half_transfer.js) and [even_cycle_half_transfer_audit.json](even_cycle_half_transfer_audit.json) enumerate proper 2-list colorings independently, check via linear algebra that the half-list identity follows from all actual color-vector invariants plus the alternating balance equation, and also directly check the combinatorial forced-run/flippability claim. Exhaustive 54,513 list assignments on C4/C6 with 4-color universe and C8 with 3 colors (606,480 actual colorings), plus 1000 targeted deterministic random assignments on C8..C14. All passed. These finite local audits check the general identity and run lemma; the proof itself permits arbitrary even length. Not a graph-order search or an occurrence proof.
