# Actual affine invariants through arbitrary AT free closures with zero rows

30 Dec 2026. **New unconditional all-order bridge from ANY degree-AT free deletion history to actual exterior affine invariants.** Extends DEGREE_AT_AFFINE_BATCH_MOMENTS and BATCH_SIGNED_TRANSFER. Unlike earlier full-payment propagation, zeros at a batch vertex are NOT an obstacle to continuing while keeping actual identities. This directly connects unbounded greedy/Gallai bootstrap (not just special clean wheels) to the BK exterior boundary obstructions. Need still force a nonzero appropriate boundary profile (cancellation remains possible).

## 1. Definition and induction

For an induced region A put baseline f_A(v)=11−d_G(v)+d_A(v) (may be zero at forced root). A partial-payment actual profile space P consists of vectors p with these implications for ANY uncolorable actual list assignment L on A of sizes >=f_A:
* If some p∈P has p_v!=0, then |L(v)|=f_A(v). Equivalently, one extra color at any ACTIVE position pays A, regardless of inactive slack.
* For every p∈P, sum_v p_v indicator(L(v))=0.

Inactive positions have all profile entries0; lists there can be slack even in a lock. A full-payment region is special case. A singleton original degree11 root x has baseline0, profile p_x=1, and partial (full) payment trivially; if empty list locks, identity0.

## 2. Add arbitrary AT batch, including zero transfer rows

Let A have this property. For disjoint B choose an AT monomial alpha of graph polynomial P_B with c_alpha!=0 and alpha_i<=f_{A∪B}(i)−1 on B. These bounds mean B is colorable before A colored; includes singleton with current degree<=10 and any connected non-Gallai batch of current degree<=11 by degree-AT theorem (a degree-list surplus batch also has acyclic greedy orientation certificate, see below). Define w_u(p)=sum_{v∈A∩N(u)}p_v. Transfer exactly as in DEGREE_AT_AFFINE_BATCH_MOMENTS:

    T_i(p) = sum_u w_u(p) [X^{alpha+e_i−e_u}]P_B / c_alpha.
    p'|_A = p,     p'_i = −T_i(p).

Then A∪B has partial-payment profile space consisting of span of ALL such extensions, over all old p and allowed alpha. No requirement that T has nonzero entries, rank, sign or nonzero column-sum. Proof:

Fix ANY uncolorable lists on A∪B (allow inactive slack). B is colorable, including from any exact-size restriction of B lists. For each proper B coloring, A cannot color from residual lists; therefore every old ACTIVE position in A must have original augmented list exactly f_{A∪B}(v), and lose one distinct label per B contact (else old active surplus pays). At old inactive positions we do NOT need this: p_v=0 for all profiles. Old actual identity yields

    C_A(p)=sum_{v∈A}p_v indicator(augmented L(v))
           = sum_{u∈B}w_u(p)e_(color(u))

for EVERY proper B coloring, independent of what happens at inactive A vertices. Apply coefficient moment on ANY exact-size restriction of B lists, giving

    C_A(p)=sum_{i∈B} T_i(p) indicator(restricted L(i)).

If some B position i has an extra and T_i(p)!=0 for ANY transfer, changing only its exact-size subset yields a contradiction by same moment argument. Hence in lock every NEW active position exactly tight; other positions may be slack but zero in every extended profile, so identity holds USING ORIGINAL augmented lists, independent of restrictions. Linear span valid; any nonzero coordinate in span nonzero in some generator. Old active still tight. QED.

**Induct arbitrarily long.** Start root x11 singleton. Whenever a vertex current-degree<=10, add singleton with AT alpha0 (if current<=9 and aggregate nonzero, actual failure already impossible due multiple available colors; if zero it can be absorbed inactive). Whenever an induced connected degree-list batch of current max degree<=11 is non-Gallai, add entire AT batch by Hladký–Král–Schauz. If all batch current degrees<=11 and some <=10, an acyclic orientation with degree-minus-one cap can be built by ordering other vertices toward a spanning tree sink at strict vertex: every other vertex has one later neighbor to supply missing degree unit, root strict gives own allowance. Choose variable convention correspondingly, coefficient nonzero=1. Degenerate component singleton current11 is not AT without earlier payment; don't add illegally. These are precisely ordinary free-closure moves. All active/exterior actual identities persist at ANY later step, EVEN if many newly absorbed vertices have zero rows. New profile differences from alternative alpha can be added to span and potentially awaken old-zero interface positions later (via adding identities; do not claim an old inactive old-coordinate becomes nonzero by mere zero extension).

## 3. Consequence: actual color invariants on arbitrary free-closure exteriors

In a minimum counterexample G, for any proper nonempty D obtained by above freedom, every proper 11-coloring of G−D has actual exterior lists (size>=f_D), and D cannot color. Partial-payment identity holds, and every active D vertex sees its exterior neighbors rainbow (else its list has extra). Since on active vertices all exterior forbidden colors distinct, replace list indicator by full palette minus sum of exterior neighbor color indicators. Therefore for any retained p:

    w_z=sum_{v∈D∩N(z)}p_v on exterior,
    sum_(z of each exterior color) w_z = s = sum_{v∈D}p_v.     

This is EXACTLY the actual I_11 boundary invariant used in EXACT_BOUNDARY_CLASS_BK, not merely polynomial coefficient. In particular **ALL the rank, exact boundary class and high-incidence no-profile theorems apply to arbitrary AT free closures**, even when not full-payment everywhere. Need only actual nonzero w or s; an inactive zero row doesn't stop continuation. If D has absorbed one high in four-high K4 with surplus S<=25, THREE_HIGH_SMALL_SURPLUS_NO_BOUNDARY forces every profile's external w and internal s zero. For S26 same for nonzero total. Thus a direct target: find any free closure absorbing a high with nonzero external transferred vector (or nonzero s). No full-payment activation hypothesis needed anymore. The earlier rainbow clique-clone/omission results requiring every vertex paid now apply ONLY at active positions (or if all positions active), not unconditionally at all D.

There is also an unconditional apex contraction payoff if two page components cover support of any nonzero-total boundary profile; actual invariant suffices even for partial-payment D. For zero-total profile with active outside pair, use earlier contraction logic on actual coloring. No assumption D is stationary in these deductions.

## 4. Remaining cancellation

For D=G, actual identity would force s=0 (no exterior). More generally all profiles may have zero boundary aggregate, even when internal active. Thus free closure absorption by itself, even the whole graph, is NOT a proof. New work should seek:
- choose/branch over AT coefficients on each batch to generate enough linearly independent profiles or a nonzero sum;
- exploit stationarity, degree11 sources, and actual rainbow only at active positions to rule out all boundary maps zero;
- combine several root initiations with overlaps using genuine profile operations (do not assert arbitrary union of partial-payment regions retains full payment; need active interface payment conditions);
- use both-page contraction, exact high classes, or no-profile theorem after reaching enough highs.

This establishes the missing propagation of actual (not just leading coefficient) invariants through **arbitrarily long degree-list/greedy bootstrap regardless of zero rows**. It does not establish unavoidability of nonzero terminal profile. Universal upper bound remains12.

## Fixed-control direct free-cycle certificates (no identification required)

We re-ran the deterministic free closure on ONLY the six previously supplied adversarial controls (`bootstrap_P29_controls.json`, `gallai_bootstrap_controls.json`). Unlike earlier pair-identification closure experiments on p78bar and tbA, this implementation starts with JUST a degree11 root, tracks exact signed transfer through ordinary greedy gates and degree-list cycle (possibly one-chord) batches, and detects active slack. For these particular fixed controls, the terminal certificates happen to be nonzero AT coefficients; no need for conditional BK to certify coloring.

- Four 89-vertex high-degree adversarial controls: all 191 original degree11 roots immediately yield active slack by greedy signed path, as prior research found; some prefixes absorb highs before payment. Longest 9 steps. No disappearance.
- Both 492-vertex all-low controls p78bar and tbA: **24/24 original roots EACH, all 48 total, pay directly by free-root closure, one even-cycle batch, then greedy active slack WITHOUT merging any outside pair**. Longest 12 and 13 steps respectively (a batch counts as one step). No disappearance. Earlier experiments demonstrated repair using a pair plus degree-list batch; these are simpler no-identification certificates on same supplied graphs.

Saved [partial_bootstrap_probe.js](partial_bootstrap_probe.js), [partial_bootstrap_probe_results.json](partial_bootstrap_probe_results.json). Independent verifier [verify_partial_bootstrap_probe.js](verify_partial_bootstrap_probe.js) with [partial_bootstrap_probe_audit.json](partial_bootstrap_probe_audit.json) reconstructs root and each batch conditions, recomputes B's coefficient, then constructs FINAL monomial target (root exponent−1, slack exponent+1), checks actual list caps, and evaluates FINAL graph polynomial coefficient directly by vertex elimination (not using transfer recurrence). **All 239/239 direct certificates nonzero** including 48 cycle batches. Replays:
```
node partial_bootstrap_probe.js bootstrap_P29_controls.json gallai_bootstrap_controls.json > partial_bootstrap_probe_results.json
node verify_partial_bootstrap_probe.js partial_bootstrap_probe_results.json bootstrap_P29_controls.json gallai_bootstrap_controls.json
```
This means static minimum-degree/geometry adversarial controls are NOT obstructions even to direct AT free-root payment with a degree-list cycle; it suggests targeting THIS unbounded process rather than looking for small pair identifications. It does not prove that every critical biplanar graph contains such a payment, and no new graph orders or lower-bound candidates searched. The general actual invariant transfer survives beyond polynomial certificate success and is stronger at a hypothetical stationary/cancelled boundary.

## Terminal free closure without pinned ports: sharper deficit target

The facial deficit proof in BOOTSTRAP_DEFICIT_BARRIER applies with NO ports/group variables, p0=t=0, whenever an ordinary free closure D stops with nonempty residual min degree>=11 (then exterior >=12 vertices, so the occupied-face estimate holds). In same notation C=sum page component counts of D, l=#remaining original degree11 roots, h_*=#remaining original highs touching D, w=cut edges to ordinary remaining lows, one obtains directly from its equation (1):

    w+h_* <= l −12 + 6(C−2) −2(b−s_D−s_B).

In particular if D connected in BOTH planar layers, any proper stationary closure needs at least 12+w+h_* untouched original degree11 roots, regardless of Q/order. So a free AT closure that captures all but eleven roots and is page-connected cannot stop nonempty; combined with partial profile propagation, further challenge is proving a nonzero active payment before/at full deletion (whole deletion itself not enough). Compare old single-port bound l>=3+w+h*: the absence of pinned ports is a substantial counting advantage. This is immediate from the existing facial count, not new claim of forcing connected coverage or colorability.
