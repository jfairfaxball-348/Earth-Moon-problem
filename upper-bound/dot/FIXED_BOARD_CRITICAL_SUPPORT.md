# Fixed-board critical support persists through the whole low exchange tree

29 Dec 2026 19:52 UTC. **All-order improvement** of CRITICAL_SUPPORT_OPTIMALITY: an optimum R minimizing critical-support union ensures critical membership not just after one swap, but at **every vertex on a whole Lemma20(d) exchange tree**, even when intermediate residuals have larger support. Conditional on the low-K8 theorem as in main; no universal proof.

Choose optimum four-set residual R minimizing lex (|W(R)|,|E*(R)|), as in CRITICAL_SUPPORT_OPTIMALITY. Let v have d_R(v)=8 and lie in an induced vertex-8-critical F⊆R. Let T be the component of v in G[{v}∪low Y] of Lemma20(d): every vertex t∈T can replace v in R, and R_t=(R−v)+t is an optimum four-set residual, maxdegree8; the whole tree is traversable using degree8 exchanges. Set A=R−v once and for all. Crucially A does NOT change as one traverses T.

The 8-critical members of R_t not containing t are exactly the members of A, independent of t. Since v∈W(R), W(A)⊆W(R)−v, strictly smaller. If a vertex t∈T belonged to no induced 8-critical member of R_t, W(R_t)=W(A), contradicting global minimal |W(R)| among optimum residuals. Thus
   **for every t∈T, some induced 8-critical F_t of R_t contains t.**
No requirement that any intermediate R_t shares the minimizing support size! This uses the fixed board A, not iterative one-step application of support optimality. For arbitrary F, if F_t meets F−v, the same cancellation as RESIDUAL_FIRST_RETURN_CUT yields 7 ≤ #slack-F vertices in shared set + #shared vertices adjacent to t. This is valid at every t in T, not just neighbours of v (v's removal cancels on both sides).

## Full-tree contact gap in isolated F

If F is a connected component of R, let A_F=F−v, B=R−F. No edges join A_F to B, and for t∈T, d_A(t)=8 (count only the fixed A board; t=v trivial). Each induced critical member containing t either intersects A_F (return) or lies in B+t (escape). Return needs ≥7 edges from A_F∩F_t to t by edge-connectivity, hence d_{A_F}(t)≥7. Escape requires ≥7 neighbours of t in B, hence d_{A_F}(t)≤1. As these two conditions disjoint and every t lies in such a member, every t is either all-return or all-escape.

On all-return, 2-connectivity puts every new member entirely within A_F+t. Old members of R other than F are exactly those of B and persist, since F a component and critical. Minimal |W| forces W(R_t)∩(A_F+t)=A_F+t. Union of critical edges then satisfies
   |E*(R_t)|≤|E*(R)|−8+d_{A_F}(t),
so minimal |E*| forces d_{A_F}(t)=8. Consequently **every t of T has either exactly 8 neighbours in A_F and zero in B, or at most1 in A_F and at least7 in B.** In particular the former (return) has no boundary to B; a t of Θ originally adjacent v has d_F(t) either9 (full return) or ≤2 (escape), nonneighbour has either8 or≤1. No intermediate contacts. This dichotomy holds for all vertices of all original attached Θ at once, regardless of how far along the exchange paths and regardless of other 8-chromatic R components.

If F also has minimum order among all critical members of residuals minimizing (|W|,|E*|), every all-return t replaces v by an isolated vertex-critical component A_F+t of same optimum order/edges. The full-tree escape statement itself does not require this extra minimum-order premise.

## Additional escape necessary conditions
For any t∈Θ original common neighbour of intrinsic F8 in an isolated F, if t is escape, it has at least7 neighbours in B which are used by a new 8-critical member containing t. Each such outside neighbour z has d_R(z)≤7 by Lemma20(e) and tight intrinsic F8 adjacency (an exterior R8 sharing a Θ would be adjacent to F8, impossible). Since v had no edges to B and t enters R, d_{R_t}(z)=d_R(z)+1; intrinsic degree≥7 forces original d_R(z)≥6. Moreover original t is NOT unique in its Y colour at z: if it were, Lemma20(c) with v (d_R(v)=8) forces z~v, contradiction. Thus at least seven distinct outside residual neighbours of degree6/7 must have duplicated Y colours there. In particular original R7 such neighbours are ambient degree12 (not11) and t belongs to their sole duplicated colour class. Every original common Θ row attached to at least3 intrinsic F8 is necessarily return (because two further F8 neighbours lie in A_F).

These sharply restrict possible boundary edges in the local mandatory inequality e(Θ∪Z,R−F)≥|F|−q−1 from OPTIMAL_RESIDUAL_UNIQUE_NEIGHBOUR. To advance further need force contradiction in full escape configurations (or degree9 nonexchangeable F7 unique rows if no Θ escapes), and remove isolated member restriction. No universal upper-bound change.
