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
