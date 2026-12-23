# Prompt for the next upper-bound session

*Written 23 December 2026. It replaces the October prompt in [authoritative/](../authoritative/README.md). Update it, or replace it, at the end of each session.*

```text
Work on the upper bound of the Earth–Moon problem in this repository. Do not run a search for a 10-colour graph: that runs separately on my laptop. Leave the branches moulding-windows-launch and claude/clever-gates-bd0d20 alone.

Goal: prove that 11 colours always suffice.

Work on these assumptions:
- The answer is 9.
- The Borodin–Kostochka preprint arXiv:2612.33470 is correct. Do not spend time checking it. So every biplanar graph with maximum degree at most 12 is 11-colourable, and that case is closed. Label any result that uses it "conditional on the preprint".

Read first:
1. upper-bound/NEXT_TARGET.md (what remains and the order of work)
2. upper-bound/delta-twelve/BK_PREPRINT.md (how the preprint closes maximum degree 12)
3. upper-bound/high-degree/README.md (what is already settled for degree 13 and above)
4. upper-bound/routes-to-nine/README.md (why 11 first)

What remains: a smallest biplanar graph G that needs 12 colours. It is 12-critical with average degree below 12, every degree is at least 11, and at least 24 vertices have degree 11. Call a vertex high if its degree is at least 13. The high vertices cannot be 3-coloured among themselves. There are at least five of them, or exactly four that are mutually adjacent with one of degree at least 14.

The method so far: remove three independent sets, each maximal in what is left, so that every remaining vertex has degree at most 9. The preprint then gives 8 colours, 11 in total. A high vertex of degree d must be removed or lose at least d - 9 neighbours.

A. Check the proofs in upper-bound/high-degree/README.md. They are short and new.
B. Settle four mutually adjacent high vertices with one of degree 14 or more, then five high vertices.
C. Settle the case where the high vertices are 4-colourable among themselves, for any number of them. Use the average degree below 12, criticality and the two planar layers.
D. If this resists, describe the smallest configuration where no choice of three independent sets works. Then try other tools: the last section of upper-bound/NEXT_TARGET.md, or the preprint's own method.

Known dead ends:
- Edge counting with "no K9" cannot prove even 10 colours (upper-bound/routes-to-nine/README.md).
- Vertices of high degree that are 3-colourable among themselves are already settled. Do not redo that case.

Rules:
- Separate what is proved, computer-checked, imported, conditional and conjectured. Call nothing reviewed unless someone independent reviewed it.
- Check arXiv and rStation before claiming anything is new, and credit what you use.
- Keep checking scripts to about a minute each and commit them with the result.
- Update upper-bound/NEXT_TARGET.md, shared/MASTER_FINDINGS.md and this prompt at the end. Commit and push to your session branch, then tell me in plain language what changed and what is still open.
```
