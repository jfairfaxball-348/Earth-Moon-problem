# Harmonic-weight maximal independent classes: arbitrary-high critical residual reduction

30 Dec 2026, 06:59 UTC. Short unconditional all-order observation from WEIGHTED_DEFECT_DEGREE11's positive harmonic weights L_G(v)<6. Related to prior maximal independent set/BK reduction, but does NOT require high graph 3- or 4-colorable. Not enough to lower the bound by itself; offers a different universal residual target.

Let positive weights c_v on arbitrary biplanar G satisfy

    L_G(v)=sum_(u~v) c_u/(c_u+c_v)<6.

Existence follows from the strict hereditary average degree bound and the convex construction in CANONICAL_WEIGHT_SOURCES (or previous weighted one-defect work). For an integer r≥1, select S_1,...,S_r successively as MAXIMUM TOTAL c-WEIGHT independent sets of the graph remaining after earlier sets. Not merely maximum cardinality or maximal. Put R=G−union S_i. Then

    L_R(v)<6−r/2 for EVERY v∈R,
    mad(R)<12−r.                                     (HM)

Proof: for each v∈R and each j, replacing N(v)∩S_j by v is an independent set in the graph available when S_j selected. Maximal weight implies sum_(u∈N(v)∩S_j)c_u≥c_v. For nonnegative numbers t_u=c_u,

    sum t_u/(t_u+c_v) >= (sum t_u)/(sum t_u+c_v) >= 1/2.

(First inequality follows termwise since each t_u<=sum t_u.) Sum across disjoint classes gives harmonic load removed at least r/2, then L_R bound. For any induced Q⊆R, sum internal loads equals e(Q), hence mad bound. No bound on order/max degree/original high chromatic graph. Also R is (11−r)-degenerate: in any nonempty induced Q, minimum-weight v has L_Q(v)>=d_Q(v)/2 and strict (HM), so d_Q(v)<=11−r. This yields (12−r)-colorability of R and the already-known total12, NOT 11.

## Stronger independent-set exchange expansion

For ANY independent I⊆R, not just singletons, replace N(I)∩S_j by I, so

    sum_(u∈N(I)∩S_j) c_u >= sum_(v∈I)c_v.

This holds for every subset of I, hence a fractional capacitated matching from I demand c_v to its S_j neighbors of capacity c_u exists by weighted Hall/max-flow. This is extra structure beyond mad: each independent class of any critical core in R has a separate full weighted matching into EACH removed color class. Equality in the singleton load contribution 1/2 occurs ONLY when exactly one class neighbor, of exactly equal c-weight; multiple neighbors give strict excess. If one can force removed total load>= (r+1)/2 at each v of an induced critical residual, that residual would have mad<11−r, giving 11−r colors by degeneracy and total11. The obstacle is upgrading the weighted exchange lower bound by half a unit, or exploiting its near-extremal equality patterns.

## Residual critical cores for arbitrary high graph

If G is hypothetical 12-critical, R must have chromatic number at least 12−r (otherwise color R and the reserved classes with11 colors). Take vertex-minimal induced critical core F (then edge-critical spanning if needed); min degree≥11−r and inherited harmonic load<6−r/2. Minimum-weight vertex of every nonempty induced subgraph of F has degree<=11−r; in particular minimum weight vertex of F has EXACTLY degree11−r. Thus with r=3 obtain a 9-critical biplanar K9-free residual of mad<9; with r=4 obtain an 8-critical biplanar residual of mad<8, regardless of original H chromatic number. Unlike original H4-based reduction, this does NOT guarantee maximum degree<=8 or all vertices original low, so does not solve the unknown max-degree8 F. It supplies a different critical-density/exchange target. With r=1 or2, 11/10-critical residuals have clique number<=8 and mad<11/<10 respectively.

Kelly–Postle, [On the density of critical graphs with no large cliques](https://arxiv.org/abs/1911.02661), obtains an improved asymptotic critical density theorem under much larger k and clique gap; its stated hypotheses do not settle these small k=8,9,10,11 residuals. Known Kostochka–Yancey bound alone is still below k. No claim new independent set method alone resolves residual, and no bounded enumeration suggested.

Potential next: combine exchange Hall plus canonical harmonic sources with a degree-(11−r) critical core, apply exact class/low-root structure and geometry around minimal-weight edge. Need actual all-order contradiction from at least one residual, not assume mad<k and no K_k imply (k−1)-colorable (false generally via critical constructions).

## Literature context

Grzesik, Kopfová, Kucheriya, Li and Prorok [Proof of the mad conjecture and its coloring applications, arXiv:2610.04645v1](https://arxiv.org/html/2610.04645v1) Lemma 5 gives exactly the harmonic weights used here (via Bradley–Terry fit to a fractional edge orientation); their weighted partition potential proves mad partitionability for arbitrary positive thresholds with strict total bound. This is the primary underlying literature, not a novel harmonic existence claim. The maximum-independent-class exchange observation above adds explicit weighted Hall dominance for the selected stable classes, but the residual mad split alone is covered by their much more general result. Their clustered/defective color applications do not directly give an 11-coloring of biplanar graphs.
