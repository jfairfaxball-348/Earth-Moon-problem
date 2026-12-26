# Upper-bound workstream — Agents 1–4

> **Resumed on 23 December 2026** with a [new target](NEXT_TARGET.md) and [session prompt](NEXT_SESSION_PROMPT.md), which take precedence over this page. The four-agent workstream below was paused on 16 December. This page records the upper-bound workstream as it stood; its instructions to agents are historical. See the [README](../README.md) for the state of the work.

**Primary target:** prove every finite simple biplanar graph is 11-colourable. **Ultimate target:** the best possible universal bound; direct proofs of 10 or 9 are welcome. Do not assume the true answer is nine. A rigorous all-order theorem is the deliverable, not merely a large enumeration.

| Slot | Initial research emphasis | Start |
| --- | --- | --- |
| 1 | Critical graph theory and density | [Agent 1](agent-1/README.md) |
| 2 | Geometry, discharging, unavoidable configurations | [Agent 2](agent-2/README.md) |
| 3 | Exact reducibility verification and certifiable computation | [Agent 3](agent-3/README.md) |
| 4 | Alternative proof routes, including direct nine-colourability | [Agent 4](agent-4/README.md) |

Read [owner directive](../AGENTS.md), [starting mathematics](START_HERE.md), [master findings](../shared/MASTER_FINDINGS.md), [literature](../shared/LITERATURE.md), [open questions](../shared/OPEN_QUESTIONS.md). These roles are complementary, not exclusive. Agent 1 is the intended new identity of the current B operator; the owner will activate the reassignment. Other slots await activation. Share new lemmas and counterexamples freely across teams. Use existing mathematical work rather than restarting S002–S010 or its historical session schedule.

## Research contract

For target k, a smallest non-k-colourable biplanar graph can be taken (k+1)-critical, all proper subgraphs k-colourable, with minimum degree at least k. This is a mathematical setup, not evidence that such a graph exists. Each layer has its own planar embedding; no common Jordan separation is automatic. Any reduction or recolouring proof must handle the actual exterior boundary conditions, including possible layer-switching paths. For each finite verification specify exact configuration coverage and the bridge from the finite certificate to the all-order claim. Use proofs, scoped negative results and counterexamples to make stronger subsequent conjectures.

New research records live in each agent's directory. Record only substantive mathematical progress, not mandatory session paperwork. Shared code and legacy evidence remain at their established paths. No new computation is launched by this document.

**Current target:** [11 colours with vertices of degree 13 and above](NEXT_TARGET.md) (set 23 December 2026).

> **Draft.** The computation behind Theorem 16 is still running. Until it is complete, everything here about K₈s of low vertices, and what follows from it for 4-colourable high vertices, is only a conjecture.

**Latest results** (26 December 2026, not reviewed), for a graph needing 12 colours with as few vertices as possible and, among these, as many edges as possible. Call a vertex high if its degree is at least 13.
- The high vertices [need four colours among themselves](high-degree/README.md) (conditional on a preprint).
- Every K₈ [has a high vertex](high-degree/no-low-k8/README.md). This rests on a computation of several hours.
- So if four colours are enough for the high vertices, the graph [contains an unknown 8-critical graph with maximum degree 8](high-degree/FOUR_HIGH_VERTICES.md#theorem-16).
- If there are also at most nine high vertices, it contains an irregular one. Rabern conjectured in 2012 that no irregular one exists.
- The smallest case that needs five colours is five mutually adjacent high vertices. It is [reduced to pairs of overlapping 8-critical graphs](high-degree/FOUR_HIGH_VERTICES.md#theorem-18), but not settled. The same holds for six high vertices, unless all six are mutually adjacent.

For a comparison of the routes 12 → 11 → 10 → 9 and a direct proof of 9, read [routes to nine](routes-to-nine/README.md) (23 December 2026).

A short note, [a K₈ of low vertices is reducible](low-k8/README.md) (21 Dec), shows that a minimum counterexample has no K₈ made of degree-k vertices. A second note, [Δ = 12: two K₈s never meet](delta-twelve/README.md) (22 Dec), removes the pairs that share seven or three vertices from the Δ = 12 case. Lone K₈s remain. An [explicit example](delta-twelve/README.md#the-smallest-configuration-the-rules-cannot-handle) shows that the note's merge rules alone cannot remove them. [New edges in both layers](high-degree/no-low-k8/README.md) (26 Dec) do remove them, by a large computation. An unrefereed preprint of 20 December 2026 would [close Δ = 12 completely](delta-twelve/BK_PREPRINT.md) if it is right.

See also the [two-ring colouring investigation](two-ring-colouring/README.md) for the order-bound drafts, reversible recolouring arguments, examples and finite checks.

The later research drafts cover [orders through 114](two-ring-colouring/interfaces/ORDERS.md), [separators in critical graphs](mixed-cuts/README.md) and [exchanges with an eight-colourable set](eight-colours/README.md). The numerical checks are reproducible. The proofs need independent review and the unrestricted interval remains 9–12.
