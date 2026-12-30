# Two-cycle cone transfer matrix at a high-free harmonic plateau vertex

30 Dec 2026. Exact local arbitrary-length AT law, aimed at the closed degree12 plateau of EXACT_HARMONIC_PLATEAU_MOBILITY. No generic graph-order exclusion. A sufficient condition for an actual high-free vertex of original degree11/12 with clean disjoint links to be reducible.

Let y original degree d=11 or12, ALL neighbors original low11/12. Suppose its two completed layer links have disjoint spoke sets and induce exactly two disjoint chordless cycles (no cross edges) on N(y), lengths l1+l2=d. This is a genuine special case, not claimed unavoidable. Set D=N[y]. Given 11-coloring exterior, y list all11 (AT cap10); rim vertex v of original degree12 has in-D degree3, list size>=2 cap1; original degree11 rim root cap2. Orient cycle edges cyclically, spoke factors (Y−X_i). For a cycle C_l put P_C=prod(X_i−X_(i+1)). 

## 1. Exact 2 by 2 matrix for arbitrary marked/zero rim positions

Choose rim exponents alpha_i=1+delta_i, with delta_i in {-1,0,1}; delta_i=1 allowed only at original-degree11 rim root. Let t=sum delta_i>=0. For a single cycle, coefficient of e_t(X)P_C at X^alpha is

    tr(prod_i M_(delta_i)), with
    M_0 = [[1,-1],[0,-1]],
    M_1 = [[1,0],[1,-1]],
    M_-1= [[0,-1],[0,0]].

Proof: cycle factor second-term choices x_i∈{0,1} give exponent 1+x_(i-1)−x_i and sign (-1)^sum x_i. An elementary-symmetric chosen spoke indicator q_i must be delta_i+x_i−x_(i-1)∈{0,1}; total q=t automatically. Weight transition from x_prev to x_i by (-1)^x_i if condition satisfied, zero otherwise. Summing cyclic states is exact trace formula. For double cone choose center alpha_y=d−(t1+t2), require 0<=alpha_y<=10. Since cycle factors independent and spoke choices count t_i forced by each cycle exponent sum, full coefficient is (-1)^(t1+t2) times PRODUCT of two traces. Nonzero proves list extension in any proper exterior coloring. No length ban.

## 2. No zeros on even rims; odd rims need at least one zero

M0,M1 both involutions, R=M0 M1 has trace1, det1 and order6, R^3=-I. Hence an EVEN-length product of M0/M1 is a power of R with trace in {2,1,-1,-2}, never0. An ODD-length product is a reflection, trace0. Thus on even cycle, place any number of +1 marks on roots and no zero-exponents, coefficient nonzero; on odd cycle, this no-zero scheme always cancels, independent of positions.

One +1 mark a and one distinct −1 position z (odd cycle length>=3) gives t=0 and cycle coefficient [1+e_a−e_z]P_C equal ±1. This can also be seen from matrix product. Two NONADJACENT +1 root marks a,b and one zero z chosen in interior of their odd-length arc gives t=1 and nonzero. To see: cyclically start at M_-1. Remaining word is M0^k1 M1 M0^k2 M1 M0^k3 with k2 odd (a-to-b arc avoiding zero has even edge length), k1+k3 odd. Cancel even exponents. Product becomes R^2 or R^(-2), whose lower-left off-diagonal entry is ±1. Trace with M_-1 is negative lower-left entry, nonzero. Choosing z exists because nonadjacent marks' odd arc has length>=3 and nonempty interior. Adjacent-pair case not claimed in this scheme.

## 3. All-order local occurrence exclusions

* Degree12 y with two EVEN disjoint clean cycles: if at least TWO degree11 root neighbors anywhere, choose two +1 rim marks, no zeros. t1+t2=2 center cap10, both even trace nonzero. Thus in hypothetical G such high-free clean even/even hub has at most ONE original degree11 neighbor.
* Degree12 y with both ODD disjoint clean cycles: if EACH rim contains two nonadjacent degree11 roots, on EACH use two +1 marks and one zero as §2, t1=t2=1 center10. Contradiction.
* Degree11 y with disjoint clean cycles has one odd, one even. If EACH contains at least one degree11 root, use odd one +1 and one zero (t=0), even one +1 (t=1), center10. Contradiction. Alternatively if odd rim has two nonadjacent root neighbors, mark both and zero on odd arc, t=1; even rim untouched gives trace ±2. Thus that odd rim cannot have two nonadjacent root neighbors. This local mechanism is relevant to an interior plateau root y (all neighbors in M, thus all ordinary low).
* No assertion about chorded links or shared spokes; their true polynomial has additional factors/duplicate rim positions. Also if root count too small, sum exponent budget may preclude this particular coefficient scheme; not an actual non-list-colorability claim.

The exact plateau forces all neighbors of every minimum degree12 vertex to be original low, so high obstacle removed at all such centers. These exclusions charge its clean two-page link geometry to placement of boundary/root sources. For example if an edge-disjoint degree12 min plateau vertex has disjoint even induced links it cannot meet more than one degree11 root. Still must prove some forbidden root-incidence/link pattern occurs or extend through unrestricted plateau.


## 3a. One cross edge between two EVEN rims and just ONE root already pays

Suppose y original degree12, two disjoint even layer links, all low, and their induced graph exactly two even cycles plus ONE cross edge ab (a on cycle A, b on cycle B), no other chord/cross. Let x be ANY original degree11 rim root; it may be a or b. Spoke cap center10, rim caps all1 plus one each at a,b from the cross edge, plus one at x from its degree11. Choose exactly these full caps: alpha_rim=1+e_a+e_b+e_x, alpha_y=10. Degree sum equals edge count. Coefficient is (up to orientation sign) the DIFFERENCE of the e_2 rim coefficients at targets 1+e_b+e_x and 1+e_a+e_x (from multiplying P_cycles by X_a−X_b).

Assume x on A by symmetry. First target has one +1 on EACH even cycle, trace1 each, product1. Second has two +1 marks on A and none on B, product 2 times trace on A. Two distinct marks on an even cycle give trace2 if odd cyclic distance, −1 if even distance: reduce the M0/M1 involution word; intervening unmarked gaps both even or odd respectively. If x=a they coalesce to delta_a=2, transition matrix M2=[[0,0],[1,0]] (q=delta+x_new−x_old forces old1,new0), all other M0; odd number M0 gives trace −1 as well. Thus second product is 4 or −2, and difference 1−4=−3 or1−(−2)=3, ALWAYS nonzero. Same result x on B with overall sign possibly reversed. So **a high-free degree12 hub with two even clean links and exactly ONE cross edge is reducible if it has even a SINGLE degree11 neighbor.** This includes the minimum harmonic plateau defect mate adjacent to a root.

For a single chord within an even rim (rather than cross edge), analogous calculation gives nonzero if root x is on that same rim and chord endpoints opposite bipartition parity (root may coincide endpoint, delta2 as above). If x on other rim, both terms identical; if endpoints same parity, difference zero. These are explicit coefficient statements for this single-edge augmentation only. Do NOT assume monotonicity on adding arbitrary further chords (degree-choosable even cycle can become non-degree-choosable clique). 

## 4. Verification and prior art

Independent literal cycle term-choice audit in [verify_plateau_double_wheel.js](verify_plateau_double_wheel.js), [plateau_double_wheel_audit.json](plateau_double_wheel_audit.json) checks 8,814 exact traces/coefficients including all binary mark patterns length3..12 (5,456 even, 2,728 odd), 250 single-root/zero pairs on odd length and 380 nonadjacent root-pair/odd-arc-zero placements; all agreed. This validates closed-form uniform identities, not arbitrary-biplanar graph occurrence. Prior repo signed even-cycle moments and even wheel overlap use related polynomial expansions; public [Paper 28](https://rstation.ai/problems/earth_moon/papers/28/v5) and [Paper 96](https://rstation.ai/problems/earth_moon/papers/96) investigate two-fan list coloring, which is a distinct patch family. Do not claim priority over them without a full comparison.

Universal bound remains12.
