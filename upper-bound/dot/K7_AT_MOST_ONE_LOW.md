# A K7 in a smallest unknown critical graph has at most one degree-seven vertex

29 December 2026, 01:45 UTC. **Derived structural lemma, not externally refereed.** Uses [DISJOINT_K7_SMALL_F.md](DISJOINT_K7_SMALL_F.md) and the complete order≤19 exclusion. Applies to every unknown max-degree-eight 8-critical graph of order≤26, and to a globally smallest unknown such graph if any exist. It is not a universal upper-bound proof. For the particular order20,e76 K7 search, it supplies an analytic exclusion of the low cross-edge range Csum≤12, independently of the pending exhaustive generation audit.

Let F be vertex-8-critical, max degree≤8, no K8 or Catlin, and either |F|≤26 or globally minimum order among such unknown graphs. By the disjoint K7 lemma, distinct K7s in F are disjoint. Any proper induced subgraph of F with at most its original max degree, plus a few added edges preserving max degree≤8, on <|F| vertices, if non-7-colourable, contains an 8-critical graph. In the global-minimum case this must be K8 or Catlin; in the small-order case we only apply this to a subgraph of F−C with |C|=7, hence order≤19, giving the same conclusion by the finite theorem.

Fix C=K7 in F. Each vertex in C has one or two exterior neighbours (degree seven or eight). Call the corresponding exterior-neighbour sets rows. For any 7-colouring of F−C, give each C vertex the list of colours not used on its row. Each list has size≥5. By Hall, extension to C can fail only if
(a) some colour is seen by every row, or
(b) six rows all see the same two distinct colours.
In case (b), each of those rows has two neighbours. Thus if there are at least two singleton rows, (b) is impossible in any exterior colouring.

Suppose for contradiction that C has ≥2 singleton rows.

## 1. Singleton rows with distinct neighbours

Suppose two singleton rows have distinct neighbours u,v. If u,v adjacent, no exterior colouring can satisfy (a), contradiction. Otherwise in F−C add uv. Its max degree remains≤8 because both vertices lost at least one neighbour in C. If resulting graph is 7-colourable, u and v get distinct colours, again contradicting (a). Hence it has an 8-critical subgraph J, K8 or Catlin by the premise. It includes the added edge, since F−C was 7-colourable.

If J=K8, deleting uv leaves two overlapping K7s in F, impossible. If J=Catlin, every J vertex except u,v is saturated with degree eight already in F−C and has no C neighbour or neighbour outside J. The endpoints each have seven neighbours in J−uv, and at least one neighbour in C, so they each have exactly one C neighbour and no other exterior neighbour. Thus J−uv is isolated from the rest of F−C. Only the two singleton rows touch J. Choose any other row, which is disjoint from J and contains at most two exterior vertices. In a 7-colouring of F−C, if u,v get different colours then (a) already fails. Otherwise permute colours on J−uv so their common colour avoids that other row's colours. This defeats (a), and (b) was impossible. Contradiction.

Therefore ALL singleton rows have the same neighbour u.

## 2. All singleton rows share u

Write r for the number of all rows (singleton or doubleton) containing u. Then r≥2. Some row avoids u, because otherwise C∪{u} is K8. By Section 1 every such row must be a doubleton {x,y}, distinct from u.

Augment F−C by adding the missing ones of ux,uy. Max degree stays≤8: u lost r≥2 clique edges, x and y each lost at least one. In any 7-colouring of the augmented graph, u's colour appears on every singleton row but cannot appear at x or y, so (a) fails. It is therefore non-7-colourable, and contains an 8-critical J, K8 or Catlin, with at least one augmented edge.

If J=K8 and only one of the added edges is in J, then undoing that edge gives overlapping K7s in F, impossible. Hence J contains BOTH added edges ux,uy. The seven vertices W=V(J)−{u} form a K7 of F, including x,y; u is adjacent in F to its other five vertices and to neither x nor y. This already requires r≤3 (u has ≥5 exterior neighbours). In particular, for every row avoiding u with this K8 alternative, its two neighbours lie in a K7 W disjoint from C, with u adjacent to the other five vertices.

If J=Catlin, it must include both added edges: u already lost ≥2 clique edges, so to have degree eight in J both augmentations must be present. More precisely u has six neighbours in J minus those additions, so r=2 and no other outside neighbours. Each of x,y has seven neighbours in J minus the additions, so exactly one clique neighbour (the row {x,y}) and no other exterior neighbours. Every other J vertex is saturated within the original exterior and has no C or other exterior neighbours. Thus the subgraph on V(J) is isolated from the rest of F−C. Only three rows meet it: the r=2 singleton rows (through u) and the row {x,y}. Pick any fourth row, necessarily outside J. Permute colours of this isolated subgraph in a 7-colouring of F−C so that u's colour avoids the fourth row. This defeats (a) (singleton rows require u's colour), and (b) is impossible. Contradiction.

Therefore every row avoiding u must produce the K8 alternative. By disjointness of the exterior K7s and u's degree bound, there is only ONE possible exterior K7 W to which u has at least five neighbours (two distinct such K7s would be disjoint and need≥10 neighbours of u). Within that W, the two non-neighbours of u are precisely the pair {x,y} for every row avoiding u (the other five are adjacent to u). Consequently each of x,y is adjacent to all 7−r clique vertices whose rows avoid u. Since each already has six neighbours in W, we get 7−r≤2, hence r≥5. But u is adjacent to those r vertices of C and at least five vertices of W, giving degree≥10. Contradiction.

## Conclusion and scope

Every K7 of a globally smallest unknown 8-critical max-degree-eight graph, or of any unknown such graph on at most 26 vertices using the proven small-order classification, has **at least six degree-eight vertices**. The proof does not presume a smallest biplanar counterexample's residual members are globally smallest unknown Δ8 graphs; the finite-order version is what applies to F20.

For the carrier-11 F20 e76 profile, Csum must be 13 or 14, exactly the strict q=36/37 range of ORDER20_76_K7_PARTIAL. Thus the earlier q=30..35 exhaustive zero-output search has an independent HAND exclusion, with no need to rely on the full generation audit. This does not eliminate the remaining strict range; however combined with pairwise disjoint K7s it sharply constrains any two K7s in F20 (there are only twelve degree-eight vertices, hence if two K7s exist they each have exactly six degree-eight vertices and their other clique vertices are degree seven).

No external peer review or global novelty claim. This uses the standard Hall theorem and the previous clique-component lemma, with only the finite classification assumption indicated.
