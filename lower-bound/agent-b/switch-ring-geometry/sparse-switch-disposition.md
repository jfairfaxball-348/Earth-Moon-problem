# Ring-relevant sparse switch disposition

A sparse matching switch here means a matching switch with at most 6n−14 edges (deficit at least two), retaining the no-certified-spoke restriction from the owner’s finite census. The exact odd-ring class sharing only p,q and their edge is closed by the [two-spoke restoration theorem](detached-boundary.md), **regardless of the geometry of any standalone switch below**.

## Through order 15: no drawable sparse spokeless switch

- At order 12 the unique abstract spokeless graph has 59 edges and deficit one. At order 13 all 19 rooted types are nonbiplanar, including the four with deficit at least two (see the [labelled census and geometry audit](spokeless/README.md)).
- At order 14 the sparse threshold is m≤70. The exact 341-type census has 52 graphs in this range, and every one has the independently replayed deletion certificate: an induced nonbiplanar order-13 type, or an induced Euler violation. The two deletion-minimal unresolved order-14 targets both have 72 edges and are **out of scope for sparse rings**. Their bounded standalone split status need not be settled to reach the sparse conclusion.
- For a minimum-order biplanar sparse spokeless switch of order at least 15, an old nonanchor deletion that drops the complement matching preserves sparsity: δ(G−v)=δ(G)+deg(v)−6 and deg(v)≥n−9≥6 because the complement is triangle-free and the graph is K9-free. This preserves all marked switch conditions by the ordinary matching-deletion argument. Thus the minimum sparse case obeys the [factor-critical core reduction](spokeless/minimal-profiles.md), just like the unrestricted minimum drawable case. All eight deletion-minimal order-15 types have 77 or 78 edges, exceeding the sparse cap 76. No sparse drawable example exists through order 15.

## Higher orders: combinatorial survivors, not splits

The accompanying plain JSON gives explicit sparse abstract switches at orders 16, 17 and 18. Their old complements consist of isolated vertices plus a blow-up of C5 by independent sets of sizes respectively (1,1,1,5,5), (2,2,2,4,5) and (2,2,2,5,6). The anchors are two isolates at order 16; the isolate and one site of the last part at order 17; and two sites of the last part at order 18. In each case every old independent eight-set contains both anchors, as seen by maximizing the sums of two nonconsecutive part sizes. The actual matchings, empty Tutte–Berge barriers, and proper nine-words for both anchor choices are included and checked independently.

| order | edges | deficit |
| ---: | ---: | ---: |
| 16 | 81 | 3 |
| 17 | 88 | 2 |
| 18 | 91 | 5 |

No order-19 abstract case exists by the already checked degree certificate. No explicit split is claimed for any of the three higher controls, and this is not an exhaustive higher-order **standalone** geometry census. Further standalone cases cannot change the theorem about common-two-anchor odd rings; retire that ring line rather than spending a split budget on known-irrelevant saturated modules. Reopen only for a genuinely different overlap or forcing mechanism.
