# First-return edge cuts in an optimal four-set residual

29 Dec 2026, 05:09 UTC. New direction inspired by Rabern–Vlessis, [A partition proof of the Borodin–Kostochka conjecture](https://arxiv.org/abs/2612.39535), especially their first-return edge-cut technique in §5. Their preprint (23 Dec 2026) reports a Lean4 verification independent of Wang; it includes links to both formalizations. We do not re-audit BK here or change the owner's working assumptions. We adapt only elementary edge-cut counting to current four-set residuals; the persistence/partner machinery of their proof does not automatically transfer.

Let Y be union of four optimally chosen independent sets of the hypothetical minimum biplanar counterexample G, containing all high vertices, and R=G−Y (maxdegree8); use Lemma20 on main. Let F be induced vertex-8-critical in R. Call a F vertex slack if d_F=7 and d_R=8; every such vertex necessarily has ambient degree12 (four outside-set neighbours). Every F vertex of ambient degree11 is NOT slack. F-degree8 vertices have d_R8 and exactly four exterior neighbours, one in each set.

## 1. Same-residual overlap requires seven distinct slack vertices in each member

If F1,F2 distinct induced 8-critical subgraphs of ONE R with S=V(F1) intersect V(F2) nonempty, neither contains the other by vertex-criticality. Every 8-critical graph is 7-edge-connected: if a nontrivial edge cut has <=6 edges, each shore is 7-colourable and a uniformly random palette permutation on one shore has expected <1 conflict, allowing a full 7-colouring. Hence each member's S-to-rest cut has >=7 edges.

For v∈S, since F1 and F2 induced, d_{F1 union F2}(v)=d_F1(v)+d_F2(v,F2−S)<=d_R(v). Thus the cut in F2 is bounded by sum_{v∈S}(d_R(v)−d_F1(v)), which is exactly #slack-F1 vertices in S. Therefore at least seven slack-F1 vertices in S (and similarly seven slack-F2). In particular if F1 has at most six slack vertices, it is disjoint from EVERY other member of the same R. This argument is valid at every order.

Moreover at v common in both, if one member degree8 it contains every R neighbour of v, so the other member cannot gain any exterior neighbor beyond that member. If both degree7 and d_R7, their neighborhoods coincide. If both degree7 and d_R8, they differ by at most one neighbour each.

By terminal local shape classifications (which require only union degree<=9, not actual precolouring as long as that inequality holds), if S size<=10 then only size7 K7 all degree7 in both can occur in one R. K6 requires union9, eight-shapes core union9, nine and ten impossible by list tests (ten full primary Hall count, independent replay in progress). A seven-overlap in R has both degrees7 at every shared vertex since internal6 and union<=8; each vertex has degree8 in R and one distinct exterior neighbour to each member. By at-most-one-low theorem, both members of order>=30. For an F of order<=29 in a given R, ANY other member meeting F must overlap >=11 (conditional on ten verification).

## 2. One exchange and first return inequality

Let x∈F have d_F(x)=8 and low neighbour u in one I_j. Under Lemma20(d) swapping x,u preserves the optimal R objective and R'=R−x+u again maxdegree8. Set A=F−x. For any induced 8-critical F' of R' meeting A, S=A intersect F' is nonempty proper subset of F' (A 7-colourable). Hence cut≥7. At v∈S,
    d_{F'}(v,F'−S) <= d_{R'}(v)−d_A(v)
                         <= d_R(v)−d_F(v)+1_{v~u}.
The cancellation of x's removal is exact, because both d_R and d_F lose the same edge xv; new u can add at most one. Therefore
    7 <= #slack-F vertices in S + |S intersect N_G(u)|.
This is stronger than the crude maxdegree8−d_A bound, which uses neighbours of x rather than u, when new u has limited contacts in F. If F has at most6 slack vertices and u misses enough F vertices, F' cannot return to A. More generally for a sequence where A remains in R, x absent, and several other vertices enter/leave, the same bound uses net newly gained neighbours after cancelling removed old ones. To imitate Rabern–Vlessis's sink/first-return argument one must keep A unchanged, bound net additions at slack vertices, and arrange exclusion of several contacts in all possible returning witnesses. Those are open tasks, not consequences of their theorem.

For any low u in I_j, tight neighbours in F (d_R=d_F, ambient degree=d_F+4) have u as their unique I_j neighbour. Lemma20(c) then forces them pairwise adjacent. Thus at most six such contacts to F (indeed <=5 if F K7-free), since with u seven such contacts form forbidden low K8. This may be useful in finding exchange partner u with few contacts, or bounding slack count by density.

The new preprint's main special mechanism is rigorous persistence of releases and a stable board of spare places. Our four-colour/high setting differs: exchanges in Y can meet high vertices, and slack low vertices of ambient degree12 are the obstacle. No automatic transplantation. This note identifies the exact residual slack parameter and cut inequality; no universal proof.
