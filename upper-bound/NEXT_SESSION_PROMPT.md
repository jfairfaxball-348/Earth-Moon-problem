# Prompt for the next upper-bound session

*Written 23 December 2026 and updated the same evening, after the session that wrote [four high vertices](high-degree/FOUR_HIGH.md). It replaces the October prompt in [authoritative/](../authoritative/README.md). Update it, or replace it, at the end of each session.*

```text
Work on the upper bound of the Earth–Moon problem in this repository. Do not run a search for a 10-colour graph: that runs separately on my laptop. Leave the branches moulding-windows-launch and claude/clever-gates-bd0d20 alone.

Goal: prove that 11 colours always suffice.

Work on these assumptions:
- The answer is 9.
- The Borodin–Kostochka preprint arXiv:2612.33470 is correct. Do not spend time checking it. So every biplanar graph with maximum degree at most 12 is 11-colourable, and that case is closed. Label any result that uses it "conditional on the preprint".

Read first:
1. upper-bound/NEXT_TARGET.md (what remains and the order of work)
2. upper-bound/delta-twelve/BK_PREPRINT.md (how the preprint closes maximum degree 12)
3. upper-bound/high-degree/README.md and upper-bound/high-degree/FOUR_HIGH.md (what is settled for degree 13 and above, and where the method stops)
4. upper-bound/routes-to-nine/README.md (why 11 first)

What remains: a smallest biplanar graph G that needs 12 colours. It is 12-critical with average degree below 12, every degree is at least 11, and at least 24 vertices have degree 11. Call a vertex high if its degree is at least 13. The high vertices cannot be 3-coloured among themselves. There are at least five of them, or exactly four that are mutually adjacent, at least three of degree 14 or more and one of degree 15 or more.

The method so far: remove three independent sets, each maximal in what is left, so that every remaining vertex has degree at most 9. The preprint then gives 8 colours, 11 in total. A high vertex of degree d must be removed or lose at least d - 9 neighbours. This alone cannot finish: four mutually adjacent high vertices of degree 31 joined to seven disjoint K4s defeat it, and that configuration is biplanar (FOUR_HIGH.md, Section 3).

A fourth set does more (FOUR_HIGH.md, Section 4, not conditional). If removing one high vertex leaves the rest 3-colourable, then four independent sets leave a graph F of maximum degree 8 with no K8, and G is 11-colourable unless F needs 8 colours.

A. Check the proofs in upper-bound/high-degree/FOUR_HIGH.md. They are new and unreviewed. Check the claim in Section 4 that the two-clique list lemma of agent-4/K8_OVERLAP_EXTERIOR_RIGIDITY.md needs only degrees at most 12 on the two K8s.
B. The degree-8 question. Choose the four sets so that F is 7-colourable. Use that every vertex of F has degree 11 or 12 in G and a neighbour in each set, so vertices can be swapped between F and the sets. Start with Catlin's C5[K3] as the 8-chromatic part of F.
C. Use criticality against the K4 v 7K4 pattern: can a 12-critical biplanar graph contain four mutually adjacent high vertices whose other neighbours all lie in disjoint K4s? Then find the smallest pattern that three sets cannot handle. None below hub degree 31 has been found.
D. Five mutually adjacent high vertices (K5), and high vertices whose 4-colourings have no one-vertex class. The linking lemma takes one vertex, so Section 4 does not cover these yet.

Known dead ends:
- Edge counting with "no K9" cannot prove even 10 colours (upper-bound/routes-to-nine/README.md).
- Vertices of high degree that are 3-colourable among themselves are already settled. Do not redo that case.
- Three independent sets chosen only from the neighbourhoods of the high vertices: K4 v 7K4 defeats them. Any new argument must use criticality, the rest of the graph, or a fourth set.

Rules:
- Separate what is proved, computer-checked, imported, conditional and conjectured. Call nothing reviewed unless someone independent reviewed it.
- Check arXiv and rStation before claiming anything is new, and credit what you use.
- Keep checking scripts to about a minute each and commit them with the result.
- Update upper-bound/NEXT_TARGET.md, shared/MASTER_FINDINGS.md and this prompt at the end. Commit and push to your session branch, then tell me in plain language what changed and what is still open.
```
