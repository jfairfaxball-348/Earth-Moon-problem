# Any representative from each full four-list Gallai lock can be activated independently

30 Dec 2026. H4-colorable original high graph; use 7+3+1 optimum as in DEGREE_LIST_MAX_COLOR_CLASS. All true combined four-list bad low components D are Gallai with full residual degree4, original d12, exactly8 neighbors in high-free S; exactly one small-palette bad component per D. Fixed high labels and S held throughout. No new finite-order assumption.

## 1. Full component mobility is simultaneous across distinct locks

For ANY chosen v in D there is a sequence of zero-cost switches B<->C carrying the unique bad component in D to a component containing v. Follow a low path in D from any original bad vertex. At each step the current bad vertex and its same-small-palette low neighbors are in the same bad component; switching it to the opposite small palette forces destination component to be bad, containing all its opposite-small-palette low neighbors. (Minimum total b, old component repaired, no other old bad touched.) Thus one can activate the next path vertex. Every switch leaves S and high labels fixed, changes ONLY low palette memberships within D, and preserves min Phi and total b. Since D is connected, every vertex is reachable; then switch that vertex once more if necessary to put it in EITHER desired small palette while it is bad.

Choose one representative from EVERY true bad D, arbitrarily. Perform these sequences independently in their disjoint low components, with no low adjacency between distinct D and high labels fixed. The resulting partition is minimum Phi/min-b in which each chosen representative lies in the unique bad small component of its own D. It need not satisfy earlier optional tie-breaks, but nothing below uses those. Moving all selected representatives to S would repair every other part; actual 7colorability of S+I is the only remaining problem. Thus the representative choice is from the ENTIRE original Gallai component, not just one or two currently defective vertices in singleton palette. No assumption that a joint choice automatically works.

## 2. Saturated S neighbors cannot touch different true locks

Let u in S have d_S(u)=7. If it neighbors any v in any D, activate v as bad. Its unique forbidden palette is S and move cost1; if u is original root11, or u has zero cost into v's current small palette, exchanging the two adjacent vertices would cost<0. Hence u must be d12 and v's palette is u's own UNIQUE forbidden destination.

If u neighbors v,w in DISTINCT true bad components, activate both at once by §1. Saturated adjacency forces both their small palettes to equal u's UNIQUE forbidden destination; they are nonadjacent because distinct D. Flip both v,w into S and u into their palette: individual costs1 each, subtract4 for the two cross edges, total−1. Contradiction. Hence every saturated S vertex has neighbors in at most ONE full Gallai lock (not just one chosen representative). Saturated S neighbors of ANY individual v in D form a clique of order<=6 by analogous triple flip, no-low-K8. Therefore analytical single insertion works for EVERY possible representative.

For u unsaturated d_S=7−s, choose arbitrary distinct D with a neighbor of u and activate one such neighbor from each. We may choose their small palettes ALL equal (either B or C), by §1. Flip u to that small palette and those m neighbors to S. Since all selected low vertices independent, cost is m*1 + (d_dest(u)-r_dest+s) −2m. At Phi minimum some destination among B,C has excess bounded by its average: their sum d_G(u)−11+s = s+epsilon (epsilon=0 root,1 d12). Initial partition after activation may depend on chosen palette, so cannot blindly choose the smaller excess after fixing all representatives to the same dest. Instead use direct TWO-palette partition of D? Safe inequality for an arbitrary fixed activated assignment into dest j is

    m <= s + (d_j(u)-r_j).

Additionally activating all m vertices into j forces d_j(u)>=m. If u can be put in a state where opposite excess small, this may sharpen representative packing capacity. The earlier 7+4 bound m<=2s+epsilon holds if starting from that two-palette global minimum; do not assert the same by summing two different 7+3+1 optima.

## 3. Exact c-block maximum independent quotas (canonical bad lists)

For a true bad Gallai component D, canonical degree-list assignment is union of block palettes, pairwise disjoint at each shared cut vertex. For distinguished c, c-containing blocks are vertex-disjoint (cannot share c at a cut vertex). Eligible vertices E_c are exactly the union of their vertex sets. The maximum independent size in D[E_c] equals sum of independence numbers of its c-blocks (1 for a clique, floor(length/2) for an odd cycle).

Upper bound immediate by restricting to these disjoint blocks. To achieve simultaneously, root the block-cut tree at any block. Whenever a c-block is encountered, choose a maximum independent set in it avoiding its ancestor cut vertex if necessary (every clique or odd cycle admits a maximum independent set excluding any specified vertex). Non-c blocks can create adjacency among cut vertices owned by c-blocks: traverse from root, and in each descendant c-block exclude its unique ancestor articulation regardless, unless already selected as part of the same c-block (then not new). In more detail, for every eligible vertex selected in a c-block, any edge to eligible vertex of a different c-block lies in a non-c block; at least one of these two c-blocks is in a descendant branch through its own ancestor cut vertex, excluded by this rule. Thus no cross conflicts. Root may be chosen at a given c-block, and its maximum independent set may be specified arbitrarily; descendants avoid their ancestor cuts. In particular any eligible vertex can appear or be absent in an optimum maximum c-class.

This quota statement is an alternative constructive reason for maximum-class flexibility on canonical Gallai locks. It alone does not prescribe the unique bad edge's endpoint; full mobility in §1 supplies that.

## 4. Consequence for simultaneous repair

We can now choose at will from each TRUE residual Gallai component, retain min-Phi proof properties at all chosen vertices, and saturated S contact sets are localized to a single true lock. The unresolved competition is through unsaturated S vertices and multi-port S connected components. Incidence-forest and cyclic two-port repair theorems give sufficient all-order conditions; need prove a suitable representative selection or stronger joint recoloring. Upper bound remains12.
