# Prompt for the next upper-bound session

*Written 23 December 2026. It replaces the October prompt in [authoritative/](../authoritative/README.md). Update it, or replace it, at the end of each session.*

```text
Work on the upper bound of the Earth–Moon problem in this repository. Do not run a search for a 10-colour graph: that runs separately on my laptop. Leave the branches moulding-windows-launch and claude/clever-gates-bd0d20 alone.

Working assumption: the answer is 9. Current goal: prove that 11 colours always suffice.

Read first:
1. upper-bound/NEXT_TARGET.md (the decision this session makes, and the fallback plan)
2. upper-bound/delta-twelve/BK_PREPRINT.md (what the preprint would give and what was checked)
3. upper-bound/routes-to-nine/README.md (why 11 first)

A. Check the preprint. arXiv:2612.33470 claims the Borodin–Kostochka conjecture. If its degree-9 case is right, every biplanar graph with maximum degree at most 12 is 11-colourable.
   - First look for a newer version, a withdrawal, or public comments.
   - Then check the degree-9 proof (Sections 2 to 8) from scratch. Do not rely on our earlier reading. Try to break it: test each lemma at its boundary cases, and look hardest at Lemma 3.4 and Lemma 8.4, where the author used ChatGPT.
   - Find exactly where the proof uses degree 9, since the statement is false at degree 8 (Catlin's graph).
   - Record the verdict lemma by lemma: checked, not checked, or gap. Finding no gap is not the same as proved. Say so.

B. If no gap is found, move to vertices of degree 13 or more, labelling results that depend on the preprint as conditional.
   - Write down what a smallest biplanar graph needing 12 colours must look like: average degree below 12, minimum degree 11, at least 24 vertices of degree 11, and some vertex of degree at least 13.
   - Start with the smallest case: exactly one vertex of degree 13 and all others of degree 11 or 12. Try to colour it with 11, or say exactly what blocks it.
   - Then see which existing tools allow high degrees (last section of NEXT_TARGET.md), and whether the preprint's method can be adapted.

C. If there is a gap that cannot be repaired, tell me, then go back to the plan in NEXT_TARGET.md: check step 4 line by line, then attack step 5 with all K7s disjoint.

Known dead ends:
- Edge counting with "no K9" cannot prove even 10 colours (upper-bound/routes-to-nine/README.md).
- The planar argument that hits every K8 fails for K7s (upper-bound/agent-4/FIRST_STAGE_K8_HITTING.md).
- The merge rules alone cannot remove a lone K8 (upper-bound/delta-twelve/README.md, section 5).

Rules:
- Separate what is proved, computer-checked, imported, conditional and conjectured. Call nothing reviewed unless someone independent reviewed it.
- Check arXiv and rStation before claiming anything is new, and credit what you use.
- Keep checking scripts to about a minute each and commit them with the result.
- Update upper-bound/NEXT_TARGET.md, shared/MASTER_FINDINGS.md and this prompt at the end. Commit and push to your session branch, then tell me in plain language what changed and what is still open.
```
