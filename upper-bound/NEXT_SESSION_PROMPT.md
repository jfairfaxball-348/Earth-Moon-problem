# Prompt for the next upper-bound session

*Written 23 December 2026, updated 26 December. It replaces the October prompt in [authoritative/](../authoritative/README.md). Update it, or replace it, at the end of each session.*

> **Draft.** The computation behind Theorem 16 is still running. Until it is complete, everything here about K₈s of low vertices, and what follows from it for 4-colourable high vertices, is only a conjecture.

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
4. upper-bound/high-degree/no-low-k8/README.md (the newest and largest proof)
5. upper-bound/routes-to-nine/README.md (why 11 first)

What remains: a biplanar graph G that needs 12 colours, with as few vertices as possible and, among these, with as MANY edges as possible. It is 12-critical with average degree below 12, every degree is at least 11, and at least 24 vertices have degree 11. Call a vertex high if its degree is at least 13, low otherwise. Let H be the graph on the high vertices. H is not 3-colourable. If H has exactly four vertices, they are mutually adjacent and one has degree at least 16. If H has exactly five, one has degree at least 15.

What the last session found, not using the preprint: G has no K8 of low vertices (Theorem 16, a hand proof with a computation of several hours). So if H is 4-colourable, however large, G contains an unknown 8-critical graph F. F consists of low vertices, has maximum degree 8 and at least 17 vertices, and is not C5[K3]. Nobody knows such a graph. If H has at most nine vertices, G contains an irregular F (degrees 7 and 8 both occur), and Rabern conjectured in 2012 that no irregular one exists (arXiv:1209.3646, Conjecture 4.5).

If H consists of five mutually adjacent vertices, G contains for each of them, w, two overlapping 8-critical graphs with no high vertex except perhaps w, and one of these graphs has a low vertex of degree 8 (Theorem 18). The same holds for some w if there is a sixth high vertex that is not adjacent to all five.

A. Check the proof of Theorem 16 in upper-bound/high-degree/no-low-k8/README.md, as a referee would: Lemmas 1 to 6, facts F1 to F16, rules 1 to 4, and whether check_k8.cpp does what they say. Nobody has reviewed it. Then check Theorems 17 and 18 in FOUR_HIGH_VERTICES.md.
B. Exclude F inside G. This would settle every 4-colourable H. Start with four high vertices: then every vertex of degree 11 lies in an irregular F, and G has two different graphs F that overlap (Theorem 17). Two ways in, only begun, are in FOUR_HIGH_VERTICES.md. Proposition 19: exchanges of the one uncoloured vertex get stuck only at vertices of degree 12 with high neighbours. Lemma 20: if the four sets leave as few edges as possible, every vertex with eight neighbours in the rest lies in a K5 or in a tree with at least four edges to high vertices. For four high vertices it would be enough to show that there are many such edges.
C. Take five mutually adjacent high vertices, one of degree 15 or more. This is the smallest H that is not 4-colourable. By Theorem 18 it is enough to exclude, for one of them, the graphs F1 described there. Start with the known ones that contain w: K1 v C5[3,2,3,3,2], and C5[K3] with one high vertex.
D. If this resists, take the next H that are not 4-colourable: six mutually adjacent high vertices, seven with a K5 among them, and the join of K2 and a five-cycle. With seven the count in the proof of Theorem 18 is too weak. One tool may be a version of Theorem 16 for a K8 with one high vertex, where this vertex is kept and only the other seven are deleted.

Known dead ends:
- Edge counting with "no K9" cannot prove even 10 colours (upper-bound/routes-to-nine/README.md).
- H that is 3-colourable is already settled. So are a K8 or C5[K3] on low vertices and the chain of four K4s. Do not redo them.
- Removing three sets cannot settle four high vertices by itself: there is a biplanar graph with largest degree 19 where no choice works.
- Degrees alone do not decide what is left after three sets: a biplanar graph on 23 vertices needs nine colours although its only two vertices of degree 10 or more are not adjacent (Proposition 14).
- Removing four sets that contain all high vertices always ends at an unknown F. It needs something new about F.

Rules:
- Separate what is proved, computer-checked, imported, conditional and conjectured. Call nothing reviewed unless someone independent reviewed it.
- Check arXiv and rStation before claiming anything is new, and credit what you use.
- Keep checking scripts to about a minute each and commit them with the result.
- Update upper-bound/NEXT_TARGET.md, shared/MASTER_FINDINGS.md and this prompt at the end. Commit and push to your session branch, then tell me in plain language what changed and what is still open.
```
