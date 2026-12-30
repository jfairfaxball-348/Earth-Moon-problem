# Geometric source charge on a Gallai annihilation frontier

30 Dec 2026. Unconditional all-order local geometry, derived after FULL_GALLAI_ANNIHILATION_BARRIER. Purpose: make the remaining arbitrary-length Gallai paths pay in roots swallowed by future quotient or actual high contacts; no generic graph-order scan.

Assume D contains no original highs, H=G−D. At maximal preserving stall with singleton greedy gate u, all other eligible vertices have current degree11. An original low eligible v≠u is either original degree11 with NO D contact (a source root) or original degree12 with exactly ONE D neighbor d(v). Define v CLEAN if it is the latter and has no original high neighbor in H (since D has no highs, equivalently no high neighbor in G). Let F be the entire eligible induced graph, a Gallai forest under the full-barrier hypothesis.

## 1. Clean degree-2 runs all see one original low anchor

For any clean v, choose a page T containing vd(v). The predecessor and successor of d(v) in v's cyclic link are two DISTINCT neighbors w1,w2 of v, and facial triangles give both a T-edge to d(v). They cannot be in D (v has just one D neighbor), cannot be original highs (v clean), so are original low exterior vertices touching D. Thus both are eligible. In particular a clean v has F-degree>=2: every F leaf or isolated vertex is a source root, original high, high-neighbor low, or exceptional u.

If clean v has F-degree exactly2, its two F-neighbors are precisely these w1,w2, both linked to d(v) in that same page. Any such neighbor w which is also clean has d(w)=d(v) by uniqueness. Consequently every connected run of clean F-degree2 vertices shares one d∈D, and its adjacent endpoints also adjacent d if present. For open path run of k vertices with distinct endpoints,

    k+2 <= d_G(d) <= 12, hence k<=10.

If d has a neighbor in D, improve k<=9. A closed entire degree2 component has length<=12 (and is odd by Gallai). In edge-disjoint completed pages, all D spokes and run edges stay in SAME page along clean run: every clean degree2 vertex's two F-edges lie in its D-edge page, so adjacent clean vertices force page consistency. Since other-page minimum degree3, d has page degree<=9. Thus open run k<=7, full clean cycle length<=9. No bound asserted for good-run vertices with higher F-degree. No restriction on sizes of D or outside graph.

## 2. Long leaf odd-cycle blocks must spend high/root breaks

Let B be leaf odd-cycle block of F, length L>=5; all its private vertices are F-degree2. Let b count its private vertices that are NOT clean (including u if private); the single attachment cutvertex is counted as an additional break. With b+1 breaks there are at most b+1 maximal clean runs along rim. If run endpoints distinct, each <=10 (<=7 edge-disjoint). If just one break total, the clean path wraps from and to same cutvertex; all L rim vertices then adjacent same low anchor, so L<=12 (<=9 edge-disjoint). Thus in general

    L <= 11(b+1)+1,  or L <= 8(b+1)+1 in edge-disjoint pages.

Each nonclean private ordinary vertex is either an original degree11 root or has some high neighbor; if original high charge it as high. In the maximal singleton-gate case roots outside D have no D touches except u if root. Leaf-block private sets disjoint in F, so long odd-cycle branches must supply proportionally many such actual source/high breakpoints, not merely arbitrary path length. This is useful because when quotient peeling activates a whole branch it swallows these roots and high contacts.

More explicitly if a leaf odd-cycle has NO private root, no original high and no private vertex with high neighbor, it is a bounded clean wheel rather than an unrestricted obstruction: all private vertices share one anchor d and cutvertex also adjacent d, L<=12/9. In a single full clean odd-cycle component analogous statement holds without cut. This is a mathematically bounded local subcase of an arbitrary-size argument, not increasing tested orders.

## 3. Entire arbitrarily large eligible tree components are charged

Let F0 be a nontrivial TREE connected component (all blocks bridges), r=#nonclean vertices including any exceptional u. All leaves nonclean, so r>=2. Mark all nonclean vertices and every clean vertex of F-degree>=3. Standard tree degree identity bounds count of latter by #leaves−2<=r−2. Thus #marked m<=2r−2. Suppress each maximal clean degree2 run between marked vertices to one edge of a tree on m vertices. Every suppressed edge contained at most10 such clean run vertices by §1 (or <=7 edge-disjoint). Therefore

    |F0| <= m + 10(m−1) <= 22r−32,
    |F0| <= m + 7(m−1) <= 16r−23  [edge-disjoint].

A one-vertex tree is itself nonclean by §1. Thus an unbounded tree frontier cannot avoid unboundedly many source roots or high contacts. More generally any tree skeleton between non-tree Gallai blocks enjoys the same run bound charging its marked block-attachment vertices as additional breaks. Do not claim whole arbitrary Gallai forest has this linear charge without accounting for larger clique blocks.

## 4. Payoff target

At the full Gallai barrier, quotient selecting a pair of terminals in different branches peels ENTIRE branches anticomplete to ports (FULL_GALLAI_ANNIHILATION_BARRIER §5). This charge shows when such branches are long trees or long leaf cycles, peeling them necessarily spends actual roots/high incidences, the terms in BOOTSTRAP_DEFICIT_BARRIER and TWIN_STALL_ROOT_SUBSIDY. Remaining large unrestricted obstructions must use numerous nontrivial clique blocks or many short clean wheels, rather than unbounded sterile degree2 paths. Need now derive a global root/anchor charge for those clique blocks and guarantee enough branch peeling relative to surviving high/root budget. Universal upper bound still12.
