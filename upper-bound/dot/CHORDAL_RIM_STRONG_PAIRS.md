# Chordal rim locks via stable clique transversals

30 Dec 2026, 01:24 UTC. This extends [COMMON_LOW_PALETTE_CLASSIFICATION.md](COMMON_LOW_PALETTE_CLASSIFICATION.md) and [UNIFORM_SATURATED_RIMS.md](UNIFORM_SATURATED_RIMS.md) from uniform saturated rims to arbitrary chordal edge-clique-tree rims. No graph-order enumeration needed. It identifies partial-payment ports and the full algebraic structure of allowable neutral contacts. Actual occurrence of these rim types at all roots still unresolved.

## Setting

J is a 2-connected noncomplete chordal graph, with maximal cliques pairwise intersecting in at most two vertices and every edge belonging to at most two maximal cliques. These conditions hold for an all-low chordal induced rim of a degree11 root by the generalized common-low palette theorem. Any clique tree of J has all its separators of size exactly two (2-connected and at most two shared vertices). Let l=|J|, W=x∨J with baseline lists l on root, d_J(v) on every rim vertex (as for x original degree11, all rim degree12). J is degree-list-colorable as a non-Gallai biconnected graph. If W uncolorable then all proper rim colorings are rainbow using the root palette, and any nonadjacent rim vertices have disjoint lists (incoming-arc lemma in UNIFORM_SATURATED_RIMS).

## Strong pairs and active vertices

Call a stable set I strong if it hits every maximal clique. Such a set containing ANY prescribed vertex v exists in chordal J. Elementary proof: root the clique tree at a clique containing v, select v; traverse from root outward. In a child clique, if parent's selected representative belongs to child, retain it. Otherwise select a vertex of the child outside parent separator. This new vertex cannot occur in any earlier clique by running intersection; if adjacent to an earlier selected vertex, that old vertex must occur in the current separator (its cliques connected across the parent edge), impossible because parent's only selected representative is absent from separator. Thus preserve independence and exactly one selected vertex per processed clique. This is also the known very-strongly-perfect theorem for Meyniel graphs (Hoàng; chordal subclass), but no external theorem beyond the standard clique tree is needed.

Write maximal clique sizes k_C. Since separators size2,

    l = 2 + sum_C (k_C−2),
    d_J(v) = 1 + sum_{C contains v}(k_C−2).

Second identity follows by traversing the clique subtree containing v, adding k_C−2 new neighbors from each later node (shared separator contains v and one other neighbor). For ANY strong stable set I,

    sum_{v∈I} d_J(v) = |I| + l−2.

Since I lists are pairwise disjoint in a lock and all lie in root palette size l, |I|<=2. A singleton strong transversal is exactly a universal vertex of J. Every NONUNIVERSAL vertex therefore belongs to a strong stable PAIR {u,v}. Its two degrees sum l; their actual lists must be exact baseline and partition root palette.

**Consequences:** If any independent transversal has >=3 vertices, W reducible. If W can lock at all, any extra list color at root OR at ANY nonuniversal rim vertex pays W in every exterior coloring. A universal rim may have baseline d=l−1 and can retain one extra without contradiction, two extras pays. This gives precise active (nonuniversal) and possible zero (universal) port split, including diamond, l5 fan, and larger chordal rims. For each strong pair {u,v}, an actual affine lock equality is

    sum root palette = sum L(u) + sum L(v).

After accounting for connector colors (or bonus if a contact color absent/duplicated), this is a sufficient affine constraint with weights center +1, u,v −1, other rims zero. One may choose ANY strong pair to suit desired contacts; no graph polynomial profile needed. The identities hold simultaneously for every strong pair in any uncolorable assignment.

## Full combinatorial classification of the strong-pair pattern

Define F on the NONuniversal rim vertices: edge uv iff {u,v} a strong stable pair in J. No isolated vertices by the preceding construction. Every maximal clique K in J contains exactly one endpoint of each F edge. Thus F is bipartite, and for each connected component its maximal cliques choose one full bipartition side or the other. Both sides occur among maximal cliques since both contain vertices. Each component of F is actually complete bipartite: any two opposite-side vertices never co-occur in a maximal clique, and every maximal clique contains exactly one of them, hence they form a strong pair too. Every side is a clique of J. Within one side, all actual lock lists are IDENTICAL (each opposite-side list must be their complement in the root palette), and the two side palettes partition root palette.

Every clique of J is the union of all universal vertices and one side from each F component. In a clique tree, the cliques containing a given side of F are connected (running intersection for any of its vertices), and the cliques containing opposite side also connected. They partition the clique tree nodes, so distinguish exactly ONE tree edge (the cut between the two subtrees). DISTINCT F components cannot distinguish the same tree edge: their side choices would always be perfectly correlated or anticorrelated, creating additional strong pairs connecting the F components. Conversely each tree edge joins different cliques, so flips at least one F component. Therefore F components correspond bijectively to clique tree edges.

If J has b maximal cliques and u universal vertices, each separator of adjacent clique tree nodes consists of the u universal vertices and one chosen nonempty side of each of the b−2 other F components. As separators have size2,

    u + b−2 <= 2,      hence b<=4−u.

This is a strong all-order obstruction to long chordal rim clique trees. Full classification of actual lists: every F-component side has a fixed common palette complementary to the opposite side; every nonuniversal list is tight. Universal vertices use arbitrary subsets of root palette of size>=l−1. Different F-component palette choices must additionally be disjoint on every nonedge of J (necessary for rainbow lock under low degree-list omission bounds). This is not claimed to be a full sufficient assignment characterization.

**Neutral connector structure.** A connector z is neutral for ALL strong-pair affine tests iff [xz]−|N(z)∩{u,v}|=0 on every edge uv of F. If not adjacent to center, this means it touches NO nonuniversal rim vertex. If adjacent to center, it must be adjacent to exactly one ENTIRE side of every F component, and to none of the opposite side. Any universal rim contacts are invisible to these equations. Thus fully neutral connectors cannot distribute their active contacts arbitrarily. If any equation has nonzero aggregate, at most one color can block, via actual palette sum + arbitrary color labels as before.

## Application to ordinary one-page triangulated rims

If J is maximal outerplanar with all maximal cliques triangles and l rim vertices, b=l−2. The preceding bound gives l<=6+? b<=4−u ⇒l<=6−u. More precisely:
* l=4: diamond (b2, u2), one strong-pair component of two ears, partial payment exactly previous diamond model.
* l=5: b3, u<=1. The maximal outerplanar pentagon is a fan with one universal vertex (its two diagonals must share endpoint). All other rims active.
* l=6: b4 forces u=0, all rim vertices active (consistent uniform saturation).
* l>=7: impossible lock, directly reducible.

In a general chordal rim with no universal vertices, all rims active even if not uniform saturated and even if clique sizes differ. In a one-page maximal outerplanar rim with l4/5, universal rims are the only remaining zero ports. This is a route to absorb the earlier dormant 4/5-rim configurations, using all strong-pair equations rather than just one affine sum. It does not assume all even links chordal or all low; a chordal clique rim (complete J) is excepted because degree-list coloring can already fail on J.

## Next target

Select strong-pair test per contact set and develop global packing for such partial-payment cones. Interactions solely through universal zero ports of diamonds can have actual local list obstructions (they may have one extra without paying), so geometry/actual exterior constraints needed there. For fully active chordal cones, use arbitrary cross matching and their several strong-pair equations to force a reducible interaction (not just special uniform R=3 case). This is a potential route to cover chorded even links universally without a finite search. No 11-bound claim.


## 2. All rim-only multi-contact pairs of fully active cones reduce

30 Dec 2026, 01:26 UTC. Call a cone fully active if it has full-payment at every vertex and either is a uniform saturated rim from UNIFORM_SATURATED_RIMS or a chordal edge-tree rim as above with NO universal rim vertices. For the latter every rim vertex belongs to a strong pair and every strong-pair identity must hold under an actual lock. Restrict the uniform saturated class, for the K=2 case, to clean even wheels and chordal saturated rims.

Let two disjoint such cones A,B have K>=2 rim-only cross edges, arbitrary extra exterior graph. Then the pair is reducible. For both uniform types this was proved previously. Suppose A is a full-active chordal rim. Fix exterior coloring and assume union cannot color. ANY chosen strong pair P of A yields an affine test whose negative support consists exactly of the cross contacts from those two A ports. If at least one such contact exists, its constant has strictly negative total coefficient sum (root list baseline unchanged; the pair lists' degree sum=l, and the pair gains one color per relevant cross contact). Choose one negative-coefficient color in the constant and remove it from EVERY B list with nonzero weight for that test. If any extra contact bonus remains, B colors by full payment, and the A equation is impossible. Thus in a noncolorable union, for EVERY strong pair of A hitting a contact, ALL cross edges must originate at its two ports and have distinct B endpoints.

Similarly choose a strong pair of B if B is chordal, or use all its uniform rim weights if B is uniform. This excludes repeated contacts at A endpoints as well (a repeated endpoint would consume at most one deletion for >=2 bonuses). Thus the contact graph is a matching. If K>=3, a strong pair hitting one A port cannot include all K distinct A ports, contradiction. Hence K=2. The two A ports must form a strong pair, and each has that pair as its only strong partner (else choose the alternative strong pair).

After coloring B, its multiset of colors at the two ports must equal one fixed multiset from A's affine equation. Any such multiset must have two DISTINCT colors, since deleting a required color from one B port still leaves a bonus at the other, so B can avoid a repeated-pair condition. Moreover each of its two colors can be realized at either B port by excluding that color at the other and using full payment. By symmetry (choosing the relevant strong pair on B, which must include both ports, or its uniform affine equation), the A ports also have a fixed distinct color pair under EVERY proper A coloring, and both of those colors belong to both augmented A port lists.

But the A ports u,v are nonadjacent strong-pair vertices in a 2-connected chordal rim J_A. Remove u,v: J_A−{u,v} connected, because a minimal separator in chordal graph is a clique, and 2-connectivity means this nonadjacent pair cannot be a separator. They have a common neighbor: their strong-pair F component corresponds to an edge of clique tree and both adjacent maximal cliques have a shared 2-vertex separator complete to u,v (in fact the strong partners are opposite sides of that component). Prescribe BOTH u,v the same color from their common augmented lists. All other rim lists retain at least degree in J_A−{u,v}, and a common neighbor has one extra (two degree incidences lost, at most one color removed). Greedy degree-list with surplus colors the remaining rim. The duplicate color at u,v leaves an available center color. This contradicts the forced distinct pair of A port colors. Hence reducible.

This allows GLOBAL interactions between any clean even wheel, uniform chordal saturated rim, and fully active chordal edge-tree rim, without sign or extra-contact restrictions on the interface beyond rim-only.

## 3. Mixed-page packing for full-active chordal cones

Assume each region in a family is centered at original degree11, its entire induced rim consists of original degree12 vertices, and the rim contains its full actual page-link cycle (at least three vertices; all center spokes of that page internal). The rim is either clean even, uniform saturated and chordal, or chordal edge-clique-tree, noncomplete, with no universal vertices, so full payment and §2 apply. It may have extra chord edges assigned to the other page. Use an edge-disjoint two-page decomposition, singleton stationarity as before (no exterior vertex has current degree<=10 after deleting this region).

As in STATIONARY_WHEEL_PACKING, all regions pairwise disjoint automatically, centers have zero contacts to other regions, pair contacts rim-only and at most one by §2. In a region's own page it is connected (spokes+rim); on the other page its center is isolated, rim chord graph may have several components. The center has no exterior spoke in its own page. Thus any repeated contact in one of the contracted page components necessarily consists of >=2 RIM neighbors of the exterior vertex, even if the region spans both pages.

For outside high u, q=d−12, each stationary region has k_i<=q+1 actual contacts. Consider only repeat-contributing groups. If u has no center contact to a region, choose a negative affine aggregate: on a uniform rim all contacts have weight−1, on a full chordal rim choose a strong pair containing any contact (all rims active), weight at u negative. Some groups including a center also have a negative available choice; include them if possible. On the inter-region simple rim-only graph the hub color-shift bound still works with these individually chosen affine equations: the effective number of negative interface contacts r'_i may be less than actual interface degree, which only improves its bad-color bound 1+floor(r'_i/m_i). Thus S_neg=sum(k_i−1)<=q+1 for the selected negative groups, as in STATIONARY_WHEEL_PACKING §5. Their page duplicate contribution <=S_neg.

Every remaining repeat-contributing group has a CENTER contact and at least two rim contacts in a page component, so k_i>=3, and contributes at most k_i−2 duplicates (center not counted as repeated, because no outside center spoke in own page and singleton in other). Therefore for q=1 no such groups and s(u)<=2. For q>=2 let rho=(q−1)/(q+1); each excluded group's contribution k_i−2<=rho*k_i. If S_neg=0, s<=rho*(12+q)<=3q. Otherwise negative groups consume >=S_neg+1 contacts and S_neg<=q+1, so

    s <= S_neg+rho*(11+q−S_neg) <= q+1+10 rho.

For q=2 the upper bound is 6+1/3, so integer s<=6; for q>=3 it is <=3q (elementary quadratic check). Thus the same S<=3Q bound holds even for mixed-page regions. Outside low11 no contacts, low12 singleton stationary max1 per region. Cross-region duplicate losses zero because each pair has at most one edge.

For each region the contraction cost F is at least3: in its own page on l+1 vertices, e<=3(l+1)−6 so 3l−e>=3; other-page component costs nonnegative. If other-page rim chord edges nonempty it contributes at least2 more, so F>=5 in the mixed-page case. Contract each component separately on each page for counting, as before; because centers degree11 and no inter-region center contacts at least one exterior vertex remains when there are 2 regions, and single region case n>=13, l<=10. Both page quotients have >=3 vertices (or if own page contracted none, original order >=13). Euler gives

    sum F_i <= 3Q+D,

hence any family of such stationary full-active regions has r<=Q+floor(D/3), with higher charge for mixed-page chords. This is an unconditional all-order extension of the stationary wheel packing from the last wake. It covers weakly dense nonuniform chordal rims with no universal vertex, not merely the constant R saturation case. Still does not cover partial-active universal rims, nonstationary gateways, arbitrary nonchordal (no induced even) links, or roots with high neighbors. Need actual occurrence of one of the paid overlap / dense high-family alternatives for a universal proof.
