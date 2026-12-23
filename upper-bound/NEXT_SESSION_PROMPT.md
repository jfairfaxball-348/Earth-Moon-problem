# Prompt for the next upper-bound session

*Written 23 December 2026. It replaces the October prompt in [authoritative/](../authoritative/README.md). Update it, or replace it, at the end of each session.*

```text
Work on the upper bound of the Earth–Moon problem in this repository. Do not run a search for a 10-colour graph: that runs separately on my laptop.

Working assumption: the answer is 9. Current target: every biplanar graph with maximum degree at most 12 is 11-colourable. This is a special case and will not by itself lower the general bound of 12.

Read first:
1. upper-bound/NEXT_TARGET.md (the plan, what is proved, what is open)
2. upper-bound/agent-4/FIRST_STAGE_K8_HITTING.md (step 2, proved)
3. upper-bound/agent-4/RESIDUAL_K7_FOREST.md (step 4)
4. upper-bound/agent-4/MATCHING_MATROID_CONFLICT_BOUND.md (step 5, partial)
5. upper-bound/low-k8/README.md and upper-bound/delta-twelve/README.md. If they are not on main, read them with: git fetch origin claude/awesome-hopper-ykr58u, then git show FETCH_HEAD:<path>

Do, in this order:
A. Check step 4 line by line. Compare it with Proposition 5 of https://rstation.ai/problems/earth_moon/papers/98. Record any gap, and repair it if you can. If it cannot be repaired, stop and tell me.
B. Attack step 5 in its simplest open case: the graph H left after the first stage is 11-critical with maximum degree 11 and no K8, and all its K7s are disjoint. Show that some independent set meets every K7. A failure needs at least five K7s and at least four vertices whose neighbours outside their own K7 all lie in other K7s.
C. Use facts that step 5 has not used yet: every vertex of H has a neighbour in the removed set; that set can be chosen in many ways; and G can be taken as a smallest counterexample, which restricts its K8s (item 5 above). H itself is not a smallest counterexample, so those restrictions apply to G, not to H.
D. If B resists, look for the smallest configuration that survives every known restriction, and say exactly what it is. That is a useful result too.

Known dead ends:
- The planar argument of step 2 fails for K7s. Paper 98 has a 15-vertex example. Criticality must be used.
- Edge counting with "no K9" cannot prove even 10 colours (upper-bound/routes-to-nine/README.md).

Rules:
- Separate what is proved, computer-checked, imported and conjectured. Call nothing reviewed unless someone independent reviewed it.
- Check rStation and arXiv for new work on step 5 before claiming anything is new, and credit it.
- Keep checking scripts to about a minute each and commit them with the result.
- Update upper-bound/NEXT_TARGET.md, shared/MASTER_FINDINGS.md and this prompt at the end. Commit and push to your session branch, then tell me in plain language what changed and what is still open.
```
