# BK augmentation: stronger arbitrary-order boundary support and rank obstruction

30 Dec 2026, 04:17 UTC. Conditional on the owner's BK9 preprint and the existing no-low-K8 theorem for the application to G. This is an all-order strengthening of EXACT_BOUNDARY_CLASS_BK, not an enumeration or a universal occurrence theorem. It uses BK on auxiliary graphs that need **not** be biplanar.

## General boundary-space theorem

Let R be ANY K8-free graph with max degree <=9. Let W be a real vector space of actual I_8(R) linear color-class invariants whose support union A consists of vertices of degree <=8 in R. A profile w has sum s(w) on EVERY color class of EVERY proper 8-coloring. Assume total functional s is not identically zero. Write n=|A| and r=dim W. For each u in A write a_u in W* for its evaluation row, so sum_{A} a_u=8s. These rows span W*.

**Theorem.** n>=11; if r>=2, n>=r+11. In particular a nonzero-total profile with support <=10 is impossible. With exactly 11 support vertices, its weights MUST be ten copies of s and one copy of -2s (so a profile with all opposite-sign weights smaller in magnitude than 2|s| needs >=12 support). The space in the 11-support case has rank exactly 1.

Proof, with two basic augmentation moves:

(1) For ANY J subset A of size <=9, introduce apex z joined to J. Every original vertex still has degree<=9, z degree<=9. A newly created K9 would contain K8 of R among J, impossible. BK9 therefore gives a proper 8-coloring. Its z color, restricted to R, avoids J. Hence there is an independent set I subset A−J with vector sum exactly s.

(2) If a,b are two nonadjacent support vertices outside J, we may additionally add edge ab. Maximum degree still <=9 since a,b not in J. Any new K9 not containing z would contain original K8 by dropping a; any K9 containing z would require K8 among J, whose edges did not change. Thus BK9 still applies. We can demand that a,b have DISTINCT colors while avoiding J in z's class. One can similarly add a star of multiple edges among support vertices outside J, as long as its center and endpoints have spare degree; dropping center rules out any new K9. In particular for J empty, no two support vertices can have forced equal colors in all 8-colorings.

For an individual profile with s!=0, apply (1) with J drawn from its actual nonzero support (other vertices have zero weight). If its support <=9, exclude it entirely, impossible. If exactly 10, exclude all but u for each u: w_u=s for every u, total=10s !=8s. If exactly 11, choose ANY pair a,b to remain and exclude the other nine. By (2), even if a,b were nonadjacent we can force them different. Thus at least one of the two must have weight s. Every pair has this property, so at most one exception, and total=8s forces exactly one exception of weight -2s. This proof works simultaneously in vector form on support union n=11, giving ten rows s and one -2s, hence r=1.

Now choose r−1 independent rows spanning a hyperplane U not containing s (choose a basis of rows and omit some basis vector with nonzero s coordinate). The profiles annihilating U include a nonzero-total one supported on <=n−r+1, which must be >=11. Thus n>=r+10.

To improve by one for r>=2, it suffices to rule out rank 2 on n=12: if n=r+10, choose r−2 independent rows whose span does not contain s and restrict to the dimension-2 annihilator. The support union there is <=12, and the preceding n>=r+10 gives exactly12.

Suppose r=2,n=12. For each nonparallel-to-s row v, its line U=span(v) misses s. Project to the scalar quotient by U, identifying s with 1. By the support bound, at least11 entries are nonzero in this projection. At least v is zero, hence exactly11, so no two nonparallel rows lie on same line. The 11-support classification with move (2) implies that their nonzero projected values are exactly ten 1 and one -2. Fix a nonparallel row w. In coordinates s=(1,0), v=(x_v,y_v), projection at v is (x,y) -> x-(x_v/y_v)y. Applied to w, as v ranges over other nonparallel rows the values are DISTINCT (all slopes distinct, y_w!=0) and all belong to {1,-2}. Thus there are at most THREE nonparallel rows. There are at least two: rank2 gives one and the second coordinates of all rows sum to zero. The profile evaluating second coordinates is a nonzero zero-total invariant supported on these two or three vertices, with nonzero individual coefficients and total zero. In any 8-coloring they must ALL have one and the same color: no nonempty proper subset can have total zero (for three entries, a zero pair would force remaining entry zero). Augmentation (2) with J empty forces a pair distinct, contradiction. QED.

This rank obstruction is independent of R order/chromatic-critical structure. It does not rely on a conjectural 7-coloring of common-high neighborhoods.

## Necessary compensation at the exceptional vertex

If a scalar nonzero-total profile has 11 support vertices, let b be sole -2s vertex. In every 8-coloring its class must contain exactly THREE of the ten s-weight vertices. Thus b has at least three nonneighbors in A. For any t<=9-d_R(b) chosen such nonneighbors we can add a star from b to them (other endpoints each have spare degree), and BK remains valid as above. Consequently it requires at least 3+(9-d_R(b)) nonneighbors in A; d_R(b)=7 requires >=5 and degree8 requires >=4. (Nonzero support automatically has degree>=7 by simple recolor.) So A-degree of b at most5 if tight residual d_R=7, at most6 if d_R=8.

## Application to the four-high K4 residual

Let D be an actual full-payment affine region containing one of exactly four original highs, so its exterior H has high triangle z1,z2,z3. All nonzero ordinary weight vertices from ANY boundary profile lie in common neighborhood C of the three highs and have current degree<=11 (EXACT_BOUNDARY_CLASS_BK). Choose any three maximal independent sets seeded by the high singleton classes. All active ordinary support survives, plus no high. R has Delta<=9, no K8 by Theorem16 (all vertices low), and support ordinary vertices now degree<=8 thanks to losing all three high neighbors. Their weights give actual I_8(R) on same total functional s. Restriction to ordinary rows preserves rank since the three high rows equal s and sum ordinary weights=8s.

Therefore for ANY nonzero-total boundary space of rank r, ordinary active union size n_A>=11, and if r>=2 then n_A>=r+11. Each remaining high z is adjacent to *all* active vertices, both remaining highs, and k_z=d_D(z) internal vertices:

    q_z+12 >= n_A+2+k_z
    q_z >= n_A+k_z−10.

In particular every remaining high actually has current degree>=13 (stronger than earlier effective-high rank condition), and q_z>=k_z+1. If rank>=2 then q_z>=k_z+r+1. This supplies a concrete **boundary-rank versus high-degree margin** stopping condition for arbitrary connected-region growth. If some remaining high has smaller degree budget, the original G colors.

For each scalar profile, opposite-sign compensation test can yield n_A>=12 even at rank1. Also apex move (1) proves for ANY J of <=9 ordinary support vertices, an independent subset of A−J has weight s. In particular if s<0, sum of remaining negative magnitudes >=|s|; choose J consisting of nine largest negative weights. If s>0 same with positive weights. This gives LP/weighted charge bounds beyond just count.

In the zero-profile parity growth of BATCH_AFFINE_GATEWAY_GROWTH, retain p_E from clean wheel rim l=4..10, center+1 and even rim−1. Its fixed total s=1−l/2 <=−1. Every ordinary positive weight is at most +1 since only original center positive and new weights zero. Thus the exceptional opposite-sign -2s vertex is impossible and n_A>=12. Combine earlier even-rim incidence n_A>=2l−4 and each high k_z>=l/2 (l/2−1 even contacts plus one absorbed high neighbor):

    q_z >= max(12,2l−4)+l/2−10.
    rim l:       4   6   8   10
    q_z at least 4   5   6   11 (EACH remaining high).

No restriction on length/geometry of zero-profile growth. This improves l4 and l6 sharply over prior simple incidence bound. If a suitable grown region hits one high and any remaining high fails this budget, contradiction.

## Limitations / next target

This rules out a nonzero-total affine region with *too few active boundary neighbors* of the remaining high triangle, independently of |G|. Need still force a full region with nonzero total to absorb one high or lower two effective high degrees. It does not claim arbitrary low K8-free Delta9 graphs have no I8 invariants; large support may survive. Look for an extension of move (2) using multi-apex constraints and profile rank, or for a global source-charge argument forcing one triangle high to have fewer than the required number of active low neighbors. No universal upper-bound improvement yet.
