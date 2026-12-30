# Two-high page barrier for nonzero-total stationary free closures

30 Dec 2026. Unconditional geometric lemma plus conditional BK9 incidence consequences (ARBITRARY_REGION_ROOT_SUBSIDY §9–10). No graph-order restriction. Improves earlier single-high contact necessity for terminal free closure.

## 1. Every nontrivial page component needs TWO distinct exterior highs

In a completed spherical triangulation T of hypothetical minimum biplanar G, let D be any proper nonempty vertex set with nonempty exterior, such that every original ordinary exterior vertex (degree<=12) has at most ONE G-neighbor in D. This is true for a stationary ordinary free closure (current degree>=11), degree11 exterior actually has zero. Let C be a component of T[D] of size>=2. Suppose |V(G)−D|>=2.

Then C must contact at least TWO distinct exterior original high vertices IN THIS SAME PAGE.

Proof: each vertex v∈C has at least one C-neighbor. If v has any ordinary exterior T-neighbor u, the cyclic link of v includes C vertices and ordinary exterior vertices. No such two positions may be consecutive: their face with v gives ordinary exterior u two D neighbors. The two transitions between these types around a cyclic link must therefore pass through distinct separating neighbor vertices. They cannot be another D component (any D-neighbor of v lies in C), nor ordinary exterior; they are distinct exterior highs touching C on that page. If C touches at most one high in this page, no v∈C can have any ordinary exterior neighbor there. Then N_T(C) is contained in at most one vertex (the touched high), contradiction to connectivity/3-connectivity of spherical triangulation with at least two vertices outside D. Done.

This statement does not need criticality, any profile, or BK; it also applies if D is disconnected in a page. Contrast the earlier no-high barrier, which only forced one contact. It fails if there is exactly one vertex outside D (the saturated link cone), excluded explicitly.

## 2. Stronger critical degree capacities for stationary D without highs in K4 case

Let G original high graph K4, S=m+x=12−2b+y<=26. Let D be stationary actual partial-payment free closure containing no original high, with some nonzero-total profile. Stationarity gives D anticomplete to all outside degree11 roots. ARBITRARY_REGION_ROOT_SUBSIDY §9 applies with T empty: if ANY high h current<=12, the remaining three high seeds yield contradiction (using incomplete extra seed if current12). Thus in a counterexample every high current>=13:

    number of G-contacts from h to D <= q_h−1,   q_h=d_G(h)−12.

In particular every degree13 high has ZERO contacts, and a degree14 high at most1. Combine with §1: each nontrivial page component needs at least two DISTINCT highs among those with q_h>=2.

Consequences, independent of order:
* If at most ONE of the four highs has original degree>=14, no such stationary nonzero-total D with an internal edge in either completed page exists.
* In edge-disjoint completed triangulations, if D has nontrivial components in BOTH pages, at least four high-page contact incidences are necessary. Each h can contribute to at most min(2,q_h−1) pages, so
      sum_h min(2,q_h−1) >= 4.
  If exactly two highs have q>=2, BOTH must have q>=3 (original degree>=15); a high of degree14 cannot serve both pages from just one edge. If three eligible highs, at least one q>=3. Shared edges can pay one extra page contact, so the edge-disjoint form must not extrapolate to shared-edge cases.
* More generally let C_nontriv be total number of nontrivial components across the two page restrictions. Every such component requires two high contacts, and an actual high-to-D edge lies in just one component per page. Hence
      2 C_nontriv <= sum_h(q_h−1) + s_cut,H = Q−4+s_cut,H,
  with s_cut,H shared high-to-D edges. This is a global component-capacity bound for arbitrary-size D, not just the number of pages touched.

For m<=29 but S>26, ARBITRARY_REGION_ROOT_SUBSIDY §6 still excludes current<=11, giving slightly weaker per-high capacity k_h<=q_h, and the same geometric argument with that bound.

## 3. Next use and limitation

Seek to force a nonzero-total free closure from a clean wheel or weighted defect to reach one of the forbidden high patterns. Under S<=26 and four-high configurations with one large high, a stationary nonzero-total region containing any layer edge CANNOT occur. Therefore a root-only AT growth that retains nonzero total must continue or absorb high (where existing small-surplus no-boundary results apply), rather than stall. The unsolved obstruction is actual annihilation of all nonzero-total profiles before stationarity or high absorption; this file does not assume those invariants persist. General high graph with larger t can use §1 directly, but needs analogous degree-capacity constraints from a suitable high cover. Universal bound remains12.
