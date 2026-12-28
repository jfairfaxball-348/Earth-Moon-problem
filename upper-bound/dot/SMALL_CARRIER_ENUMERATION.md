# Exact small-carrier reduction for the fixed fully supported obstruction

28 December 2026, 22:53 research cycle. **Necessary conditions, derived plus independently replayed finite enumeration.** No claim of a universal improvement. This targets alternative F* from [FIVE_OVERLAP_SINGLETON_TRIPLES.md](FIVE_OVERLAP_SINGLETON_TRIPLES.md), not its unresolved large overlaps. No BK preprint is used. For order≥17 use the repository's preceding finite exclusions; the weaker order≥15 statement needs only Theorem 16 and the non-Ore density bound as previously recorded.

## 1. An immediate uniform exclusion for small carriers

Let B be the colour carrier from [COLOUR_CARRIER.md](COLOUR_CARRIER.md): the union of the 4-chromatic components of the 3-core of H. The carrier property implies every vertex of F* sees all four colours in every proper 4-colouring of B. All vertices of B have internal degree≥3. Hence q(B)=6|B|−e(B)≤(9/2)|B|. The earlier density inequality gives q(B)≥42 if |F*|≥17, or q(B)≥38 if |F*|≥15.

Consequently the fixed obstruction is **impossible for every |B|≤9 in the order-17 regime, and every |B|≤8 in the order-15 regime**, irrespective of the number of other high vertices. In particular with ≤9 high vertices in the order-17 regime, the five-overlap/singleton-triple lemma (whose q(H) condition is automatic for h≤9) forces either an overlap≥6 or three members sharing at least two vertices. This does not eliminate those latter two alternatives.

## 2. Support-mask density strengthening

For a 4-colourable high graph B, call a vertex subset S a supporting mask if every proper 4-colouring uses all four colours on S. Compute M4, M5, the families of supporting masks of size exactly four and five. A vertex of F* of internal degree eight has exactly four neighbours in B (and no others outside F*), so its neighbour mask belongs to M4. A vertex of internal degree seven has four or five neighbours in B, so its mask belongs to M4∪M5.

Put n=|F*|, d=number of degree-eight vertices, f=e(F*)=(7n+d)/2. The non-Ore critical edge bound 7f≥27n−13 implies d>0 in these order ranges. Hence M4 must be nonempty. For EVERY U⊆B let

    l8(U)=min{|S∩U|:S∈M4},
    l7(U)=min{|S∩U|:S∈M4∪M5}.

Then the density bound on F*∪U yields the necessary inequality

    12+f−6n+l8(U)d+l7(U)(n−d) ≤ 6|U|−e(B[U]).

This uses a potentially different high subset for each constraint and does not assume that all low vertices have the same support. At U=B, 12+f−2n≤q(B), so 13n≤7q(B)−71. Thus the possible integer profiles (n,d) form a bounded set for each B. The method excludes some cases not covered by merely examining a single high colour class or the forced-difference graph.

## 3. Exact enumeration of next carrier sizes

For order≥15 and |B|=9, min degree three and q(B)≥38 imply 14≤e(B)≤16. For order≥17 and |B|=10, min degree three and q(B)≥42 imply 15≤e(B)≤18. We enumerated ALL unlabeled simple graphs in these edge/degree ranges with nauty geng 2.8.9 (including disconnected graphs and graphs not actually 4-chromatic carriers, a safe overenumeration).

Primary [support_bound.cpp](support_bound.cpp) enumerates canonical proper 4-colour partitions, intersects the supporting masks across all colourings, then applies the inequality above for all high subsets and all integer degree profiles. Excluding non-4-colourable graphs or graphs with no M4 is sound. Independent [support_check.cpp](support_check.cpp) computes possible fourth colour classes instead: I is a possible colour class iff I is independent and there exists a disjoint independent J with B−(I∪J) bipartite. A mask supports all colours exactly when it meets EVERY possible fourth class (including the empty class when B is 3-colourable). It then checks each profile directly against the density inequality. The two implementations gave byte-identical normalized graph/profile lists.

| B order | F min order | generated | survived necessary inequalities | surviving profiles |
|---|---:|---:|---:|---:|
| 9 | 15 | 1,695 | 3 | 4 |
| 10 | 17 | 22,526 | 8 | 9 |

Explicit lists (graph6, n:d):

    HCdcrHd 15:7,15:9
    HCdcrJd 15:7
    HQhTQjg 15:7

    I?aKZ`p[W 17:9
    I?ouPjILO 17:9
    ICOcaOc~w 17:9
    ICOcaQuZW 17:9
    ICOccdkZG 17:9,17:11
    ICOccdkzG 17:9
    ICOcbZQZO 17:9
    ICQRChiYg 17:9

These graphs merely pass necessary conditions, NOT constructions of F* or counterexamples. Notice every order-10 survivor forces exactly 17 vertices of F*; every order-9 survivor forces exactly 15. When e(B)=18 and n=17,d=9, e(F*)=64 and q(B)=42, so F*∪B has 150 edges on 27 vertices, exactly the biplanar density bound. BOTH layers restricted to this induced subgraph are triangulations. Moreover every F* vertex has exactly four neighbours in B. There is no excess support within B. A degree-eight vertex has no further neighbours outside F*∪B; a degree-seven vertex may have one such neighbour (high or low). For e(B)=17 the density slack is at most one; the d=11 profile has zero slack.

A separate Python script [joint_support.py](joint_support.py) re-enumerates supporting masks in each survivor, removes size-five masks containing a size-four mask, and enumerates aggregate integer mask multiplicities respecting every subset density bound and degree profile. All 13 surviving profiles admit multiplicities, so this does NOT further exclude them. There are no inclusion-minimal size-five masks in any survivor. In ten of the eleven survivors every size-four mask is an actual K4; the sole exception ICQRChiYg has one additional implicit forced-difference mask (integer bitmask 788), which even occurs in a feasible aggregate solution. Thus every F* vertex must see a literal high K4 except in that one exceptional graph, where the additional mask is possible. The explicit mask/edge test in the replay verifies this distinction. This is a small, concrete planarity bottleneck, rather than a general colouring question.

## 4. Reproduce

Official nauty release used: https://pallini.di.uniroma1.it/nauty2_8_9.tar.gz . Extract, run ./configure and make -j4 geng. Compile the two C++17 files with g++ -O3 -std=c++17. From the nauty directory (replace paths to the executables as needed):

    ./geng -q -d3 9 14:16 | /tmp/support_bound 15 > /tmp/survivors-9-15.txt
    ./geng -q -d3 10 15:18 | /tmp/support_bound 17 > /tmp/survivors-10-17.txt
    ./geng -q -d3 9 14:16 | /tmp/support_check 15 > /tmp/independent-9-15.txt
    ./geng -q -d3 10 15:18 | /tmp/support_check 17 > /tmp/independent-10-17.txt

Normalize the primary output by replacing the text between " e=" and " profiles=" with a single space; diff against the independent output. Both diff commands returned zero. Run the Python script using the concatenated primary output. It uses only the standard library. See [small_carrier_results.txt](small_carrier_results.txt) for precise output. The finite classification relies on geng's exhaustive generation and the two checked algorithms, not an externally reviewed certificate.

## 5. Next directions

Use the ten-carrier cases to derive geometric constraints for a saturated two-triangulation graph F*∪B with every F* vertex joined to a high K4, handling the one additional implicit mask separately. In particular, a high vertex's consecutive low neighbours in each planar triangulation must be adjacent in F*. This gives additional local constraints stronger than whole-subset density. For a larger carrier size, subset-mask filtering may remain practical, but first test whether stronger geometry removes these small survivors. Return to the more fundamental shared-pair triple overlap gap independently; nothing in this enumeration excludes that alternative.

Ingredients: earlier carrier proof and non-Ore Kostochka–Yancey density bound (arXiv:1408.0846). New finite filter and classification are derived here; no global novelty asserted.
