# Exact prescribed harmonic loads by a matroid rank argument

30 Dec 2026 ~13:19 UTC. Strengthens PRESCRIBED_HARMONIC_SLACK_ROUTING_MATROID. Any set of <=23 **arbitrary original vertices**, not only roots/highs, can be simultaneously forced to normalized harmonic load EXACTLY 11/2, with load<=6 everywhere and all other positive slack on roots. This yields strict rank-coloring surplus at each marked degree>=12 vertex. It is a genuine arbitrary-order targeted weight construction, not a proof of activation/colorability.

Use f(X)=12|X|−2e(X), D=f(V)=24+2b, root-only canonical sigma^0∈[0,1] supported R0, total D and strict proper inequalities sigma^0(X)<f(X). Matroid independence A on ground E0=R0∪T (T prescribed marked vertices) as before: |A∩X|<=f(X) for all X⊆V. Matroid rank D, direct augmentation proved in prior file. Any |T|<=23 is feasible and STRICT for every proper NONEMPTY X: f(X)>=24 for |X|>=3, singleton/pair much larger than possible |T∩X|. General result holds for any feasible T satisfying those strict inequalities, even >23.

## 1. Exact saturation of T AND strict proper cuts

We prove existence of fractional sigma∈[0,1] on E0, sum D, with sigma_v=1 EXACTLY for each v∈T and sigma(X)<f(X) for every nonempty proper X. Cannot just mix one base with canonical (that would reduce marked sigma below1).

First rank formula for any ground subset Y:

    rank(Y) = min_{Z⊆V} [ f(Z) + |Y\Z| ].

Upper obvious. Take maximal independent A⊆Y; union of tight sets blocking each y∈Y\A is tight Z containing Y\A, so |A|=f(Z)+|Y\Z| (if no blocked elements use empty Z). Thus equality.

For a fixed proper nonempty X, let Y=(E0\X)∪T. We seek a base containing T but NOT tight on X. Sufficient that

    rank(Y) >= D−f(X)+1+|T∩X|.                    (R)

Indeed extend T to maximal independent subset of Y (rank(Y), matroid augmentation), then to full base. Already at least D−f(X)+1 elements outside X (Y's only X members belong T), hence final base has <=f(X)−1 inside.

Prove (R) termwise in rank formula. For each Z⊆V,

    f(Z)+|Y\Z|
      = f(Z)+|E0\(X∪Z)|+|T∩X|−|T∩X∩Z|.

By submodularity f(Z)+f(X)>=f(X∪Z)+f(X∩Z). Canonical feasible sigma^0 gives

    f(X∪Z)+|E0\(X∪Z)| >= D.

If X∩Z nonempty, T's STRICT proper inequalities give f(X∩Z)>=|T∩X∩Z|+1 (integer; X proper). Combining produces bound (R) for this Z. If X∩Z empty:
- if X∪Z proper, canonical STRICT inequality makes displayed sum >D and integer hence >=D+1;
- if X∪Z=V, disjoint nonempty X,Z, G connected so f(X)+f(Z)−f(V)=2e(X,Z)>=2, furnishing strictness.
In either case same bound. Thus for every proper X a base A_X containing T and slack on X exists. Average their indicator vectors over all proper nonempty X (finite, no computational enumeration required for proof). Average sigma satisfies every stated property, since each cut slack at its own base and feasible at all others, and each base contains T. Can instead average a finite smaller covering collection if desired. This is a pure existence argument at arbitrary order.

## 2. Exact harmonic load and strict uphill routing

Use l_v=6−sigma_v/2 and convex realization from PRESCRIBED_HARMONIC_SLACK_ROUTING_MATROID. Strict inequalities ensure finite positive c exists. Every marked v∈T has L(v)=5.5 exactly; all unmarked nonroots have L(v)=6, other roots L in [5.5,6]. Currents divergence 12−d−sigma. Root source arcs supplies1−sigma; marked roots supply0. Marked degree12 vertices become exact sinks of demand1; marked high h demand q_h+1, other highs q_h. This fractional uphill flow converts to integral via unit edge arcs, source root cap1 (marked roots cap0), sink EXACT demands, lower-bound circulation integrality. No rounding objective needed when T strict. Thus any <=23 distinct vertices may be prescribed as extra sinks (if degree>=12) or unused root sources, with edge-disjoint strictly uphill paths, all other high excess demands supplied.

At original degree>=12 marked vertex the degree of the higher-or-equal weight neighborhood is <=10: 11 such neighbors would contribute >=5.5, and at least one remaining neighbor contributes positive, contradiction (if total degree>=12). At marked root11, having all11 nonlower neighbors means they ALL have exactly the same weight as root (11 fractions>=.5 sum5.5). In particular any strict-weight neighbor then guarantees at most10 nonlower neighbors, unless some are lower already.

## 3. Rank-coloring implication (and important caveat)

A marked degree>=12 vertex has one unit of actual upper-order slack. In a rank-dominated seed construction with s labels, chosen nonlower blockers consume s, so a residual marked v has at most10−s nonlower neighbors, i.e. GREEDY surplus for remaining 11−s labels. In a same-weight tier list-coloring step (higher tiers colored), if a connected tier component contains marked degree>=12 v, its lists have degree+1 at v provided all members have at most11 original nonlower neighbors. If every other vertex in component has degree-sized lists, this pays whole component.

Caveat: exact prescribed loads allow unmarked degree12 vertices with L=6 and ALL 12 neighbors equal weight (ties), in which case their nonlower count12, not11. We cannot ignore those plateau interiors. Everywhere else at most11 nonlower (if d>12 with 12 nonlower plus leftover positive impossible; if d12 and 12 nonlower, all equal as stated). To regain strict L<6 universally, mix a little uniform strictly feasible load slack into sigma, but then marked L slightly >5.5; may no longer upper-order surplus without using discrete weight gaps. Need handle plateau interiors or choose targeted strict additional slack >1 below.

## 4. A possible strict-mark improvement

If T contains degree>=12 targets only and |T|<=23, one could seek exact sigma_v>1 at them, leaving total deficit feasible while other loads strictly <6; would force upper≤10 even without leftover-neighbor argument. The integral matroid box1 proof only supplies sigma_v=1; extending to fractional >1 requires rechecking capacity constraints/canonical distribution and tight bases. Strict proper cuts at sigma already give an OPEN neighborhood in the affine sum-D space, so for finite G with slack on a root outside T, one may increase all targets by sufficiently small epsilon, decrease positive unmarked slack while keeping nonnegative; add tiny positive slack on every other vertex similarly. Then indeed L<6 all v and L<5.5 on T. Need ensure SOME positive slack outside T: total D>=24, |T|<=23, hence >=1 outside T. We can distribute small amounts from positive outside coordinates to all zero coordinates and increment marked coordinates, preserving positivity and all strict cut inequalities (finite min margin). No need keep root/extra integer flow interpretation for this modified weight choice. It proves **strict harmonic weights with load <5.5 on ANY <=23 marked vertices**, whether roots, highs, or degree12, and load<6 elsewhere. Then all marked vertices have <=10 nonlower, no plateau caveat. This is useful to target any fixed local set of up to23 vertices for rank-order coloring/weighted potential. Not proof that a finite marked set hits all obstructions after reoptimizing; avoid claiming that.

Universal bound remains12. Main all-size next: leverage ability to make every vertex of a bounded critical palette witness strict rank-surplus, and see whether varying targeted weights can eliminate obstructions globally (new witness may move; need real monotone invariant).
