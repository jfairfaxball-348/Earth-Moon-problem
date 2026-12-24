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

What remains: a smallest biplanar graph G that needs 12 colours. It is 12-critical with average degree below 12, every degree is at least 11, and at least 24 vertices have degree 11. Call a vertex high if its degree is at least 13, low otherwise. Let H be the graph on the high vertices. H is not 3-colourable. If H has exactly four vertices, they are mutually adjacent and one has degree at least 16. If H has exactly five, one has degree at least 15.

What the last session found, not using the preprint: if H is 4-colourable, then G contains an unknown 8-critical graph F, or a K8 of low vertices with at least 23 edges to H (Theorem 13 of FOUR_HIGH_VERTICES.md). F consists of low vertices, has maximum degree 8 and at least 17 vertices, and is not C5[K3]. Nobody knows such a graph. If H has at most seven vertices, there is always an F. With at most six it is irregular (degrees 7 and 8 both occur), and Rabern conjectured in 2012 that no irregular one exists (arXiv:1209.3646, Conjecture 4.5).

A. Check the new proofs in FOUR_HIGH_VERTICES.md: Lemma 2, Theorem 4, Proposition 5, Theorems 11 to 13 and Proposition 14. Nobody has reviewed them. Compare the theorems of Borodin–Kostochka–Toft and of Haxell with the sources.
B. Take the question in section 4 of that note: is every biplanar graph 8-colourable if its vertices of degree 10 or more are pairwise nonadjacent? A yes settles every case where H is 4-colourable. Start with a single such vertex. Also look for a counterexample. That is a nine-chromatic graph, so it is not the search that runs on my laptop.
C. Exclude F inside G when there are exactly four high vertices. G then contains two such graphs that share at least four vertices (Theorem 6), and every vertex of degree 11 lies in a low K8 or in an irregular F (Theorem 7).
D. Take five mutually adjacent high vertices, one of degree 15 or more. This is the smallest H that is not 4-colourable. Proposition 8 shows how four sets can leave one of them in place.
E. If all that resists, take the low K8 with many edges to H. With eight high vertices, 186 graphs H are left (Theorem 11).

Known dead ends:
- Edge counting with "no K9" cannot prove even 10 colours (upper-bound/routes-to-nine/README.md).
- H that is 3-colourable is already settled. So are C5[K3] on low vertices and the chain of four K4s. Do not redo them.
- Removing three sets cannot settle four high vertices by itself: there is a biplanar graph with largest degree 19 where no choice works.
- Removing four sets that contain all high vertices gets no further than Theorem 13. It needs something new about F or about the K8.

Rules:
- Separate what is proved, computer-checked, imported, conditional and conjectured. Call nothing reviewed unless someone independent reviewed it.
- Check arXiv and rStation before claiming anything is new, and credit what you use.
- Keep checking scripts to about a minute each and commit them with the result.
- Update upper-bound/NEXT_TARGET.md, shared/MASTER_FINDINGS.md and this prompt at the end. Commit and push to your session branch, then tell me in plain language what changed and what is still open.
```
