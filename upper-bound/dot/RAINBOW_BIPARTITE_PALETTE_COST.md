# Rainbow degree-list palette costs: bipartite batches pay cyclomatic excess

30 Dec 2026. **New unconditional arbitrary-order theorem with no uniform-contact assumption.** Builds on UNIFORM_BIPARTITE_BATCH_PAYMENT, RAINBOW_LOCK_SCC, and actual partial-payment propagation. The proof is independent of the uniform bicycle interpolation and uses only alternating SDR paths and bipartite adjacency. It turns a local rainbow lock into a quantitative edge-versus-palette charge.

## 1. Rainbow degree-list theorem

Let B be any finite simple bipartite graph. Assume lists L(v) of sizes at least d_B(v) admit at least one proper list-coloring, and EVERY proper list-coloring is injective (all vertices different colors). If n=|V(B)|, e=|E(B)|, and q=|union_v L(v)|, then

    q >= max(n,e).                                      (R)

No restriction on the order, degree, number of components, or palette. In particular if a proper coloring must use the same n-color palette, e<=n. More generally every extra edge over n costs one distinct extra available label.

Proof. Fix a proper coloring f, which is an SDR of the lists by hypothesis. Restrict every list to size exactly d_B(v) when d_B(v)>=1, preserving f(v). Isolated vertices can be removed for the e bound, since they contribute no edges; apply proof on nonisolated induced subgraph and extend every coloring of it by the fixed original isolated colors (no edges). The restriction contains f, all its proper colorings remain rainbow, and its palette is no larger than the original. Thus suffice assume exact degree lists and no isolates. We keep f fixed throughout.

### Freeable colors and closed nonfree part

On palette labels define a directed arc f(v)→c whenever c∈L(v). Call a color FREE if it can reach, along a directed path (possibly length0), a color NOT used by f. Such a color can be made globally unused in another SDR by shifting colors along a shortest such path; all intermediate used labels distinct, so all assignments remain distinct and proper. Every color originally unused is automatically free.

If a free color belongs to lists of two nonadjacent vertices, take an SDR avoiding that color and recolor those two vertices to it, keeping all others unchanged. This is a proper noninjective coloring, impossible. Hence each FREE color occurs in at most TWO lists, since its list support is a clique in bipartite B.

Let F={v:f(v) is free}, T=V(B)−F, and put s=q−n≥0. There are exactly |F|+s free palette labels (the used free labels plus all unused labels). All lists at T vertices contain ONLY f(T) labels, by the definition of reachability (an arc to a free label would make its source free).

A second simple necessary condition: if f(u)∈L(v) for distinct v,u, then vu is an edge. Otherwise recolor v alone to f(u) from f, yielding a proper repeat on the nonedge vu. Hence for each v∈T its list is contained in the assigned labels of N_{B[T]}[v]. Comparing sizes gives

    t_v = |N(v)∩F| <=1,
    number of missing outgoing neighbor arcs within T = 1−t_v.

In particular a contact vertex with t_v=1 has ALL its T-neighbor arcs.

### Nonfree indegree bound, independent of component order

Within a connected component K of B[T], draw arc v→u between distinct neighboring vertices when f(u)∈L(v). Every vertex has at most ONE incoming arc. Otherwise let a,b be two incoming neighbors of c; a,b are nonadjacent by bipartiteness. If c→a is allowed, recolor a,b to f(c) and c to f(a), keeping all other vertices at f. The only repeat is at nonadjacent a,b, proper and allowed. Likewise if c→b allowed. Thus both outgoing arcs c→a and c→b would have to be missing, but at most one missing is allowed. Contradiction.

Let k_K=e(K,F) be total contacts to F. Counting arcs from the list sizes gives

    2 e(K) + k_K − |K| <= |K|,
    2e(K)+k_K<=2|K|.                                  (1)

A connected K touching F has k_K>=1, e(K)>=|K|−1, so it is a TREE with k_K=1 or2. A component with k_K=0 has e(K)<=|K| (and is a whole component of B). Nothing relies on small trees. If k_K=2 equality in (1) forces indegree exactly1 at EVERY vertex in K. Its two contact vertices each have t_v=1 (they are distinct), so each is incident to a mutual directed edge v↔w: pick its unique incoming neighbor w and use the full outgoing arcs at v.

### Two-contact components cannot contribute a nonfree list label at F

For a two-contact tree K, suppose z∈F adjacent to v∈K and f(v)∈L(z). The mutual edge v↔w just proved permits swapping f(v),f(w), keeping all other baseline labels unchanged; this is an SDR (so proper). Now f(v) occurs at w. Since z and w are both neighbors of v in bipartite B, they are nonadjacent. Recolor z to f(v), a proper noninjective coloring. Impossible.

Every occurrence in an F list of a nonfree color f(v) must correspond to a cross edge zv (by the earlier singleton recolor condition). Thus a one-contact K supplies at most one such occurrence, a two-contact K supplies ZERO, and zero-contact components supply none.

### Global count

Let c_1,c_2 count nonfree tree components with respectively one or two cross contacts, and T_0 the union of zero-contact components. List incidences at F are

    sum_(v∈F) d_B(v) = 2 e(B[F]) + c_1 + 2c_2.

There are |F|+s free labels, with <=2 occurrences each, and <=c_1 nonfree occurrences. Therefore

    2e(B[F])+c_1+2c_2 <= 2(|F|+s)+c_1,
    e(B[F])+c_2 <= |F|+s.

Every one/two-contact component is a tree, so its internal edges plus cross contacts equal |K|−1+k_K. Zero-contact components have e<=|K| by (1). Summing,

    e(B) <= e(B[F])+|T|+c_2 <= n+s=q.

Reinsert any isolates (e unchanged, q can only grow), and original larger lists, proving (R). The n bound is trivial from the SDR. All arguments use actual list colorings and finite combinatorial facts, no BK, no graph-order enumeration.

## 2. Direct payment in arbitrary partial-affine region

Let A be a partial-payment actual region as in PARTIAL_PAYMENT_AFFINE_BOOTSTRAP, and let v∈A be **active** (nonzero entry in some profile). Let B be a disjoint induced bipartite graph consisting ONLY of neighbors of v, with all vertices current degree<=11 in G−A, and B degree-choosable (e.g. each connected component contains a non-Gallai block, in particular a bipartite cycle). Put

    f_A(v)=11−d_G(v)+d_A(v).

In ANY uncolorable list assignment on A∪B from a fixed exterior coloring, B has lists of size≥d_B, hence a proper list-coloring exists. Every proper B coloring leaves A uncolorable. At active v this forces tight old residual list and one distinct forbidden color per B neighbor. Thus ALL proper B colorings are injective, all colors used by B belong to the current augmented list L(v), and that list has exactly f_A(v)+|B| colors. In fact every color on a B list is usable: if absent from one proper rainbow coloring, recolor one vertex whose list contains it to this unused label, preserving injectivity and properness. Hence union B lists is contained in L(v).

Apply (R):

    e(B) <= |B|+f_A(v).                                (P)

**If e(B)−|B|>f_A(v), A∪B is directly reducible.** No need w_u uniform, nonzero, or even any aggregate rank on B. Only one active vertex covering B. No transfer or cancellation after absorption: the contradiction occurs within the batch itself.

If B connected with cycle rank e−n+1, payment requires cycle rank≥f_A(v)+2. For an original degree11 singleton root, f_A=0, so any bipartite induced bicyclic batch in its low neighborhood suffices. The later-arising active high v can have small f_A(v) despite arbitrarily large original degree: only its remaining outside degree matters. Multiple disjoint bipartite components each with cycle rank>=2 contribute their excess edges additively. A degree-choosable B is required; do not include uncolored isolated or tree components arbitrarily.

This generalizes the previous uniform-count bicycle payment for batches all adjacent to an active v, but that previous theorem remains stronger for uniform aggregate B with no single common active neighbor. Both are useful arbitrarily large interface tools.

## 3. Stronger equality structure and geometric target

Every hypothetical rainbow degree-list lock has a closed nonfree part T whose components with contacts into F are trees with precisely one or two contacts. The two-contact trees carry no colors in F lists; their two ports have mutual allowed neighbors and the baseline port color is movable to that neighbor by an SDR swap. All entirely nonfree bipartite components are pseudoforests. The free labels occur only on singleton or edge supports. These structural obstructions are considerably sharper than just e(B)<=q. In the tight equality e=q with no isolates, all free colors must occur exactly twice (on edges), each one-contact tree must supply its one possible F list occurrence, and every zero-contact component must be unicyclic. If any of these fails, e<q. This is a direct charge to actual color possibility, not just a signed graph polynomial orientation.

All-order occurrence target: find an active position v with a sufficiently rich bipartite induced current-degree11 neighborhood (or a collection of disjoint such batches) whose cycle excess exceeds its actual baseline f_A(v). This is compatible with arbitrary-size AT growth and high absorption. If e−n small, use the exact F/T tree structure plus page links to charge missing activation or force another profile. We have NOT proved the target unavoidable, and the universal Earth–Moon bound remains 12.

## 4. Audit plan

The proof is direct and only uses list colorability + reachability/arc counts. Independent targeted exhaustive/random local list-coloring checks to follow. No finite graph-order exclusions claimed.
