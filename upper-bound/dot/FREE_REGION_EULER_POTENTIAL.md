# Spare-color boundary theorem and Euler-defect potential for free-region growth

30 Dec 2026, 03:00 UTC. Unconditional, arbitrary order. Links the full-payment closure mechanism directly to the chromatic number of its exterior, even in cases where all scalar affine invariants become neutral. Builds on [ARBITRARY_INTERFACE_PROFILE_GLUING.md](ARBITRARY_INTERFACE_PROFILE_GLUING.md), [MULTIPROFILE_MACRO_PACKING.md](MULTIPROFILE_MACRO_PACKING.md), and [BOOTSTRAP_DEFICIT_BARRIER.md](BOOTSTRAP_DEFICIT_BARRIER.md).

## 1. Boundary clique necessity with one spare color

Let G be hypothetical minimum biplanar non-11-colorable graph, and D a full-payment region: its list lower bounds are b_v=11−d_G(v)+d_D(v), and every list assignment of sizes≥b_v with one strict extra at ANY vertex extends to D. In every proper 11-coloring of H=G−D, each v∈D has pairwise differently colored exterior neighbors; otherwise its actual list has an extra (number of distinct excluded colors lower than its cut degree) and extends. This fact uses actual full payment, not any special profile.

If H is 10-colorable, use a 10-coloring with spare eleventh label. For any v∈D, any nonadjacent pair in N_H(v) could simultaneously recolor to that spare, creating a duplicate; contradiction. Hence EVERY exterior neighbor set N_H(v) is a clique. Since v itself adjacent to that clique and K9 forbidden in biplanar G, d_H(v)≤7. Thus

    d_D(v) >= d_G(v)−7 >=4  at every v∈D.

If v and all its exterior neighbors are original low vertices, the repository no-low-K8 improves cut bound to 6, internal degree≥5 or6 depending original degree. No hypothesis on the order, high degree distribution or profile rank. In particular any full-payment region with e(D)<2|D| (internal average degree<4) MUST leave an 11-chromatic exterior. This remains true when the s-functional of every preserved affine profile vanished and the earlier nonzero-total-weight invariant could not establish exterior χ=11.

More generally if H is r-colorable with r≤10, clique bound max r applies as well (but biplanar ≤7 stronger for r≥7). If a hypothetical closure leaves a low-only exterior of Δ≤11, then conditional BK with original no-low-K8 guarantees χ≤10 (use BK at degree11), so this creates a contradiction for positive-potential full-payment regions. This particular corollary uses BK; the boundary theorem does not.

## 2. Exact growth potential and universal chromatic obstruction

Write Euler defect δ_D=sum_{v∈D}(12−d_G(v)), and Φ(D)=2|D|−e_G(D). For singleton original degree11 root, clean even wheel, and saturated (q+1)-fan macro, one checks exactly Φ(D)=δ_D+1 (δ_D=1, Φ=2 for all these seeds). The uniform six-rim triangulated cone has Φ=14−15=−1, so not this seed type; keep its separate offset.

When a tight nonneutral gateway u is absorbed, its number of contacts k=d_G(u)−10, so

    Φ(D+u)−Φ(D)=2−k=12−d_G(u)=δ_u.

Thus offset Φ−δ preserved THROUGH ARBITRARY LENGTH of tight affine growth, with any degrees/signs. When joining two disjoint full-payment regions across K actual edges,

    Φ(A∪B)=Φ(A)+Φ(B)−K,
    δ_(A∪B)=δ_A+δ_B.

Single-edge gluing preserves offset +1 if both initially +1; arbitrary multi-contact merging loses K−1 offset. Absorbing a slack gateway with k>d−10 (possible only if fully neutral in current profiles), if a full-payment extension is established, loses exactly k−(d−10) extra offset. Accordingly for any region grown/merged from these offset+1 seeds in a rooted merge history,

    Φ(D)=δ_D+1−C,

where C is sum of extra bridge contacts (K−1) and extra neutral-growth contacts beyond tight threshold. An enlarged low11 neutral wheel gate k3 costs2, for example. All quantities are actual graph degrees; no coloring order bound.

Therefore in a critical G, any such region with δ_D≥C necessarily leaves an 11-chromatic exterior by the boundary theorem. This is now an explicit global **obstruction budget**: if exterior ≤10-colorable then C≥δ_D+1. For a region swallowing all original degree11 roots and all highs, δ_D=24+2b (Euler shared-edge deficit), hence it must have incurred at least 25+2b excess contacts if its exterior is 10-colorable. More generally each additional source root raises the excess-contact budget by one unless a high of corresponding degree excess was absorbed.

The central occurrence gap can be posed concretely: construct a full-payment region with enough original source defect relative to these counted excess contacts to make its remaining exterior 10-colorable; or show excess contacts necessarily furnish a reducible interaction by the multi-profile interface column rigidity. Arbitrary growth/merge is allowed, and the potential measures exactly what must be controlled. This is not yet an unavoidability proof, since there may be 11-chromatic residual cores and many costly neutral/multi-contact merges.


## 3. Stronger conditional high-removal target: bipolar exterior highs suffice

Assume BK9 (the owner-authorized preprint assumption; conditional). Let H=G−D where original high vertices remaining in H induce a 2-colorable graph (possibly empty, with arbitrary high degrees). For ANY independent set I⊂V(H), extend it to a maximal independent set S_1 of H. Partition remaining original highs into two independent classes, extend them successively to maximal independent sets S_2,S_3 of the remaining graph. All original highs are gone after three sets, and every remaining ordinary low vertex loses at least one neighbor per set (maximality in successive graphs). Remaining graph has Δ≤9, no K9, so BK9 gives 8-coloring. Color the three sets with distinct reserved colors. This is an 11-coloring of H in which all of I has one color. (If a set is empty because nothing remains, simply leave its color unused.)

Therefore full-payment region D in an actual counterexample with **bipartite remaining high graph** has every exterior neighborhood a clique by the same duplicate argument as §1. We do NOT need H itself 10-colorable or to remove all highs; arbitrary highs in two independent classes suffice. Thus any full-payment region built with Φ(D)=δ_D+1−C>0 that leaves bipartite high exterior contradicts minimality, conditional only on BK9. In particular it is enough to cover a high odd-cycle transversal of G[high] with a tight-grown/merged region retaining nonnegative original defect minus extra-contact cost.

For a 3-colorable high exterior, the same conclusion for a particular independent I holds if one of the three high color classes can be combined with I (no adjacency conflict), then extend this union first, and the other two successively. Hence in a counterexample with 3-colorable exterior highs and full-payment D, **every nonadjacent pair in any exterior neighborhood of D must collectively meet all three high color classes in their high neighborhood**, for every fixed 3-coloring of exterior highs, or else the above forced equality pays D. This is a new global high-color coverage condition and might charge high contacts of an otherwise low boundary. These are conditional high-removal targets; no assumption that such D has been forced in arbitrary G.
