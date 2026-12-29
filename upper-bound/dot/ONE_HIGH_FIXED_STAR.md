# Generalized one-high overlap theorem via fixed saturated star

29 Dec 2026 19:20 UTC. **All-order conditional structural extension** of main Theorem18 (repo low-K8 proof conditional, no BK needed). Allows arbitrarily many high vertices subject to q(H) budget. Universal12.

Let H contain a K5, choose w in it such that H−w has a proper 4-colouring. Define q=6|H|−e(H). Let \(\mathcal F\) be the full family of induced 8-critical members avoiding H−w with each low vertex degree≤8, as main Theorem18, and second kind if some low degree8. Suppose no second-kind member shares any LOW vertex with another member. We show:
1. If q≤28, then there exists ONE fixed single/tight star class whose candidates meet every one of four high colour classes in EVERY proper 4-colouring of H−w.
2. If q≤20 this is impossible by density alone, so there must be two members as in main Theorem18 with shared low vertex (overlap≥3). This extends former |H|≤6 regime to arbitrary size with q≤20.
3. For q≤28 the same conclusion holds if either at least three of the K5−w roots can individually become singleton colour classes in H−w (equivalently their deletion is 3-colourable), or H−w has a colour-carrier B as in COLOUR_CARRIER with q(B∪{w})≤20. In particular a single K4 carrier formed by K5−w suffices, no bound on fringe size.
4. If q=29, either same fixed empty class or at least one high colouring has a nonempty-class obstruction of exactly two single/tight classes with exact density saturation, described below. No general exclusion yet.

## Class construction unchanged
Fix any proper 4-colouring of H−w (w sees at least one root of each colour because the other vertices of given K5 form K4). Every first-kind F contains w and has low K7 end, at least six Q vertices adjacent to w, exactly as main Theorem18(1). Build maximal-star minimal cover of these K7s independent of high colouring; single/tight/wide star definitions and wide-star greedy extension in main Theorem18(3),(5) depend only on low degree≤12, w adjacency, and hence remain verbatim with larger H. Second-kind classes as main, all low candidates, no overlaps by assumption. Candidate has at least seven protected neighbours (inside its star/member or w), distinct from other class candidates and H−w. For any candidate v with α(v) open colours, it has at least 4−α(v) high neighbours in H−w, hence its number c(v) of neighbours in other classes satisfies
    c(v) ≤ 12−7−(4−α(v)) = 1+α(v) ≤ 5.   (A)
Across any m single/tight/second-kind classes let P total open pairs and r edges between candidates of distinct classes. The same density calculation as main step4 gives
    P−r ≥ Σ_j charge_j − (q−12),              (B)
where charge e+4c−6v is ≥9 for single/tight. Second-kind without w has stronger charge≥41 by finite lower order23 and non-Ore density. With w, write v low count; v≥9 since v=8 (total9) is impossible for vertex-8-critical noncomplete graph: complement of a 9-vertex non-7-colourable graph cannot contain two disjoint edges or triangle, hence all complement edges incident one vertex, leaving K8 contrary criticality. Thus e(F)≥(27v+7)/7 (ordinary KY), charge e−2v≥ceil((13v+7)/7)≥18. The overlap correction for two tight stars meeting only at noncandidate fringe remains exactly as main proof. 

## Stronger constellation obstruction
Suppose every class nonempty and no IT. Graf–Haxell constellation on m≥2 witness classes, total D consists of m−1 leaves in different classes, ≤m−1 centres, each centre has a leaf. The crucial count:
**All colours used by any open pair in witness classes occur among D leaves.** Each pair needs a same-colour adjacent pair in D by total domination; and every colour of a centre occurs at its leaf. Hence α(v)≤min(4,m−1). From (A) every candidate now has conflict-degree bound Δ_m=min(5,m) to other classes (same underlying colour).
Let N underlying vertices of D, m−1≤N≤2m−2 and N≥2, μ(q') #pairs of D at vertex q', s edges between underlying D vertices in distinct classes. As in main,
    P−r ≤ Σ (μ(q')−1)c(q')+s
        ≤ Δ_m(2(m−1)−N) + min(binomial(N,2), floor(Δ_m N/2)).
Exact max over N:
m2 →1; m3 →7; m4 →15; m5 →26; m6 →35; m≥7 ≤(15/2)(m−1).
For q≤28, every bound STRICTLY below 9m−(q−12) from (B) (m2 lower2, m3 lower11, m4 lower20, m5 lower29, m6 lower38, m≥7 lower9m−16). Thus if all classes nonempty, IT exists, wide-star greedy completes all selections and contradiction. 

Therefore for every proper 4-colouring H−w some empty class exists. Second-kind charge≥18 while q−12≤16 excludes it by (B) m1. Two distinct classes empty under different colourings each have every candidate adjacent to at least four distinct H−w vertices (irrespective of colours). Reapply density calculation of (B) on their union, without referring to a common colouring, yields 18≤q−12≤16, impossible. So exactly one fixed single/tight star class saturated in all colourings. If q≤20 (q−12≤8) no empty star possible in first place. If three roots can be singleton individually, every candidate must adjacent all three; at least five candidates mutually adjacent and adjacent w (single ≥6, tight ≥5), with the roots and w give K9, impossible. 

For carrier B of H−w, by colour-avoiding extension definition, every candidate of fixed star sees all four colours in EVERY B colouring. Count edges on its low star plus B∪{w}. Single y>=6 candidates: charge=21+y+4y−42=5y−21≥9; tight charge≥9 as before. Then q(B∪w)≥12+9=21. Contradiction if q≤20 there. This uses no restriction on high vertices outside carrier.

For q29, (B) and same constellation upper bound exclude m≥3 (smallest remaining margin at m7 =30−q). At m2, require both witness classes charge exactly9 (otherwise P−r>1), P−r=1, N=2, single conflict edge of one colour. All open pairs in both classes use that colour only, all candidates have at least three H−w colours seen and (A) gives c≤2. The induced biplanar subgraph on two class vertex sets plus H is density-saturated (both planar layers triangulations). This two-star exceptional case is not resolved. If all colourings have empty class, fixed-star argument continues for q29 because q−12=17<18.

This extends main Theorem18's small-high case without assuming |H|≤6, but requires q bound and either q≤20 or colour-support exclusion. Larger q, H with no suitable w, and elimination of overlapping second-kind members remain open. No universal result.
