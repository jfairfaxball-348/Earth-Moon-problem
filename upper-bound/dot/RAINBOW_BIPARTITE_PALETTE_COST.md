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

## 5. IMPORTANT strengthening: triangle-free, not merely bipartite

Every step in §1 uses only absence of triangles: cliques of free-label supports have size<=2, two neighbors of a vertex are nonadjacent, and the two vertices z,w both adjacent to v cannot be adjacent. Thus **(R) holds for ALL triangle-free graphs**, even those with odd cycles and arbitrary odd-girth. In §2 one may use any triangle-free degree-choosable batch (non-Gallai components); no bipartiteness required. This avoids the need to select an induced bipartite subgraph of an otherwise triangle-free frontier.

The bound is sharp: for any triangle-free graph B with every connected component containing a cycle, give each edge a distinct label, and at each vertex give exactly the labels of its incident edges. A proper coloring exists (orient one cycle per component cyclically, direct tree branches toward it; choose one outgoing edge at each vertex, no edge chosen by both endpoints). Any proper coloring is injective since a label can repeat only at its adjacent endpoints. Here q=e. So no strict improvement of (R) across this class is possible without additional structure. If T empty and e=q, every free color must occur exactly twice on adjacent endpoints: the list system consists of edge labels, allowing multiple labels on some edges and none on others, with incident label multiplicities equal to original degrees.

## 6. Quantitative triangle penalty for arbitrary graph

The argument extends even beyond triangle-free B by charging the exact triangles that permit violations. Use exact degree lists, no isolates, and the same F,T,s, free-color definition. No assumption B is biplanar. Let t_i be number of triangles with EXACTLY i vertices in F, i=0,1,2,3. Put omega=max(2,clique number of B). We prove

    e(B) <= q + (3/2)t_0 + t_1 + (3/2)t_3 + ((omega−2)/2)s.   (TR)

In particular e<=q+(3/2)t(B)+((omega−2)/2)s, with the t_2 triangles imposing NO extra charge in refined TR. This is another order-free necessary condition, useful when a neighborhood has a rich sparse cycle structure but some triangles.

Proof. The closure T, singleton recolor adjacency, and t_v<=1 facts in §1 did not use triangle-freeness. Every in-neighborhood of allowed arcs on T is a clique in B: a nonadjacent incoming pair would force both outgoing arcs missing as before, impossible. Write a_v for T-indegree, Z=#{v∈T:a_v=0}, and R=sum_v max(0,a_v−1). Each extra incoming arc is bounded by the number of incoming-neighbor pairs, each such pair forms a triangle, and at most three vertices can charge one triangle. Thus R<=3t_0. The exact arc count becomes

    2e(T)+k−|T| = sum_v a_v = |T|−Z+R,
    2e(T)+k = 2|T|−Z+R,

where k=e(T,F).

Let ell be the number of nonfree-label occurrences in F lists. Every such occurrence f(v)∈L(z), z∈F, requires a cross edge vz with v∈T. Since t_v<=1, each T vertex can supply at most one occurrence. If a_v=0, charge it to Z. If a_v>=1 then v has an incoming neighbor w in T; since v is a contact vertex it has full outgoing arcs, so v↔w. As §1, swap their palette labels. Unless z adjacent to w, recoloring z to f(v) after swap gives proper noninjective coloring. Thus triangle v,w,z exists, of type t_1. A triangle has at most two T vertices that can charge it, so ell<=Z+2t_1.

For free labels used by f, their support is a clique contained in F. If its size r>=3 and assigned owner is v, excess r−2 above two list occurrences can be charged to distinct triangles within that clique containing v (there are binom(r−1,2)>=r−2). Across used colors each triangle charged at most three times since every used color has a distinct owner. For the s unused free colors each excess<=omega−2. Consequently total free label occurrences <=2(|F|+s)+3t_3+(omega−2)s. (Colors with support size1 only make the count stronger.) Sum F degree-list sizes:

    2e(F)+k <= 2(|F|+s)+3t_3+(omega−2)s+ell.

Add the exact 2e(T)+k equality; use ell≤Z+2t_1 and R≤3t_0, divide by2. This gives TR. For size>=degree lists preserve a proper coloring while trimming exact subsets as before; the coarser bound with all triangles and clique number of B then remains valid, since palette q and s can only increase. For isolated vertices, their available labels must be disjoint from every other list under rainbow lock (each listed color usable from f by an unused-color recolor, or already used; a shared label with another isolate or vertex produces a duplicate by choosing its color and holding remaining coloring fixed). Thus removing them cannot increase s and does not change e or triangles. The coarse bound remains valid with isolates as well. The refined t_i statement assumes exact degree lists no isolates so F,T are well-defined from that restricted system.

## 7. Active-port payment even with triangles

In §2 under an actual lock, B list palette belongs to L(v) with q<=n+f_A(v), s<=f_A(v). Every proper B list-coloring injective, and B is degree-choosable. Apply coarse TR:

    e(B)−|B| <= (omega/2) f_A(v) + (3/2)t(B).

Thus if 2(e(B)−|B|)>omega f_A(v)+3t(B), A∪B pays. For triangle-free B this is EXACTLY P (omega=2); for sparse triangles explicit triangle penalty. B is adjacent to v in a biplanar graph, so omega<=7 by no K9 (or <=6 all original low including v, conditional on no-low-K8). No BK needed for the bound itself. The refined partition permits a stronger check if actual list structure or impossible triangle types are known. This does not prove such a dense batch is unavoidable. 

## Independent audit

[verify_rainbow_palette_cost.js](verify_rainbow_palette_cost.js) and [rainbow_palette_cost_audit.json](rainbow_palette_cost_audit.json) directly enumerate proper list-colorings for 63,376 exact degree-list assignments retaining a fixed injective baseline, on 14 fixed graph shapes (triangle-free and triangle-containing). Included exhaustive 6,400 K2,3, 4,096 C6, 1,024 C5, 10,000 K4 cases, plus random cases for longer shapes. Among them, 15,466 were actual rainbow locks, 1,174 with nonempty nonfree part. Independently checked refined triangle charge, triangle-free bound and incoming clique/free label support on every lock. All passed; explicit edge-label equality examples on all 14 shapes also checked. The DFS does not assume SDR reachability or palette charge to determine locks. All analytical statements above remain all-size; the checks are not a graph-order exclusion frontier.

## 8. Major upgrade: criticality removes the degree-choosability requirement

For a hypothetical MINIMUM non-11-colorable G, A is nonempty partial-payment region, H=G−A is proper-induced and hence 11-colorable. Fix ANY proper coloring of H, and take ANY induced B⊆N_H(v) of an active v∈A. Hold colors of H−B fixed. The lists on B (before A colored) admit at least the original coloring of B. In every proper B recoloring, A must remain uncolorable (otherwise G colors). Therefore its active v still forces all B colors distinct and contained in augmented L(v), and all B list labels are usable by the earlier unused-label recolor argument. **No requirement B itself degree-choosable, connected, or non-Gallai to derive a contradiction in minimum G.** A single compatible exterior coloring suffices; one need not prove extension from EVERY exterior coloring to contradict minimality. This allows arbitrary root-neighbor batches including odd Gallai cactus components, or mixtures of trees and cycles. The earlier stronger conclusion 'extends every exterior coloring' still requires B degree-choosable; do not conflate.

## 9. Palette charge with arbitrary degree-list deficiencies

Let B be any graph, proper colorings of lists all injective as in §1, now assume only

    |L(v)| >= d_B(v) − delta_v,   delta_v>=0.

Lists need not be degree-size; existence of at least one proper coloring still essential. Keep one injective baseline f and same free/nonfree partition F,T. Let Delta_T=sum_(v∈T)delta_v, Delta_F=sum_(v∈F)delta_v. Then with same triangles t_i and omega=max(2,clique number B), q=palette size, s=q−n,

    2e(B) <= 2q + 2 Delta_T + Delta_F
                 + 3t_0 + 2t_1 + 3t_3 + (omega−2)s.        (DEF)

In particular for triangle-free B,

    e(B) <= q + Delta_T + Delta_F/2 <= q + sum delta_v.

No degree bound, no assumption of exact sizes, connectedness, uniform weights or even bipartiteness. This is a direct edge charge for deficiencies; on triangles-free shapes one unit of deficiency can buy at most one extra edge above palette size.

Proof: all freeable-label support and singleton adjacency restrictions are unchanged. For v∈T write k_v=|N(v)∩F|, a_v its allowed incoming neighbor count, m_v the number of missing T-neighbor outgoing arcs. Since all lists at v are its own plus neighbor labels in T,

    m_v = d_T(v)−(|L(v)|−1) <= 1+delta_v−k_v.

Let ell_v be number of F list occurrences of f(v), so ell_v<=k_v. A nonadjacent incoming pair still cannot have any mutual arc to its center (same two-neighbor recolor proof). Now split:
* If v has NO mutual incoming neighbor, then every incoming neighbor uses one missing outgoing arc; a_v<=m_v, hence a_v−1+ell_v<=delta_v.
* If v has a mutual incoming neighbor w, then EVERY other incoming neighbor u is adjacent to w; otherwise recolor u,w to f(v), v to f(w). Thus a_v−1 counts distinct triangles at v with w and another T incoming neighbor. Also for each occurrence of f(v) in some F neighbor z, swapping f(v),f(w) then recoloring z would give a proper noninjective coloring unless zw adjacent. Thus ell_v counts distinct triangles at v,w,z, type t_1. Charges distinct per v and each all-T triangle charged at most3 times, each t_1 triangle at most2 times.

Therefore

    sum_(v∈T)(a_v−1+ell_v) <= Delta_T + 3t_0+2t_1.          (*)

T arc totals: 2e(T)+k−Delta_T <= sum_T |L(v)| <= |T|+sum_T a_v, where k=e(T,F) and the second inequality actually equality since lists contain f(v) and exactly its chosen arc labels. F totals: 2e(F)+k−Delta_F <= sum_F |L(v)| <= 2(|F|+s)+3t_3+(omega−2)s+sum_T ell_v by free label charge from §6. Add, insert (*), obtain DEF. Works when lists larger than minima and with isolates (no trimming). If delta=0, recovers triangle-free and general palette costs. This proof gives the cleaner triangle-free charge without individual component classifications, though prior exact structural statements remain useful.

## 10. All-order ACTIVE-port and original-root inequalities including surviving highs

In §8, for any B⊆N_H(v), its actual lists after fixing a proper H coloring outside B have sizes >=11−d_H(u)+d_B(u). Set delta_u=max(0,d_H(u)−11), allowing arbitrarily high surviving vertices. The B palette size q<=|B|+f_A(v), s<=f_A(v). Therefore DEF yields in minimum G

    e(B)−|B| <= (omega/2)f_A(v) + sum_(u∈B) (d_H(u)−11)_+
                     + (3/2)t(B).

For triangle-free B, omega=2, t=0. **No AT/degree-choosability hypothesis on B, no bound on its original vertex degrees, and A may have been grown to ANY order.** If the inequality is violated it contradicts criticality from this compatible H coloring. This is more flexible than §2 strict every-exterior payment.

In particular original degree11 root x, take A={x}, f_A=0. For EVERY induced subset B of N_G(x), each original low neighbor has delta=0, each original high h has delta=d_G(h)−12 (=q_h). Thus

    e(B)−|B| <= sum_(h∈B high) q_h + (3/2)t(B),

and for triangle-free B no triangle term. In fact here q=|B| and F empty (no unused colors), so need only T arc proof. This gives a hereditary actual criticality charge for each root with high neighbors, not merely the no-high case.

### Complete root-link structure when all neighbors low and union link triangle-free

Suppose x degree11, all neighbors original low, N_G(x) induces triangle-free graph. Let its layer-link cycles have lengths l0,l1 and s common spokes (common link vertices), l0+l1=11+s. Let h number of shared LINK edges (present in both cyclic link walks, not just duplicated union edges). Counting union edges gives e(N(x))>=11+s−h. The all-low palette bound above gives e<=11, so h>=s.

If s>=1 and either link has any nonshared vertex, the shared-link edges form a subgraph of the cycle on a proper vertex subset, hence a forest, h<=s−1. Contradiction. If all link vertices shared in BOTH layers, s=11. Among these shared neighbors some two are nonadjacent (triangle-free clique size<=2), and they can be identified after deleting x using paths through x separately in the two layers. Smaller quotient is biplanar; its coloring restores x with duplicated neighbor label, contradiction. Thus s=0. Then both cyclic links give exactly eleven distinct union edges and e<=11, so **no chords or cross edges anywhere in the root-neighbor union**. Both link lengths>=4 by triangle-free, hence 4+7 or5+6. This strengthens RAINBOW_LOCK_TWO_LINKS, which assumed no shared spokes and both links induced before deriving absence of cross edges; here they follow from triangle-free entire union. Works with arbitrary graph order/high vertices outside N(x). Need still handle roots with triangles, high neighbors, and the two separated link configurations. 
