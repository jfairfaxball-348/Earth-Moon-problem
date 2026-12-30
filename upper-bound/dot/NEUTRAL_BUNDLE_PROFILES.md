# Neutral wheel bundle profile spaces and low-root absorption

30 Dec 2026, 02:49 UTC. Extends [NEUTRAL_WHEEL_GATEWAYS.md](NEUTRAL_WHEEL_GATEWAYS.md) and [MULTIPROFILE_MACRO_PACKING.md](MULTIPROFILE_MACRO_PACKING.md). Actual list identities, unconditional. Addresses the previously missing nonzero activity at neutral bundle vertices.

## 1. Overlapping bundle edges: all vertices have active profiles

Use notation of NEUTRAL_WHEEL_GATEWAYS: clean wheel with arbitrary neutral low≤12 connector family B, groups X_e on adjacent rim edges, group size k_e; if two distinct bundle edges overlap then every group is an isolated clique of original degree12 with identical list U_e of size k_e+1, and the enlarged region is full-payment everywhere. In any lock, use formal palette vector Z_e for each rim edge: for bundled edge Z_e=U_e vector; for an unbundled edge Z_e is its one residual edge color indicator. These vectors are disjoint-support color palettes. The AUGMENTED (before group coloring) lists satisfy exactly

    L_x = sum_e Z_e,
    L_v = Z_(left edge) + Z_(right edge),
    L_u = Z_e  for u∈X_e.

Consequently ANY real vertex profile p solving the linear constraints

    p_x + p_v + p_w + sum_{u∈X_e} p_u = 0   for EVERY rim edge e=vw

(with empty group sum0) is an exact necessary affine lock. Profiles include the two parity profiles of the original wheel (zero on B). The remaining linear constraints on total bundle weights g_e=sum_{u∈X_e}p_u amount just to the alternating sum sum_e (−1)^e g_e=0 for even rim; then solve p_w=−p_x−p_v−g_e round the cycle. Since at least two distinct bundle edges in this case, each bundle vertex can receive a nonzero coefficient: prescribe its coefficient1 and compensate on another bundle edge, choose arbitrary p_x and initial rim value, solve the recurrence. Others in same bundle can also use difference profiles (identical lists).

Thus unlike the old scalar signed profile, **every bundle vertex is active in some actual affine profile**. Full payment already proved from overlapping edge geometry, so all nonzero tight gateway growth applies even at these neutral bundles. Profile dimension exactly |B|+1 when ≥1 bundle edge (one alternating constraint on |B| bundle coordinates, plus free center and one free rim initial). This is arbitrary-order profile-space classification; it does not require ℓ or total B bounded.

## 2. Neutral low11 gateway alone: genuine full-payment enlargement

Let u have original degree11 and exactly center+adjacent two rim contacts, the previously neutral triple. Before coloring u, |L(u)|≥3 and each contacted rim list size≥3. If union W+u locks, all lists tight at W, and every u color appears at both rim contact lists (otherwise extra pays). Thus |L(u)|=3 and both augmented rim-contact lists equal L(u). After choosing any color they leave identical two-lists, forcing doubled matching lock. Any extra at u (>=4 colors) pays; extra at W pays as before. Hence this enlarged region is full-payment at every vertex. Exact identities L_u=L_rim1=L_rim2 produce two profiles u+1/rim_i−1, as well as the two wheel parity profiles extended by zeros at u. All original-low roots here are active, despite neutral aggregate of u in both original parity profiles. This is a distinct way to merge two degree11 sources without a nonneutral interface.

## 3. General disjoint matching groups containing an original degree11 vertex

If group unions U_e have size k_e+1, all their vertices original degree12 clique by earlier lemma. Thus if any B vertex original11, at least one group has |U_e|≥k_e+2, forcing doubled matching lock, so all bundle edges disjoint and every group has exactly k_e+2 colors (its two leftover shared rim colors in lock). All groups mutually palette-disjoint. Their augmented rim pair lists are exactly U_e. For u in a group X_e, if it has s≥1 nonneighbors inside group, then list size at least k_e+1−s (d12) or k_e+2−s (d11), and union of lists of its s nonneighbors at least s+1 disjoint from its own. Since |U_e|=k_e+2, this rules out any nonneighbor for degree11 u. Consequently every original11 u is universal in its group, has list equal U_e, and has no neighbors in B outside group (would force extra). Its list equals both augmented rim pair lists and thus it is active in independent profile differences. Extra at any such u pays union, while extra at a degree12 group member need not (old sharpness example). For a degree12 group member with nonneighbors, equality must hold in both estimates; it has no B neighbor outside group, its list exactly k_e+1−s, and complement of its list in U_e is the union of its nonneighbors' lists. These are necessary matching-group constraints at any order (palette bounds k_e≤9, not an assumption on whole graph).

Next: treat disjoint matching groups as partial-payment regions (all W and low11 vertices active, degree12 neutral vertices possibly slack-insensitive), leverage low-root incidence and page contraction to force overlapping bundles or enough nonneutral gateways. For arbitrary mixed-page affine growth, fully neutral connector contact vectors belong to nullspace of all profile identities rather than one scalar; need use this algebra and source-count unavoidability. No universal bound yet.
