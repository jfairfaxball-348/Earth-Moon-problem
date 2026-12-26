# High-degree vertices must need four colours among themselves

*23 December 2026. **Conditional on the [preprint](../delta-twelve/BK_PREPRINT.md)** claiming the Borodin–Kostochka conjecture. Hand proofs, not independently reviewed. The proved interval stays 9 ≤ χ₂ ≤ 12.*

The only thing used from the preprint is its degree-9 case, (BK9): a graph with maximum degree at most 9 and no K₉ is 8-colourable.

## Theorem

> Let j ≥ 0 and let G be biplanar. If the vertices of degree at least 10 + j induce a j-colourable graph, then G is (8 + j)-colourable.

*Proof.* Let C₁, …, C_j be the colour classes of the high vertices.
1. Let I₁ be a maximal independent set of G containing C₁. In G − I₁, let I₂ be a maximal independent set containing C₂ − I₁. Continue to I_j.
2. Every high vertex has now been removed.
3. A remaining vertex had degree at most 9 + j. It has a neighbour in each I_i, since it was present when I_i was chosen as maximal. So its degree is now at most 9.
4. What is left is biplanar, so it has no K₉, and (BK9) colours it with 8 colours. The sets I₁, …, I_j use j more. ∎

## What it says about each target

| A biplanar graph needing | must contain, among its vertices of degree at least | a subgraph with chromatic number at least |
| --- | ---: | --- |
| 12 colours | 13 | 4 |
| 11 colours | 12 | 3 (an odd cycle) |
| 10 colours | 11 | 2 (two adjacent vertices) |

So one vertex of degree 13, or any number of high-degree vertices whose graph is 3-colourable, cannot force 12 colours, however large their degrees.

## The first case beyond it

> **Proposition.** If G is biplanar and has exactly four vertices of degree above 12, all of degree 13, then G is 11-colourable.

*Proof.* By the theorem we may assume the four, a, b, c and d, are mutually adjacent. It is enough to find three successive maximal independent sets after which each of the four is removed or has lost at least four neighbours. All other vertices lose at least three, so the maximum degree is then at most 9.
- *Some other neighbour x of d is not adjacent to one of a, b, c, say a.* Take I₁ containing a and x, I₂ containing b, and I₃ containing c. Then d has lost a, x, b and c. By symmetry the same works with any of the four in place of d.
- *Otherwise* a, b, c and d have the same ten other neighbours. These are not all mutually adjacent, as G has no K₉. Let x and y be two that are not. Take I₁ containing x and y, I₂ containing a, and I₃ containing b. Then c and d have each lost x, y, a and b. ∎

**So a biplanar graph needing 12 colours has at least five vertices of degree 13 or more, or exactly four that are mutually adjacent with one of degree at least 14.** [The second note](FOUR_HIGH_VERTICES.md) raises 14 to 16, and shows that if there are exactly five, one of them has degree at least 15.

## What is left

In general, 11 colours suffice if there are three disjoint independent sets, chosen one after another and each maximal in what remains, after which every vertex has degree at most 9. A vertex of degree d ≥ 13 must be removed or lose at least d − 9 neighbours. The open problem is to find such sets when the high vertices need four or more colours among themselves.

> **Draft.** The computation behind Theorem 16 is still running. Until it is complete, everything here about K₈s of low vertices, and what follows from it for 4-colourable high vertices, is only a conjecture.

[The second note](FOUR_HIGH_VERTICES.md) shows how far this goes for four and five high vertices. It also removes four sets instead of three, without using the preprint. This covers high vertices that are 4-colourable among themselves, and one obstacle is left: an 8-critical graph with maximum degree 8 other than C₅[K₃]. None is known. With at most eight high vertices there would even be an irregular one, and Rabern conjectured in 2012 that no irregular one exists. The smallest case that is not 4-colourable, five mutually adjacent high vertices, is reduced to [another kind of 8-critical graph](FOUR_HIGH_VERTICES.md#theorem-18).

A second obstacle, a K₈ of vertices of degree at most 12, is excluded in [a separate note](no-low-k8/README.md) with a large computation.
