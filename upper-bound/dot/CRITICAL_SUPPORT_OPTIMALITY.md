# Critical-support optimality for four-set residual exchanges

29 Dec 2026, 19:39 UTC. All-order restricted structural improvement of OPTIMAL_RESIDUAL_RETURN_TRICHOTOMY and RESIDUAL_FIRST_RETURN_CUT. Main Lemma20 is used verbatim, no new external conjecture. **Removes the assumption that R−F is 7-colourable for the first exchange to necessarily produce a new member through the incoming vertex.** Does not solve general overlaps or the universal bound.

Let R range over optimal residuals (four independent colour classes containing H; minimize e(R), then |R| as in main). For each such residual define W(R) as the union of vertex sets of ALL its induced vertex-8-critical members, and E*(R) as the union of their edge sets (not E(G[W]); in particular a bridge between two members is not counted unless it lies in an induced critical member). Because G is finite, choose among optimum residuals one minimizing the lexicographic pair (|W|,|E*|). Both are nonempty since χ(R)≥8, Δ(R)≤8.

## Forced new member for every exchange out of critical support

If v∈W and u is a low unique neighbour in some I_j with d_R(u)=d_R(v)+1, then R'=R−v+u remains optimum by Lemma20(b). EVERY induced critical member of R' not containing u was already a member of R and does not contain v, because whether an induced subgraph is 8-critical depends only on its own edges. If R' had no member containing u, W(R')⊆W(R)−v, contradicting minimal |W|. Thus **u belongs to some new induced critical member of R'**. This conclusion is simultaneous for every such available exchange, even if R−v contains arbitrarily many other critical members or v belongs to multiple members.

In particular EVERY intrinsic-degree8 vertex of any member F can exchange with EVERY low neighbour in Y and necessarily enter a new member. Existing first-return inequality then applies to that F' if it intersects F−v:
   7 ≤ #slack-F vertices in shared part + #shared vertices adjacent to u.
We no longer require R−v 7-colourable to infer a new member exists. If aggregate critical support changes after a move, it can grow; persistence of this argument through arbitrarily many moves requires preserving the extra lex optimum and is not automatic.

## Isolated member: extended return/escape trichotomy

Assume F is an induced critical member which is a connected component of a lex-optimum R defined above. Unlike previous return note, other components of R may be 8-chromatic. Any new member F' containing u either misses F−v (escape) or intersects it (return). In the latter case cut≥7 and all old edges from F to outside absent, so k=d_F(u)≥8 (same derivation as prior note). On escape, d_F(u)−1≤d_R(v)−7 (u needs seven neighbours within F' outside F−v). For F-degree8 this means k≤2; for F-degree7 exchangeable v means k=1. Therefore an escape and return cannot coexist in the same exchange. At least one new member exists by support optimality, so this is an exhaustive dichotomy.

If all new members return, 2-connectivity shows each lies completely in F−v+u: any residual vertex beyond F−v∪{u} would make u a cut vertex in F', as F was a component. Every old member except F persists (F itself vertex-critical and its proper subsets 7-colourable; no member crosses components). Thus W(R') outside F−v+u equals old W outside F, and inside is a subset of F−v+u. Minimal |W| forces equality. Similarly E*(R') lies in old E* outside F together with E(G[F−v+u]); no new edge to an old outside member is an edge of a new member, even if its endpoints both lie in W(R'). Hence
   |E*(R')|≤|E*(R)|−d_F(v)+(k−1).
Minimal |E*| among minimum-support residuals requires k≥d_F(v)+1. For degree8 this forces k9, for degree7 k8. Moreover all the new induced edges in F−v+u must belong to E*(R') and both optimizing quantities stay equal. Thus the return is a **full-contact replacement** even without assuming F globally smallest or R−F 7-colourable. The precise original limitation remains: F−v+u might have several smaller members rather than itself be critical.

If additionally |F| is minimum among all induced critical members in ALL residuals satisfying the minimal (|W|,|E*|) pair, then every new member has ≥|F| vertices and is contained in F−v+u (size |F|), forcing F'=F−v+u itself vertex-critical. It remains an isolated component because k=d_R(u) at every full return. This extra minimum-size hypothesis then persists throughout returns, so degree8 moves along an attached Θ keep all outside residual components fixed; no need that they are 7-colourable. With local mandatory boundary e(Θ∪Z,R−F)≥|F|−q−1 and no escape along any reachable Θ, the same previous conclusion holds: some nonexchangeable d_R9 low Z row unique at intrinsic F7 must meet outside R. All conditional assumptions stated explicitly.

## General support-growth accounting

For arbitrary F (not necessarily component), if v∈W is exchanged, let L=W(R)\W(R') and A=W(R')\W(R). Then v∈L, u∈A, and |A|≥|L|. If one can bound the new support outside the old union to just u (e.g. using structural cut constraints), support optimum immediately forces L={v}, so every other old critical-support vertex persists through the exchange; edge-support optimum likewise constrains lost edges. This provides a finite potential for persistence arguments, rather than an unsupported assertion that every exchange from *any* optimum residual necessarily meets a new member. It remains to prove such a bound or exploit unavoidable support growth in the general case.

Universal 9≤χ₂≤12 unchanged.
