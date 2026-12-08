# Agent C — 26/143 weighted quotient closure (8 December 2026)

**The exact labelled 26/143 quotient is nonbiplanar.** This is a finite computational exclusion, not a universal upper bound. The native 32/143 six-way relay and its exact boundary relation survive. No ten-chromatic biplanar witness; established interval remains 9..12.

Input: ../2026-12-08-weighted-quotient-geometry/certificate.json at 29ac67d9421af9ab7557b23b5c31bc7bb09b0d41. Start head f818bb24b86476b304c701db127818f738ae2ef8. Concurrent A/B commits 2623cab and 91f0471 were preserved. New partial split in partial137.json (68+69 edges), verified by NetworkX and direct rotation traversal. Missing (2,8),(4,8),(6,7),(12,21),(16,17),(19,23). LNS: seeds 20261209/10, 35 seconds each, 46,410 and 45,574 steps; 137 at step 43,729 of second run; seed 20261211, 30 seconds, 42,016 steps, no improvement. The exclusion below supersedes this heuristic frontier.

## 1. Separator debt theorem for this labelled graph

A={16,17,19,20,25} induces K5; S={6,10,11,18,23} is completely joined to A, and B=V minus (A union S) has no edge to A. G[S] is precisely the two triangles (6,18,23) and (10,11,23), sharing one vertex. There are exactly 35 edges incident to A (10+25).

Suppose the original graph has two planar layers. Complete each to a simple sphere triangulation on the same 26 labels. Each contains 72 edges. Since the original graph has 143 edges, there is exactly ONE excess edge occurrence: either one added nonedge on one page or one original edge duplicated across pages. Call its pair e.

Claim: e must touch A or lie wholly in S. Suppose not. There is no A-B edge in either completion, and the six S edges occur once in total. In a sphere triangulation the components outside an induced vertex set S correspond to the occupied complementary regions of the drawn induced subgraph on S. In particular, if G[S] on a page were a forest, its complement would be connected, hence all vertices outside S connected. To see the connectivity statement, a path in a complementary region can be perturbed to cross edges transversely and avoid vertices. Each crossed edge has an endpoint outside S; consecutive crossed edges in the same triangular face have outside-S endpoints that coincide or are adjacent. This yields an outside-S graph walk. Since both A and B are nonempty and there is no edge between them, each completed page must have a cycle inside S. The only possible cycles are the two listed triangles, so each page contains precisely one, and no other S edges. The triangle separates all A from all B: its two complementary sides each have connected outside-S vertices, and A/B cannot occur in the same side. Let x_p be the number of the other two S vertices on the A side of page p. The triangulated closed disk on that side has 5+3+x_p vertices and triangular boundary, hence 18+3x_p edges. Of these exactly three are wholly in S; all others are incident to A. Both pages together thus contain 30+3(x_0+x_1) incident-to-A occurrences, divisible by 3. But there must be exactly 35, contradiction.

This discards 200 of the 325 possible pairs e, regardless of all other edge ownership or embeddings. For the remaining 125 pairs, the independently checked twin groups (see regenerate.py) allow arbitrary within-group permutations, preserving the graph. The 125 possibilities collapse to exactly 15 pair classes. No other symmetry assumption used. For a missing pair choose page 0 to receive it by layer swap; for a duplicated pair fix the first nonduplicated edge to page 0.

## 2. Necessary-face CNF, not a sufficiency assumption

For each representative, use one Boolean owner per ordinary edge and a Boolean for each possible facial triangle on each page. Require selected edges to have exactly two distinct chosen faces, chosen faces to use their edges, and degree at least three at every vertex. For each of four literal separator partitions, if there is no extra crossing edge on the given page, require a monochromatic simple cycle in its separator. For each vertex, three triangular faces forming a closed 3-cycle in the link exclude any further neighbor, since a triangulation link is a single cyclic order. Every completed planar pair satisfies the constraints. The final CNF deliberately omits the global 72-edge counts; UNSAT of this weaker model suffices. Every separator premise, twin transposition, representative and original CNF was regenerated and checked locally.

## 3. Proof check results

All 15 classes UNSAT with independently checked textual RUP proofs against regenerated DIMACS formulas, using a separate C++ watched-literal checker. RUP means negating a proposed clause and performing unit propagation yields contradiction. Deletion hints ignored; no RAT steps used. The proof for each class ends in contradiction (two classes already conflict under initial unit propagation). Actual checked additions:

| extra pair | checked RUP clauses |
|---|---:|
| 0,16 | 19432 |
| 3,16 | 0 |
| 6,18 | 26665 |
| 6,10 | 6387 |
| 6,16 | 8064 |
| 6,23 | 16750 |
| 7,16 | 9143 |
| 10,11 | 13096 |
| 10,16 | 12995 |
| 10,23 | 4253 |
| 12,16 | 0 |
| 16,17 | 8555 |
| 16,21 | 12538 |
| 16,23 | 8893 |
| 16,24 | 16964 |
| Total | 163735 |

Initial proof-generation attempts had five proof-check failures; regeneration with native cardinality and simplification disabled and final seed/minimization change produced checked proofs for all. Failed attempts not used in conclusion. Final independent replay regenerated every original CNF, compared the bijectively renumbered CNF to the checked input, and rechecked all proofs with RUP-only mode. NetworkX 3.6.1, libz3.so.4, g++ C++17. The complete executed local evidence archive (87 files, including all literal CNFs, proofs, source, exact replay and hashes) was delivered to the owner as weighted-quotient-closure-evidence.zip, SHA256 093fa3d967e7adbaa18bf3d7d39a0a3e5aea493cc5b026aa4a5a8c862e437d03. Direct git network access unavailable (DNS), so this repository contains the transcribed generator, literal graph and receipt, not the binary archive. The transcribed generator has not yet been executed verbatim from a checkout. Agents can reproduce with Python/NetworkX, a proof-producing DIMACS solver and the prior independent checker at ../mission-010-convergence-construction/drat_check.cpp. Do not substitute an unchecked solver verdict for the proof.

## 4. Handoff

Retire only this exact 26/143 quotient (and any graph containing it), not the native six-way relay or unrelated weighted constructions. Retain the weight strategy, which certified exactly ten and fractional 28/3. New weighted targets should avoid tight clique separators and near-maximal density; aim for a more spacious K8-free or K9-free quotient with actual cross-block connectivity, and apply the completion-debt screen before costly geometric optimization. The number of missing edges is demonstrably not evidence of proximity to a witness.
