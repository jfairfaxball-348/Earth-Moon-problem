# Universal root-colouring palette residual supports, deterministic tight propagation, and high-carrier reachability

1 January 2027, 07:43 UK. **Upper bound remains 12.** Shift from requiring an all-tight separator to actual root colourings at arbitrary size. The critical-core and duplicate-digraph statements below are unconditional; the surviving-high chromatic requirement uses the repository's ordinary BK Delta9 premise and biplanar no-K9. No order search.

## 1. Every palette deletion simultaneously gives an actual critical support

Let G be an arbitrary globally vertex-minimal edge-maximal biplanar non11-colourable graph, root x of original degree11, and f ANY proper 11-colouring of G-x. (General first parts work k instead of 11, with x of degree k.) Every label is represented exactly once on N(x), or x could be coloured. Let T be ANY subset of the 11 labels, s=|T|<=10, k'=11-s, and m_i(v) the number of neighbours of v with colour i in the original f, counting only coloured neighbours.

For each i in T, take the original colour class A_i, and extend it to a maximal independent set I_i successively, excluding all the original classes A_j for remaining j in T. Already chosen I_i are removed. This is possible since all A_i independent, and each reserved original class remains intact until its step. x is never chosen (its neighbour in A_i already in I_i). Every surviving vertex after all these removals has a neighbour in EACH I_i by maximality inside the allowed vertex set (a final survivor was never excluded as reserved). Moreover all its original A_i neighbours are in I_i. Thus, for every surviving v, its residual degree is at most

    b_T(v)=d_G(v)-sum_{i in T} max(1,m_i(v))
          =d_G(v)-s-sum_{i in T}(m_i(v)-1)_+.

Write Q_T=G-union I_i. It is not k'-colourable, otherwise restore the s independent sets in their s distinct labels and colour G with 11. But f restricted to Q_T-x is a proper k'-colouring since every original class in T was removed. Hence χ(Q_T)=k'+1, and EVERY induced vertex-critical core K_T of Q_T contains x. Also every vertex of K_T is originally unselected (not having f-label in T), with b_T(v)>=k'. This reasoning holds for EVERY choice of extensions and EVERY critical core, simultaneously for all T of the SAME actual f. It does not require independent maxima to preserve any coloured vertices except the reserved classes and the root.

## 2. Deterministic tight support propagation

For the fixed actual f and T, define the original preselected degree p_T(v)=d_G(v)-sum_{i in T}m_i(v). It is the degree after merely removing the original selected colour classes. The root has p_T(x)=b_T(x)=k'. Build a deterministic forced set starting from x. Whenever a forced vertex v has p_T(v)=k', force ALL its neighbours not in the original selected classes: otherwise it has degree <k' in any critical core K_T. At every forced vertex require b_T(v)>=k', so if a forced vertex has p_T(v)=k' but misses a selected label, the upper bound b_T(v)<k' already contradicts minimality. Those reached with p_T=k' therefore have b_T=k' and exact degree k' in EVERY K_T.

Consequences for arbitrary f/T:
* the procedure CANNOT ever reach a vertex with b_T<k';
* the entire induced graph of reached p_T-tight vertices is a Gallai forest (their degree in any K_T is exactly k');
* each connected subset of these vertices is nonseparating in EVERY K_T by the earlier GLOBAL_TIGHT_GALLAI_NONSEPARATION theorem (for k'=1 the critical core is simply K2).
All forced vertices and all edges incident to forced p_T-tight vertices, except the original selected contacts, retained in EVERY actual core. No actual colour extension beyond f needed to calculate the forcing closure. If only p_T is tight and b_T is smaller, it is precisely the missing-label contradiction, not a valid continuation.

## 3. Every induced P3 in the root link must have a duplicate-colour conflict

Use the SAME f at x. Index its eleven neighbours y by their distinct colours f(y). For each y, f with vacancy moved from x to y is a valid proper G-y colouring: put f(y) at x, since singleton at x. Thus y's originally coloured neighbours other than x see ALL ten labels except f(y), because in the G-y state the label f(y) now occurs at x and every label must occur. Set

    D_y={i: m_i(y)>=2},
    |D_y|<=d_G(y)-11.

The total repeat excess among these ten labels is exactly d_G(y)-11. In particular D_y empty for original degree11 neighbour, a singleton for d12, and size at most q_y+1 for high y (q_y=d_G(y)-12).

For any T not containing f(y), y is forced into K_T by x; it is p_T-tight iff sum selected repeat excess is the full repeat excess, i.e. D_y subset T. Therefore for EVERY T the induced graph on
    x union { y in N(x): f(y) not in T, D_y subset T }
is a Gallai graph with universal vertex x. The induced neighbour graph must be a disjoint union of cliques: any induced P3 on its vertices together with x is an induced diamond, a 2-connected nonclique nonodd-cycle forbidden in a Gallai forest.

Equivalently put a directed conflict arc y→z between distinct root-neighbours iff f(z) in D_y (the two vertices need NOT themselves be adjacent). The outdegree of y is <=d_G(y)-11. For any subset J of N(x) containing no conflict arcs internally, choose T containing the union of D_y over y in J and excluding their own labels; this is possible exactly because no conflict arcs and no own-label repetition. Then y in J are all forced tight. Thus

    **in EVERY actual G-x colouring, every conflict-independent subset J
    induces a disjoint union of cliques in G[N(x)].**
    In particular EVERY induced P3 in G[N(x)] contains a conflict arc.

This is a same-state constraint across the entire arbitrary root link, including original high neighbours if their duplicate labels are captured by a selected set, rather than assuming each has degree at most 12. For example, on a chordless original page rim cycle of length r>=4 (induced in G[N(x)]), the r consecutive triples are induced P3 (for r=4, an adjacent pair occurs in two and an opposite pair also in two; for r>=5 an adjacent pair in two, distance-two in one). Each pair-conflict covers at most two such triples, so at least ceil(r/2) distinct conflicted pairs on that rim, paid by the actual repeat digraph. This alone does not convert into original high excess; d12 vertices may pay.

## 4. Actual root-connected surviving-high carrier for every small selected palette

For s<=3 define E_T as the deterministic induced graph of unselected vertices with b_T>=k' (including x). Let R_T be its connected component containing x. The actual critical core K_T lies in R_T for EVERY independent-set extension. Let

    H_T={ v in R_T : b_T(v)>=13-s }.

These are original high vertices, i.e. the ones with
    sum_{i in T}(m_i(v)-1)_+ <= q_v-1
and unselected colour, lying in the root-connected eligible graph. They are the only possible vertices of K_T with degree >=13-s.

Conditional on ordinary BK for Δ9 and original biplanar no-K9:
    **χ(G[H_T]) >= 4-s, for EVERY T of size s<=3 and EVERY f at x.**

Proof: if H_T is (3-s)-colourable (0 means empty), the actually high vertices of K_T are too. Remove 3-s successive maximal independent sets containing their respective high colour classes (again preserve future prescribed classes; every final survivor loses a neighbour per set). All remaining vertices had degree <=12-s in K_T and now <=9. BK9, plus Brooks if max<=8 and no-K9, colours the residue with <=8 colours, so K_T colours with <=11-s, contradiction. Thus s=3 requires an actual surviving high reachable from x by paths wholly in R_T; s=2 requires an actual candidate high-high edge there; s=1 requires a nonbipartite candidate high graph; s=0 requires non-3-colourable high graph. Counts and paths use the same actual f for ALL label subsets, though the residual cores can differ. Paths in R_T are ordinary paths of eligible original vertices, not claimed compatible singleton vacancy paths.

In particular any set of <=3 prescribed ORIGINAL high vertices can be removed simultaneously by taking their f-labels and padding to three; one still has a reachable surviving high, using vertices avoiding all selected labels and excluding all vertices failing b_T>=8. This is a label-resilient high-reaching constraint with repeated-colour loss, not merely a vertex path in the full graph. Every actual residual high core is connected to x and even remains connected after removal of any connected forced tight subset.

The all-T necessity also implies genuine single-state palette cover inequalities: for s=3, the sets of triples for which a given h lies in H_T MUST cover all 165 triples; for s=2, sets of pairs for which both ends of a given original HH edge lie in H_T MUST cover all 55 pairs. For s=1 all 11 candidate graphs contain odd cycles. Coverage can be taken with the deterministic root eligibility restriction, which is stronger than simply counting high vertices surviving somewhere. No sum across deletion states or roots is asserted.

## 5. Exact next all-order obligation

For a counterexample every f and T must withstand the deterministic forced closure, the duplicate-conflict cluster obstruction, and (conditional BK) the root-reachable high chromatic carrier. This gives a concrete directed attack on unavoidability that avoids needing first to find a small separator. Need show that for SOME actual degree11-root f and palette T, either its all-core forced tight region is not Gallai, a forced vertex has inadequate degree, or the root-reachable candidate high graph is too low-chromatic. The Euler surplus L-Q>=24 has not yet yielded that quantifier; multiple roots can reuse the same high candidate in different f or T, and even low12 vertices can pay conflict arcs. No universal contradiction yet. Upper bound remains 12.
