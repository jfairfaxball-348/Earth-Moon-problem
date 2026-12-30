# Four-high K4: all-order forest exclusion by facial separator count

30 Dec 2026. Conditional on BK9, using common-color batch with q-degree-loss refinement in MULTI_LABEL_GALLAI_ROOT_BATCH. This is a nontrivial **global all-order subcase exclusion**, rather than merely a sufficient mask test. Does NOT claim degree11 Gallai forest always consists of trees.

## Theorem

Let G be minimum hypothetical biplanar non-11-colorable graph, completed to two planar triangulations. Suppose it has exactly four original high vertices inducing K4. Let b be number of shared edges of the two triangulations; y number of degree11 roots adjacent to NONE of the four highs. If the graph induced by all original degree11 vertices is an ordinary forest (all its blocks edges, no cycles), and

    8y−10b < 12,

then G is not a counterexample. In particular **if every degree11 root has at least one high neighbor and the root graph is a forest, the four-high K4 case is excluded for arbitrary n, arbitrary high degrees, and arbitrary shared edges.** Even a few high-free roots can be allowed by inequality. More locally it suffices that one selected root-neighbor T below is a forest and meets numeric budget.

## Proof

Let q_h=d_G(h)−12 for each high h. Write Q=sum q_h, n11=Q+24+2b by completed page Euler. Let m_h=#degree12 neighbors of h, m=sum m_h. Let x=sum_{root with t>=1}(t−1), with t=root's #high neighbors. Total high-low incidence=Q+36 (four-high K4 uses 12 high-degree incidences internally). Therefore

    (n11−y)+x+m = Q+36,
    m+x = 12−2b+y.

For distinct highs h,z, let c_hz=#common degree11 neighbors and a_hz=m_h+c_hz. Choose per h a z minimizing c_hz, denote a_h. Then

    sum_h a_h <= m+(1/3)sum_root t(t−1)
              <= m+(4/3)x
              <= (4/3)(12−2b+y).

Write b_h=#shared edges incident to h, hence sum_h b_h<=2b. Combining

    sum_h(2a_h+b_h) <= 32+(8/3)y−(10/3)b <36.

All quantities integer, so for at least one ordered pair h,z with chosen minimal c_hz,

    2a_hz+b_h <=8.                         (1)

Fix these h,z, abbreviate a. Take T=all degree11 neighbors of h not adjacent z. Cardinality |T|=q_h+9−a. Need retain >=q_h for common-color high-degree removal, so allowed trim L<=9−a (MULTI_LABEL_GALLAI_ROOT_BATCH §2).

**Sharper component bound from facial geometry.** In the cyclic link around h in each planar triangulation, separators are its neighbors NOT in T, exactly the other three highs, degree12 neighbors, and common roots with z. Across both page link cycles, count separator occurrences s<=3+a+b_h (a shared separator adds one). Vertex z occurs on at least one page link. Its predecessor and successor there are both adjacent to z in that page, by face triangles with edge hz, hence neither belongs to T. Thus there are at least TWO separator-separator adjacencies along actual link cycles. This holds for any planar triangulation link of length>=3; no assumption of induced cycle in union. If a page had all T vertices in its link, they would induce at least a cycle in G[T], contrary to T forest. Consequently both page links have separators. The number of nonempty T runs on a link is exactly #separator occurrences minus #consecutive separator-separator adjacencies; formula also gives zero if link has no T at all. Each run is connected by actual link edges. Every T vertex belongs to some run. Therefore

    #components of G[T] <= total runs <= 1+a+b_h.      (2)

Any tree with perfect matching needs at most one leaf deletion to destroy matchability, and any other tree no deletions. Trim every matched component accordingly. Loss L<=#components. By (1) and (2):

    L <= 1+a+b_h <= 9−a.

Hence retained degree11 D has all components without whole-block partition and >=q_h neighbors of h. In G−D h now degree<=12; three other highs seed singleton classes, z first. Each original low boundary ordinary degree<=11 and can be forbidden first color; h can also be forbidden it even if current degree12 because adjacent to every high seed and loses all three neighbors (vertex-specific degree budget). Exact class construction + BK supplies proper 11-coloring of G−D with first color absent from entire N(D). Thus every retained tree has degree lists with common available color, and cannot lock without perfect matching. They all color, contradiction. QED.

## Stronger actual component-count formula and extremal budgets

Even when T not a forest, the separator formula is valid with at most +1 for a page with all T link vertices (there is at least one separator overall because z neighbor). If s entries and e_SS consecutive separator adjacencies, components<=s−e_SS+[#all-T pages]. In the chosen page containing z, two SS guaranteed. May count more via other highs' face thirds.

If y=0 and b=0, then at least one h,z has a<=4. Equality case all h have min a>=4 forces m=0, x=12, and every multiple-contact root has t=4; exactly FOUR roots adjacent to all four highs, all other roots unique-high, no degree12 neighbor of any high. Indeed equality needed in all sum bounds (m+4x/3<=16). For this extremal case T_hz excludes the four multi roots; ALL high separators have both adjacent link vertices outside T (any facial third touching two highs must be another high or multi-root). If one page link is all T, other has all seven separators (3 highs +4 multi), and e_SS>=4: three high positions each incident to two SS edges, in a cycle of length>=7 these six incidences can share at most two edges between high positions. Thus at most 7−4=3 T runs on other page, plus one all-T cycle component. If that component has a leaf-block trim cost<=2 (e.g. odd-cycle leaf, triangle or edge) and remaining components trees, then L<=2+3=5=9−a and still pays. Do not infer arbitrary cyclic T components have such small cost: an all-T page link may lie in a larger clique block, and multiple runs may form packed clique-chain components.

The important new remaining distinction is **not increasing graph order**: must handle genuine cyclic/clique-block Gallai root configurations, or many high-free roots. Forest alone is now excluded in broad four-high case. Next combine exact block-mask coloring, high cone capacity/representative profiles and facial separator count for packed non-tree components; use weighted leaf-block trim costs rather than generic order scans. H not K4 and large y still open. Universal upper bound remains 12.

## Extension: no repeated high incidence and no large clique root blocks

**Theorem.** In four-high K4 hypothetical G, suppose every degree11 root has at most ONE high neighbor (x=0, possibly y high-free), and all blocks of the induced degree11 Gallai graph are edges, triangles or odd cycles (in particular no clique block of order>=4). If

    3y−4b <4,

then G cannot be a counterexample. In particular when every root has exactly ONE high neighbor, this excludes all such Gallai root graphs of arbitrary order, allowing odd-cycle and triangle blocks, not just forests. 

Proof: for high h, T=all its degree11 neighbors (none touches another high z). Let m_h=#degree12 neighbors, and b_{h,S}=#shared edges from h to degree12 neighbors. Across page link cycles other high separators total H_occ=3+#shared high-high edges incident h, nonhigh separators m_h+b_{h,S}. Every high separator has BOTH adjacent link positions outside T: face triangle with h and that high cannot have a T root (unique high h). Thus e_SS>=H_occ, by counting high incidences twice and each SS edge at most twice. If both link pages include some separator, T-run count<=m_h+b_{h,S}. If one page all T, all high separators on other page; unless that other page consists ENTIRELY of highs, e_SS>=H_occ+1 because some high-to-nonhigh SS adjacency exists along its cyclic link. (Count 2H_occ high incidences; an SS edge touching just one high contributes an extra half; number such transitions >=2.) This offsets the extra all-T run component. In exceptional case other page all high separators, m_h=0 and T lies in single connected cyclic-link component (all roots in one run); handle separately. Thus except exceptional case C_count<=m_h+b_{h,S}.

Since root blocks only edges, triangles or odd cycles, every packed T-component can be trimmed at cost<=2 by Gallai lemma. Need L<=9−m_h; suffice 3m_h+2b_{h,S}<=9. Globally sum_h m_h=12−2b+y (since x=0), and sum_h b_{h,S}<=b (each shared high-to-degree12 edge counted at only high endpoint). Therefore

    sum_h(3m_h+2b_{h,S}) <=36−4b+3y <40.

At least one h has integer 3m_h+2b_{h,S}<=9. If exceptional all-high page, m_h=0, C_count=1, L<=2<=9 automatically. Otherwise loss bound 2(m_h+b_{h,S})<=9−m_h. Delete retained roots; h loses >=q_h, exact common reserved class z avoids all D, h's seed adjacency supports exclusion even at degree12. Contradiction as previous theorem. QED.

This extension shows the next all-size distinction explicitly: if all roots have exactly one high neighbor, any surviving four-high construction requires a **K4 or larger clique block in the low11 Gallai root graph** (rather than just irregularity/odd-cycle blocks). With small y and shared b condition same. If repeated high incidences x>0, face thirds may be roots with two high neighbors, weakening separator-run bound; handle via actual transition counts below.

For arbitrary repeated incidences and T_hz (exclude z-neighbor roots), let p be #link adjacency pairs between a high separator and a T vertex, H_occ number of high separator occurrences, S_low=m_h+c_hz plus shared nonhigh separator incidences. Then e_SS >= ceil(H_occ−p/2). If high positions form r_H runs (on cycles not all-high), more exactly e_SS >= H_occ+r_H−p (HH edges H_occ−r_H, high-to-other-separator transitions 2r_H−p). Apply each page separately, handling all-high cycles exactly. Thus component bound can be improved using actual p rather than only z's two forced separator adjacencies. p comes exclusively from root facial triangles touching TWO highs and can be charged to repeated root-high contact surplus x. Need establish aggregate weighted trim bounds without assuming every such triangle's face positions independent. No universal proof yet.

## Large clique leaf-block bridge (hybrid trim and exact masks)

When x=0, T all degree11 neighbors of chosen h are adjacent to no other high, so every component may use ANY of the three singleton high seed classes for its designated absent/partial color. As in previous run bound, for b=0 and m_h<=3 there are at most m_h components (except all-high page, one component), independently of q. Therefore there are at most three components to handle. For each nonpartitioned component use one common label. For any partitioned component whose leaf trim is cheap, trim it as before. For a remaining expensive component (leaf clique K_r, r>=4), true-twin spare lemma implies private vertices of that endblock cannot all have identical external neighborhoods (r4 private triple plus low11 attachment; r>=5 at least four private twins; if whole block clique r>=4 then all twins size>=4). Since h their only high neighbor, asymmetric exterior vertex u is ordinary. If u misses at least one other high, assign its compatible reserved label EXACTLY to u on this component's boundary; absence at one private vertex and presence at another contradicts canonical bad equal-list block. This pays that expensive component **without trimming**.

Concrete all-order sufficient condition: if a selected h with m_h<=3, b_h=0, and at most3 T-components admits such asymmetric representatives for its expensive partitioned components which can be assigned DISTINCT compatible seed labels, trim the other matched/packed components at cost<=2 each (if chosen cheap). With <=3 comps, total loss<=6<=9−m_h; h current<=12. Use MULTI_LABEL_GALLAI_ROOT_BATCH exact masks, assigning nonpartitioned/trimmed components any label not blocked by selected representatives (if <=2 reps, an unused label suffices; if 3 reps there are no other components). Each ordinary boundary forbids at most one label per D-component it touches, within its degree-loss budget; h sees all seeds, unrestricted forbidden labels. Selected reps distinct colors need not be independent across colors. All components pay. If the same representative yields unequal private-neighbor mask in two expensive components, can instead assign their same exact label, avoiding redundant representatives. These are explicit finite local mask conditions on components, not a bound on total vertices.

In particular if there is at most ONE expensive component and at least one high-compatible asymmetric ordinary boundary vertex for one expensive leaf block, h pays (others cheap trim <=4). If every expensive component has a rep avoiding all three other highs, distinct labels possible even if reps adjacent; if at most two expensive comps each has a rep avoiding >=2 seed labels, choose distinct by Hall. With x=0 low11 asymmetric reps are compatible (see at most one high); an incompatible rep must be degree12 adjacent ALL THREE remaining highs, consuming three of global m<=12−2b+y. Single-label reps must see two other highs. The key bottleneck is forcing sufficient compatible representatives or handling the concentrated degree12 high-saturated boundary. No assumption they exist merely from asymmetry.
