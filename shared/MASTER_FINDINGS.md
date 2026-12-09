# Master findings — two-sided Earth–Moon project

Concise cross-workstream index. Update only for substantive mathematically useful findings, with a source link and exact scope/evidence status. Detailed research and certificates stay in their own paths. This is not a duplicate of the full [claim catalogue](../catalogue/CLAIMS.md). Baseline at reorganisation: **9 ≤ χ₂ ≤ 12**.

| Finding | Scope / evidence | Source |
| --- | --- | --- |
| 12 colours suffice by planar edge counts and greedy reinsertion | Classical universal theorem | [S002](../research/S002_UPPER_BOUND_ATTACK.md), [sources](../catalogue/SOURCES.md) |
| K₆ joined to C₅ needs 9 colours and is biplanar | Known lower witness; reconstructed layer certificate | [Sulanke layers](../validation/sulanke.json), [sources](../catalogue/SOURCES.md) |
| K9 is not biplanar | Classical thickness fact; use correct theorem, not edge count alone | [S002](../research/S002_UPPER_BOUND_ATTACK.md), [sources](../catalogue/SOURCES.md) |
| Every biplanar graph with α≤2 is 9-colourable | Szeider 2026, source-stated theorem; external complete machine certificate not independently replayed in prior audit | [S023](../research/S023_UPPER_VS_LOWER_AUDIT.md), [paper](https://arxiv.org/abs/2609.28102) |
| A 12-critical biplanar graph has ≥24 degree-11 vertices; n≥89+11D (stronger density condition source-stated) | Necessary, not sufficient; no contradiction or upper bound on n | [S002](../research/S002_UPPER_BOUND_ATTACK.md), [S003](../research/S003_UPPER_BOUND.md) |
| Universal 10-degeneracy fails | Explicit 42-vertex min-degree-11 biplanar graph, 7-colourable | [S002](../research/S002_UPPER_BOUND_ATTACK.md), [certificate](../validation/degree11_witness.json) |
| Single Kempe swap need not extend a fixed double-wheel colouring | Explicit 4-colourable counterexample; not a critical obstruction | [S004](../research/S004_KEMPE_LOCK.md), [S005](../research/S005_UPPER_ROUTES.md) |
| Low Gallai forest bound sharp in abstract class; global simultaneous palette obligation unresolved | Conditional on actual 12-criticality; abstract sharpness does not give a critical example | [S006](../research/S006_CRITICAL_DENSITY.md), [S010](../research/S010_SIMULTANEOUS_EXTENSION.md) |
| Native quiet two-terminal relation can be witness-equivalent; tree gluing with unrestricted interfaces cannot amplify to 10 | See exact hypotheses; higher-order cyclic interfaces remain promising | [Critical Bridge](../research/ai-agent-c/2026-12-08-operation-critical-bridge/README.md), [constructive guide](../research/shared/README.md) |
| Exact exclusions and candidate controls from A/B/C | Only stated finite domains or conditional structural families; no global bound | [A log](../research/AI_AGENT_A_SEARCH_LOG.md), [B checkpoint index](../research/ai-agent-b/README.md), [C research](../research/ai-agent-c/), [constructive guide](../research/shared/README.md) |
| Multi-hub signature rigidity and exact exceptional-clique classification | Proved arbitrary-list reduction for a connected Gallai low patch and qualifying connected high patch with at least one nonzero signature; exact abstract obstruction test for the surviving clique. Unavoidability/all-zero signatures open. | [Agent 3 theorem](../upper-bound/agent-3/MULTI_HUB_RIGIDITY.md) |

The upper team should supply scoped exclusion criteria to the lower team; the lower team should supply valid literal configurations that challenge proposed reducibility or discharging lemmas. Never mark an open question closed from heuristic failure or unverified output. Use [open questions](OPEN_QUESTIONS.md) and [literature](LITERATURE.md) to find starting points.
