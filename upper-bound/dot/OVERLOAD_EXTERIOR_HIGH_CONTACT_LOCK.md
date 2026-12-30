# Overload exterior neighbors are themselves tightly supplied: arbitrary-H split with singleton labels

30 Dec 2026, 12:08 UTC. Genuine all-order consequence of lex q-first/Phi optimum (LEXICOGRAPHIC_ONE_DEFECT_REACHABILITY). Applicable to ANY original high graph with fixed high precolor from actual one-deletion coloring; choose one large palette A size r=11−p and p>=2 singleton palettes. q=1 concentrated in singleton; A list-colorable (including fixed high labels). Low overload u in A has original d12, d_A=r+1, exactly ONE neighbor in each singleton, and is anticomplete all critical deletion positions (in particular sole singleton defect endpoint).

Let z be an ORIGINAL LOW singleton neighbor of u, in singleton label c. Then:

1. z has no same-label neighbor (it is not critical, singleton cap1; otherwise endpoint of sole bad edge or blocked singleton). Thus its singleton part is proper at z.
2. z must see EVERY OTHER singleton label at least once. Otherwise switch z to absent singleton label d, zero Phi since both source and dest degree0 at z, q stays1 (cannot create defect or remove existing, actual proper recolor). This leaves u with NO neighbor of c because z was its unique c-neighbor. Moving u from A to c then costs Phi−2 (own excess+1 to dest−1), creates no defect, A remains colorable by restriction, contradict lex minimum. Hence singleton exposure at z >=p−1.
3. **d_A(z)>=r+1.** If d_A(z)<=r, swap u into c and z into A. u no longer sees its unique c-neighbor z, so is proper there. Color A−u as before; z has at most r−1 A-neighbors after u removed, so give missing label, even with fixed high vertices. Old defect unchanged because neither moved vertex critical. Potential change = (−1) + (d_A(z)−r+1) −2 = d_A(z)−r−2 <=−2 for swapping adjacent vertices. Contradiction.

Together, since d_G(z)<=12, d_A(z) ∈ {r+1,r+2}. For original d11, must r+1 and exactly one of each other singleton label. For d12, either r+1 with one repeated other singleton label or r+2 with exactly one of each other label. In particular outside A pure low neighbors of every overload are themselves tightly A-supported, not arbitrary exterior high-degree vertices.

## H4 high-free7 specialization
For S=A size7 and four singleton high labels, every exterior low z of overload has d_S(z)=8 or9 and d_(G−S)(z)=3 or4, sees each of other 3 singleton colors. For d_S8, any 7coloring of S−u+z would allow swap and reduce Phi by1, impossible. Thus S−u+z not7colorable; if no further overload neighbor z survives, this new board graph has maxdegree<=8 (z degree7 after u removed; ordinary sat neighbors can gain one). For d_S9, swap potential change0; if S−u+z 7colorable, another lex optimum preserving same sole defect, and z becomes overload (d_S'=8). This is an additional zero-cost exchange direction not necessarily moving current defect.

Note unlike degree8 COMMON candidates, z's d_S>=8 derived without needing z to be deletion candidate or R degree3; its outside degree may be4. The proof uses ACTUAL available colors and greedy insertion, not optimizing nonexistent pure-Phi caps. High singleton neighbors fixed are exempt.

## Use / open gap
Overload clusters carry at least one exterior rainbow palette, and their original low exterior neighbors all have many A contacts and constrained actual singleton-component degrees. This can strengthen density/geometry when such active vertices are chosen as a region (especially if their A contacts lie in one critical board), or allow zero-cost overload migration to reduce old-overload adjacency. No guarantee d_S9 swap colors or d_S8 witness excludes. For arbitrary H large palette may contain fixed high vertices, still the exact swap lemma holds because greedy insertion counts all A neighbors. No bound lowered.
