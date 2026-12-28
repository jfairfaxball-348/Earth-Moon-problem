# Five-vertex overlaps with singleton triple intersections

28 December 2026, 21:53 hourly cycle. **Derived structural lemma, unreviewed.** Extends [DEFERRED_TRIPLE_SEEDS.md](DEFERRED_TRIPLE_SEEDS.md) to a previously open part of the five-overlap regime. No BK9 assumption. As before, the reduction depends on Theorem 16 (no low K8), and the stronger order-17 threshold uses the separate finite exclusions/Catlin exclusion. The order-15 version does not need those finite exclusions. No universal bound improvement is claimed.

## Statement

Let G be the hypothetical smallest edge-maximal non-11-colourable biplanar graph, H its induced high graph, and ℱ the entire family of induced vertex-minimal non-7-colourable low subgraphs of maximum degree at most eight. Let H be 4-colourable. Write q=6|H|−e(H).

Suppose all members of ℱ have order at least 17 and q≤70 (or all have order at least 15 and q≤62). Then at least one of the following holds:

1. distinct members of ℱ overlap in at least **six** vertices;
2. three distinct members of ℱ have at least **two common vertices**;
3. a single fixed member F* has every vertex seeing all four high colours in **every** proper 4-colouring of H.

The third alternative belongs to a fixed pairwise-disjoint family of remaining isolated members, as in the prior notes. Thus it can still be excluded by the forced-difference, singleton-colour and colour-carrier conditions proved previously. If H is 3-colourable, alternatives 1 or 2 hold without any restriction on q (subject to Theorem 16 and order ≥15).

The prior lemma allowed alternative “some pair overlaps in at least five vertices” without further constraints. This new statement resolves the entire case where every pair shares ≤5 and every triple intersection is a singleton or empty. It does not close arbitrary five-overlap patterns.

## 1. Maximal triple matching, with weaker but sufficient seed count

Assume neither 1 nor 2 occurs. Every vertex belongs to at most three members: otherwise take any four members containing x. Every neighbour of x belongs to at most two of these four (condition 2), but the four internal degrees of x sum to at least 28 on at most 12 neighbours. Impossible.

Select an inclusion-maximal matching of triples of members with a common vertex, and denote their unique common vertices by seeds. The triples are disjoint as collections of members; mark all those members hit. Each other vertex belongs to at most two UNHIT members, by maximality. As in the deferred triple lemma, a vertex in an unhit member is unsafe if it belongs to two members of some single marked triple. Otherwise it is safe. No vertex in two unhit members is unsafe, since total membership ≤3. The seeds themselves have exactly three memberships, all hit.

For a seed x, let S,D,E be its neighbour counts belonging to exactly one, exactly two, or zero of its own three members. There are no triple neighbours, since the common intersection is {x}. Its internal degrees sum to at least 21. Hence S+2D≥21 and S+D+E≤12, implying

    S+2E≤3, in particular S+E≤3.

Unlike the overlap-4 proof, some seeds may be adjacent to H or one another. This causes no difficulty: every selected safe representative of an unhit member adjacent to x must lie among the S+E neighbours (the D neighbours are unsafe if in an unhit member). All high vertices and every other seed adjacent to x lie among the E neighbours. Thus once safe representatives are coloured, greedily colour the seeds in arbitrary order: each seed sees at most three coloured neighbours, INCLUDING H and any already coloured seeds. This suffices for four colours.

## 2. A type B isolated remaining member has at least 16 safe pairs

As before, consider an isolated member R of the unhit intersection graph. If it has no unsafe vertex it is type A; otherwise type B. Fix one marked triple M=(F1,F2,F3) associated with an unsafe vertex of R. Each unsafe vertex associated with M is in exactly two of these three members plus R, and each pair represents at most one such vertex by condition 2. Thus these vertices form the edges of a nonempty simple graph J on three vertices. Let l=|E(J)|, d_i its degrees, k_i=|R∩Fi| for d_i>0.

For a nonisolated Fi, 3≤k_i≤5: the lower bound follows from minimum internal degree seven in each member and ambient degree at most twelve. Exactly d_i vertices of R∩Fi are unsafe. Indeed an unsafe vertex there cannot be associated to a different marked triple (that would require ≥4 memberships). All other vertices in that intersection are safe; these safe sets are disjoint for different i. Each safe vertex in R∩Fi has at most k_i−3 neighbours outside R∪Fi, in particular that many high neighbours, hence at least 7−k_i available high colours. This yields at least

    sum_{i:d_i>0} (k_i−d_i)(7−k_i)

safe open pairs in R.

An extra restriction: if ij is an edge of J, k_i and k_j cannot both be three. At the corresponding unsafe vertex v the three internal neighbour sets in R, Fi, Fj have size ≥7, empty triple intersection (condition 2), and union size ≤12, so the sum of pairwise intersection sizes is at least nine by inclusion-exclusion. If k_i=k_j=3 that sum is at most 2+2+4=8. Contradiction.

For d_i=1 the summand is at least eight; for d_i=2 it is at least four, and at least six if k_i≥4. Consequently:
- l=1: two degree-one vertices, ≥16 pairs.
- l=2: path, ≥8+4+8=20 pairs.
- l=3: triangle, at most one k_i=3 (because every pair is an edge), ≥4+6+6=16 pairs.

So every type B part contains ≥16 safe open pairs in every H colouring. [five_overlap_checks.mjs](five_overlap_checks.mjs) enumerates all 158 allowed small parameter cases and reproduces these lower bounds. This check does not substitute for the combinatorial argument above.

## 3. Use Haxell and the original density thresholds

Fix any proper 4-colouring of H. Form the safe open-pair classes of its isolated unhit members, with conflicts between distinct classes for adjacent underlying vertices of equal colour. Every pair has conflict degree ≤5, because its vertex has ≥7 neighbours in its own member and all other classes are disjoint from that member. If an independent transversal exists, select it first and use the pairwise-membership edge-cover lemma (TRIANGLE_OVERLAP_COVER.md, valid for overlaps 3,4,5) for the nonisolated unhit family. All overlap candidates are safe. This pairwise lemma treats the just-selected isolated representatives and H as precoloured, and needs only the unhit membership bound of two (not the original membership bound). Finally colour the deferred seeds by Section 1. The selected vertices and H extend to four maximal independent sets successively; all high vertices and all ℱ members are hit, and the rest has maximum degree at most eight and is 7-colourable. Contradiction.

Thus every H colouring has a total-domination witness for failure of this independent transversal. If there is an empty class take it as the one-part witness. Otherwise use Graf–Haxell Theorem 2: some collection of m parts is totally dominated in its induced conflict graph by ≤2(m−1) pairs. Write a,b for the number of type A and B witness parts and P_A,P_B for their pair counts. Then

    P_A+P_B≤10(a+b−1),
    P_A≤10(a−1)−6b.

In particular a≥1. If a=1 then b=0, P_A=0, so its type A member is fully H-supported for this colouring. Suppose a≥2. Let N be total order of the a type A members, and r_A the number of edges between these members. They are disjoint, and all their vertices are safe. Counting their internal edges by the non-Ore Kostochka–Yancey bound from FIXED_OBSTRUCTION.md, and at least 4N−P_A edges to H, gives

    e(H)+(27N−13a)/7+4N−P_A+r_A≤6(N+h)−12,
    13N−13a−7(P_A−r_A)≤7(q−12).

Dropping r_A and using the pair bound yields

    138a+42b≤7(q−22)  [order ≥17],
    112a+42b≤7(q−22)  [order ≥15].

At the claimed q thresholds this forces a≤2. For a=2, b≤1 from nonnegativity of P_A. The integral non-Ore edge bound yields q≥72−(P_A−r_A) (order ≥17), or q≥64−(P_A−r_A) (order ≥15).

* If b=0, as in the prior lemma the two witness parts must each contain one of the two dominating pairs. If c_i is the number of neighbours across the two parts at its underlying vertex, P_A≤c_1+c_2 and r_A≥c_1+c_2−1. Thus P_A−r_A≤1, contradicting q≤70 or 62.
* **If b=1**, P_A≤4 and the sole B part has ≥16 pairs. It must be dominated from A (there are no conflicts within a part). At least four dominators are needed because three can dominate at most 15 pairs. All four dominators are therefore from A, and every one must itself be dominated by another A pair (total domination). Each can dominate at most four B pairs since its fifth possible conflict is in A. Since ≥16 B pairs must be dominated, each of the four has precisely four distinct B neighbours in the conflict graph and at least one A neighbour. For a fixed colour these five conflict neighbours have distinct underlying vertices, all outside its own member. Its underlying vertex already has ≥7 neighbours in its own member, hence degree exactly 12 and **no high neighbour**. It therefore gives four open pairs in its type A class, all safe. Since P_A≤4, all A pairs must come from this one underlying vertex, and cannot conflict with one another (they are in the same part). This contradicts total domination. This saturation step is what preserves the original threshold despite B's weaker 16-pair bound.

This excludes a≥2; so there is a type A member fully H-supported for each colouring. By the previous disjoint-family density argument there cannot be two different fully supported members even under different colourings (each would have ≥4 high neighbours per vertex, costing q≥72 or 64). Hence a single fixed F* works in every colouring.

If H is 3-colourable, use a proper colouring with the fourth colour empty. Every type A class has at least its order (≥15) open pairs, and every type B class ≥16; conflict degree ≤5, so Haxell gives a transversal without any density restriction. This completes the assertion.

## Next genuine obstacle

The new theorem reduces the all-pairs≤5 case to some three members sharing two or more common vertices. At a seed x of such a group, if T neighbours belong to all three, the analogous incidence count gives S+2E≤3+T. A seed can then see four or more coloured neighbours, so deferred greedy colouring is no longer justified. Also, a vertex can have ≥4 memberships and a pair of matched members can produce ≥2 unsafe vertices in R; the simple-graph count and safe-overlap guarantee need replacing. Do not use the present theorem there without extra assumptions. One intermediate target is max membership three and all triple intersections≤2: in the case a shared pair has both seed candidates with four potentially coloured neighbours, both candidates lie at full degree, have no exterior neighbours and each sees exactly four single-member neighbours. An 8-pair seed class then has conflict degree at most four to safe representatives, suggesting a simultaneous-transversal repair, but this is not yet a proof.

Source ingredients: Graf–Haxell arXiv:1811.02687 Theorem 2, Kostochka–Yancey arXiv:1408.0846 Theorem 6, previous branch reductions and repository Theorem 16. No claim of global novelty.
