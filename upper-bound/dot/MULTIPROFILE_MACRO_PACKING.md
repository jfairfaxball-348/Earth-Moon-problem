# Multiple affine profiles for wheel and saturated fan regions; global stationary packing

30 Dec 2026, 02:45 UTC. Builds on [HUB_SATURATED_FAN_LOCKS.md](HUB_SATURATED_FAN_LOCKS.md), [WHEEL_AFFINE_INTERACTIONS.md](WHEEL_AFFINE_INTERACTIONS.md), [AFFINE_GROWTH_AND_WEIGHTED_MACRO.md](AFFINE_GROWTH_AND_WEIGHTED_MACRO.md), and [STATIONARY_WHEEL_PACKING.md](STATIONARY_WHEEL_PACKING.md). All unconditional.

## 1. Extra independent profiles from actual lock parities

In a clean even wheel lock every center color occurs on adjacent rim vertices (full palette classification), hence exactly once on each parity. There are TWO independent affine identities, not just the summed center+2 rim−1 profile:

    sum(center list) = sum(even rim lists) = sum(odd rim lists)

coordinatewise in formal color indicators. Choose p^E: center+1, even−1, odd0, and p^O the counterpart. Although some entries zero, full payment at any vertex already proved for wheel; these are extra valid identities. A connector whose aggregate is zero for BOTH must either have no contacts, or center plus exactly one even and one odd rim contact. In particular same-parity center+two contacts is not genuinely neutral.

For a saturated fan macro of f=q+1 private fans at high h, each double-bad fan has repeated rim colors on adjacent path vertices of opposite parity, and both singleton bad colors at EVEN endpoints. Thus for every fan i

    sum(even_i rim lists) = sum(center_i list),
    sum(odd_i rim lists) = sum(center_i list) − sum(bad_i pair).

Bad pairs partition h list. There are f+1 independent profiles:
- for each i, p_i center_i+1, even_i−1, all other vertices zero;
- global p_* each center+1, each odd rim−1, hub h−1, all even rims zero.

Sum gives old profile +2 at center, −1 all noncenters. For any boundary connector let c_i∈{0,1}, e_i,o_i be center, even, odd contacts in fan i, and h_c∈{0,1} hub contact. It is fully neutral (all profiles zero) iff

    e_i=c_i for each i,      sum_i o_i + h_c = sum_i c_i.

In particular contact count of any fully neutral connector is a multiple of 3, exactly 3 sum c_i. It cannot be rim/hub only. For greedy-eligible original d11/12 connectors with tight k=d−10=1 or2, nonzero profile always exists and the full-payment affine growth lemma absorbs them. A connector with k>d−10 and nonzero any profile immediately pays region. This applies to arbitrary q,f and fan lengths; neutral three-contact cases remain.

## 2. Global stationary packing of uniform cones AND saturated fan macros

Consider pairwise disjoint stationary regions in an actual minimum counterexample G, each one of:
* clean even wheel or full uniform-saturated cone (R constant, full payment, root original11 and rim12, noncenter weights −1), with center-spokes entirely in their own page and ordinary rim chords possibly mixed pages;
* saturated fan macro D built from q_h+1 private wheels at a high h, each full wheel on its own page, all own-page center neighbors in that wheel, and no extra internal private contacts.

Stationarity means deleting any one region leaves every exterior vertex degree≥11. Distinct regions have no cross contacts at their original d11 centers, since stationarity of the other implies that such an adjacency would lower degree11. Every cross contact is therefore at negative-weight −1 vertices in each region. Uniform cones of types previously proved and saturated fan macros (by HUB_SATURATED_FAN_LOCKS §3) have at most ONE edge per region pair, so interface graph simple. Assume the chosen family belongs to these proved multi-contact types (e.g. clean even and uniform six-rim chordal cones). If a region contains all its wheel edges on one page, page contraction charge of fan macro is F_i=sum of its rim lengths≥4(q_h+1). Uniform cone charges previously ≥3.

For any outside u, q=d_G(u)−12≥0, each region has at most q+1 neighbors of u by stationarity. A duplicate loss in contracting a nontrivial page component requires ≥2 noncenter contacts: center has no exterior spoke on own page, and is isolated in its opposite page within that region. For each region write c=#center contacts and p=#noncenter contacts, k=c+p. Duplicate contribution ≤p−1 when p≥2. For macro c can exceed one; the uniform cone has c≤1.

For every touched region with NEGATIVE total aggregate w (−m<0) of chosen uniform profile, the previous hub color-shift argument holds unchanged: all inter-region contacts have weight−1, the affine constant shifts by m e_color(u), and at most 1+floor(r_i/m) hub colors block its use as last region of its interface component. Thus for negative groups with at least two noncenter contacts,

    sum_{negative groups}(k_i−1) ≤ q+1

in a minimum counterexample (otherwise HS repairs u and these groups). Their duplicate contribution at most this sum. For other groups with nonnegative aggregate, uniform center weight is R (clean/macro 2, chordal six-rim 3). For **clean wheels + saturated macros** (weight2), p≤2c, so such a duplicate group consumes ≥3 contacts and gives at most p−1 duplicates. For uniform R=3 six-rims, center contact ≤1; nonnegative groups with p≤3 consume 3 or4 contacts, contribute ≤2. When q1, k≤2 forces all duplicate groups negative. When q2, k≤3 forces every nonnegative duplicate group p2,c1, duplicate1. Hence s(u)≤2 at q1 and ≤6 at q2 by same color-shift accounting as stationary wheel. For q3, nonnegative duplicate groups k≤4 give ratio ≤1/2 (p3,c1 in R3 case); negative groups contribute t≤q+1=4 and consume at least t+1 contacts (≥t+2 if t=4). Thus s(u)≤max_{t≤4}(t+floor((15−contacts_neg)/2))≤8≤3q. For q≥4 the degree-only estimate s≤floor(q(12+q)/(q+1))≤3q (q4 gives floor12.8). At q0 no duplicate contact. This proves global s(u)≤3q without extra correction.

Sum Euler contraction identity once over family. Cross-region duplicates absent; exterior total Q_out excludes every internal high q_h. Obtain

    sum F_i ≤ 3 Q_out + D,    D=6n−12−e(G).

If L_cov original degree11 centers covered by family and Q_in=sum internal high excess, each region F≥3 per covered root (fan macro stronger F≥4 per root). Hence

    L_cov ≤ Q−Q_in + floor(D/3),
    L_uncovered = L−L_cov ≥ 24+Q_in + ceil(5D/3).

Thus absorbing a saturated hub's q+1 roots into a stationary macro removes q from the exterior charge and forces more uncovered roots. This is a genuine global arbitrary-order unavoidability alternative, even when stationary macros interact. It eliminates the per-hub +1 from treating q+1 fans as merely an unresolved local obstruction. It is not yet guaranteed that all roots are covered or that the uncovered ones furnish reducible nonstationary regions.

## 3. Profile-space preservation through single-edge trees and growth

For any full-payment region, collect all valid linear lock identities into a vector space P_D. Tight gateway with nonzero aggregate in some profile grows entire region (previous proof), and EVERY profile extends by assigning new coefficient minus its aggregate, so dimension cannot decrease. If gateway has more than threshold contacts, any nonzero aggregate pays. Neutral means kernel of ALL profiles.

Glue two disjoint full-payment regions along a single edge uv. Full payment of the union follows even before considering profiles (with extra at A, color B with bridge bonus first, then A). If union locks, possible colors at the two bridge ends before the other side is colored must be a common SINGLE color: each side individually colorable, and if they could realize distinct colors the union colors. In each profile augmented affine constant equals its bridge endpoint weight times the forced color indicator, by removing that color. Therefore every profile in

    {(p_A,p_B)∈P_A⊕P_B : p_A(u)+p_B(v)=0}

is a valid full-union affine lock identity. Dimension at least dim P_A+dim P_B−1, no sign restriction. Across an arbitrary tree of region glues this loses at most one dimension per edge; clean wheel has ≥2 profiles, saturated macro with f centers has ≥f+1. Hence tree union of r original roots retains at least r+1 dimensions, plus arbitrary tight growth. A connector is neutral iff its contact vector annihilates this explicit profile space (in tree case, a linear combination of bridge-end constraints). This is a tractable vector/flow characterization of neutrality rather than a single scalar cancellation. Do not infer contradiction from dimension alone: profiles with zero boundary aggregate may legitimately be tautologies, and occurrence of a large connected tree still needs proof.
