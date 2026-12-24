# Prompt for the next upper-bound session

*Written 23 December 2026, updated 24 December. It replaces the October prompt in [authoritative/](../authoritative/README.md). Update it, or replace it, at the end of each session.*

```text
Work on the upper bound of the Earth–Moon problem in this repository. Do not run a search for a 10-colour graph: that runs separately on my laptop. Leave the branches moulding-windows-launch and claude/clever-gates-bd0d20 alone.

Goal: prove that 11 colours always suffice.

Work on these assumptions:
- The answer is 9.
- The Borodin–Kostochka preprint arXiv:2612.33470 is correct. Do not spend time checking it. So every biplanar graph with maximum degree at most 12 is 11-colourable, and that case is closed. Label any result that uses it "conditional on the preprint".

Read first:
1. upper-bound/NEXT_TARGET.md (what remains and the order of work)
2. upper-bound/delta-twelve/BK_PREPRINT.md (how the preprint closes maximum degree 12)
3. upper-bound/high-degree/FOUR_HIGH_VERTICES.md (what is known for degree 13 and above), after the short upper-bound/high-degree/README.md
4. upper-bound/routes-to-nine/README.md (why 11 first)

What remains: a smallest biplanar graph G that needs 12 colours. It is 12-critical with average degree below 12, every degree is at least 11, and at least 24 vertices have degree 11. Call a vertex high if its degree is at least 13, low otherwise. The high vertices cannot be 3-coloured among themselves. If there are exactly four, they are mutually adjacent and one has degree at least 16. If there are exactly five, one has degree at least 15.

The new handle: if there are at most six high vertices and no five of them are mutually adjacent, then G contains an irregular 8-critical graph F of low vertices with maximum degree 8 (Theorem 4 of FOUR_HIGH_VERTICES.md, not using the preprint). Irregular means that its degrees, 7 and 8, both occur. Nobody knows such a graph, and Rabern conjectured in 2012 that there is none (arXiv:1209.3646, Conjecture 4.5). F has at least 17 vertices.

A. Check Lemma 2, Theorem 4 and Proposition 6 of FOUR_HIGH_VERTICES.md. They are short, new, and nobody has reviewed them. Compare the statement of the Borodin–Kostochka–Toft theorem with the source.
B. Exclude irregular F, in general or inside G. Regular graphs are already dealt with, so look at the vertices of degree 7 in F. Try exchanging a vertex of degree 8 in F with its only neighbour in one of the four removed sets, and follow the graphs F that arise.
C. If B resists, take five mutually adjacent high vertices, one of degree 15 or more. Proposition 6 shows how four sets can leave one of them in place.
D. Then two disjoint K4s of high vertices. Try to exclude the chain of four K4s, each joined to the next, with the high ones at the ends (Proposition 7).

Known dead ends:
- Edge counting with "no K9" cannot prove even 10 colours (upper-bound/routes-to-nine/README.md).
- Vertices of high degree that are 3-colourable among themselves are already settled. Do not redo that case.
- Removing three sets cannot settle four high vertices by itself: there is a biplanar graph with largest degree 19 where no choice works.
- Removing four sets that contain all high vertices cannot get past the chain of four K4s.

Rules:
- Separate what is proved, computer-checked, imported, conditional and conjectured. Call nothing reviewed unless someone independent reviewed it.
- Check arXiv and rStation before claiming anything is new, and credit what you use.
- Keep checking scripts to about a minute each and commit them with the result.
- Update upper-bound/NEXT_TARGET.md, shared/MASTER_FINDINGS.md and this prompt at the end. Commit and push to your session branch, then tell me in plain language what changed and what is still open.
```
