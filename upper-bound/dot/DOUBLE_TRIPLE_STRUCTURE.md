# Structure when all triple intersections have size at most two

28 December 2026, 21:53 hourly cycle. Local combinatorial constraints for next extension of FIVE_OVERLAP_SINGLETON_TRIPLES.md. **Derived, not an all-order exclusion.** Assume ambient low degree ≤12, every member minimum internal degree ≥7, pair intersections ≤5, triple intersections ≤2. No BK9 or Theorem 16 is needed for these local counts.

## Four is the maximum membership, and membership four is rigid

If x belongs to five distinct members, count their incidences on neighbours of x. For each neighbour let c be the number of these five members containing it; pad to 12 neighbours with zeros. The sum of c is at least 35. Every triple of the five members contains x and at most one other vertex, so

    sum binom(c,3) ≤ binom(5,3)=10.

But by convexity on integers (transfer one unit from a larger count to a count at least two smaller, never increasing the binomial sum), the minimum on 12 nonnegative integers summing to 35 is attained at eleven 3's and one 2, giving 11. Larger sums cannot have a smaller minimum. Contradiction. Thus no vertex can belong to five or more members.

If x belongs to four members, let b_i be the count of its neighbours in exactly i of them, padding to 12 if necessary. Then

    sum b_i=12,
    sum i b_i≥28,
    b_3+4b_4≤4.

In particular
    28≤24−2b_0−b_1+b_3+2b_4≤28−2b_0−b_1−2b_4.
Therefore b_0=b_1=b_4=0, b_3=4, b_2=8. Equality means degree exactly 12 and exactly seven neighbours in each member. Padding was unnecessary. Every neighbour belongs to at least two of these four members, and each of the four triples of members has precisely one other common vertex, distinct for every triple. All those four vertices are adjacent to x, and the intersection of all four is exactly {x} (even a non-neighbour in the fourfold intersection would enlarge every triple intersection beyond two).

Label the members 1,2,3,4. Write m_ij for the number of the eight double-membership neighbours belonging to exactly i and j. For every i, there are three triple-membership neighbours in member i, so sum_{j≠i} m_ij=4. A given pair ij has exactly two triple-membership neighbours, and its intersection includes x. Thus m_ij≤2 since pair overlap ≤5. These equations imply opposite edges have equal weight:

    m_12=m_34, m_13=m_24, m_14=m_23.

The opposite-edge triple sums to 4, with entries in {0,1,2}, so up to relabelling it is (0,2,2) or (1,1,2). In the first pattern at least four pair intersections have size exactly five; in the second at least two do. Pair intersection sizes can be larger than the demonstrated lower bound 3+m_ij if there are common non-neighbours of x, but never exceed five.

**Implication for deferred seeds:** a four-membership seed covers four members and is adjacent only to vertices belonging to at least two of those four. If all such vertices that are in unhit members are excluded from later representatives (generalizing unsafe), a four-seed has no coloured neighbours at all, including high vertices or seeds whose member groups are disjoint. Thus its own colour selection is harmless. The open issue is selecting safe representatives for unhit members; the four-membership seed itself is not an obstacle.

## Three memberships with a common pair

For a triple intersection consisting of two vertices {x,y}, suppose the seed has no further membership. If x and y are nonadjacent then each has zero triple neighbours, so each obeys S+2E≤3 as in the singleton case. If adjacent, each has exactly one triple neighbour. The incidence calculation yields S+2E≤4. A seed whose S+E≤3 can be deferred as before. Otherwise S=4 and E=0; in that case 21≤S+2D+3≤21, so x has precisely seven double-membership neighbours, exactly seven neighbours in each of its three members and full degree 12. Its three pairwise double counts are each ≤3 (x,y already use two places in each pair intersection), sum to seven, and hence have unordered pattern (1,3,3) or (2,2,3).

If both seed candidates have S+E=4, both are adjacent, have full degree and have no high neighbours. Relative to any safe representatives outside the seed pair, each has at most four neighbours (the four single-membership neighbours). The eight colour pairs of the seed class would thus satisfy the 2Δ threshold with respect to classes of conflict degree at most four; however other classes can have conflict degree five. This alone does not yield a simultaneous transversal. Nor does it resolve unsafe representatives arising from vertices of membership four.

## Next use

A possible matching strategy is to choose maximal member-disjoint quadruple seeds first and then maximal triple seeds on the remaining family. A vertex shared by two remaining members and unsafe because of belonging to two members of a selected triple (not quadruple) would have four memberships all disjoint from selected quadruple groups, contradicting maximality of the quadruple stage. The analogous obstruction tied to selected quadruple groups is not excluded. Unsafe classes now can be multigraphs on triple groups (two unsafe vertices for one pair), and hypergraphs on quadruple groups. Need a stronger selection lemma or exchange argument; do not infer safe transversal merely from the rigid seed structures.

No claim of global novelty. The equations above are elementary and checked by the exact integer enumeration in [double_triple_checks.mjs](double_triple_checks.mjs).
