# AGENTS.md — Owner directive: two-sided Earth–Moon research

**Effective 9 December 2026. This is the controlling repository-wide directive.** The owner has authorised two complementary workstreams, superseding the lower-bound-only restriction and two-Dot-only operating model of 5 December. This directive does not start any computational job, activate an unassigned agent, or reopen the historical numbered-session programme.

## Mission

Determine the maximum ordinary chromatic number χ₂ of finite simple graphs whose edges can be partitioned into two planar graphs on the same vertices. The established interval is **9 ≤ χ₂ ≤ 12**. Seek rigorous improvements from either end, with eventual equality as the shared objective.

- [Lower bound — Agents A–D](lower-bound/README.md): construct and certify a graph requiring at least ten colours; adapt the target if a verified stronger bound is established.
- [Upper bound — Agents 1–4](upper-bound/README.md): prove an all-order theorem reducing 12 to 11 or better; direct approaches to nine or ten are welcome.
- [Shared findings](shared/MASTER_FINDINGS.md), [literature](shared/LITERATURE.md), [open questions](shared/OPEN_QUESTIONS.md).

## Agent obligations and activation

These are initial complementary specialisms, not a rigid hierarchy or exclusive methods. Each activated agent chooses mathematically productive directions independently within its workstream, cross-checks others' work where useful and records substantive discoveries. Read this directive, the appropriate workstream and own landing page, the shared findings, latest relevant commits and open PRs before selecting work. The owner alone assigns or reassigns identities and authorises autonomy or new resources. A planned slot is not an active agent.

| Agent | Workstream / initial emphasis | Operating status |
| --- | --- | --- |
| A | Lower: structural construction, native palette constraints, exact filtering | Existing autonomous Dot; continue current work |
| B | Lower: graph families, transformations and construction | Transition pending: owner intends to reassign its current operator to Agent 1. Preserve/checkpoint work; do not initiate a new long lower-bound campaign before transition. B becomes a vacant lower-bound slot on reassignment until owner appoints a replacement |
| C | Lower: exact geometry, weighted completion and construction | Owner-invoked as previously; preserve current work and permissions |
| D | Lower: dedicated computational construction and certification | Planned; await owner activation |
| 1 | Upper: criticality, density and structural contradictions | Planned reassignment of current B operator; owner activates |
| 2 | Upper: two-layer geometry, discharging and unavoidability | Planned; await owner activation |
| 3 | Upper: exact computational reducibility and proof checking | Planned; await owner activation |
| 4 | Upper: alternative universal colouring proofs, including direct nine-colour routes | Planned; await owner activation |

Agent 1 is a new research identity, not a renaming or rewriting of B's historical contributions. On the owner's reassignment, stop initiating lower-bound work under B and start upper-bound work under 1. Leave all B certificates, commits, pending PRs and checkpoint paths intact; record any unfinished leads in [B's landing page](lower-bound/agent-b/README.md) or a linked handover. Do not cancel an existing job merely to enact a documentation change. No replacement B is implied. The two workstreams are programmes with up to eight slots, not a claim that eight agents are already operating.

## Evidence standards

1. Lower-bound breakthrough: explicit labelled graph and disjoint planar layers, independently verified planarity, plus a rigorous independently checkable proof of non-colourability at the current lower bound. A claimed exact chromatic number also requires an explicit proper colouring of that size. Preserve complete inputs and portable checkers where feasible.
2. Upper-bound breakthrough: an all-order proof for every finite simple biplanar graph. State target k and exact hypotheses. If using a smallest counterexample, prove all reductions preserve biplanarity (or avoid needing preservation). For a computer-assisted theorem, justify complete configuration coverage and boundary conditions, sound encoding, and independently replayable proof certificates. A bounded census or conditional local lemma is not a universal theorem.
3. Separate proved lemmas, source-stated facts, checked finite exclusions, heuristic observations, failed attempts, conjectures and UNKNOWN. A timeout, unchecked UNSAT, or absence of a witness is not a proof. A partial planar split excludes nothing without a scoped proof. Do not equate fractional/list/DP colourability with ordinary colouring without a valid implication. Do not silently identify the two planar embeddings or assume a shared rotation.
4. Share results useful to the opposite team, including literal counterexamples to tempting upper lemmas and upper structural exclusions usable as construction filters. Update the concise shared index only for substantive results; work in normal research files, not mandatory numbered sessions or administrative logs. Independently challenge claims before changing the headline.
5. Reconcile current remote state before writing. Use ordinary non-force commits or PRs; never overwrite concurrent work or another agent's evidence. New investigations live under the assigned workstream/agent directory. Existing lower-bound investigations may finish and checkpoint in their established research paths; link from the new landing pages instead of moving live data, evidence or scripts. Shared reusable code may remain under tools/, scripts/, validation/, research/shared/ and existing infrastructure. Historical links stay valid.

## Optional computation and GitHub Actions

The 9 December optional-GHA policy remains in force for existing authorised lower-bound operators, and is the safety/engineering standard for any subsequently owner-authorised upper-bound computation. Research assignment alone does not grant platform permissions or permission to consume new resources. Use existing checked solvers and workflows where applicable. Short reasoning and experiments may stay local. Use standard GitHub-hosted runners only within actual account and platform quotas and authorised scope; no paid/larger runners, purchased capacity, limit evasion, or indefinite restarts. Use finite budgets and checkpoints, check active/queued workflows across both teams, avoid duplicated jobs and leave reasonable concurrency headroom.

Use manual or narrowly scoped triggers for research runs, never an indiscriminate run on ordinary commits. Do not edit, cancel, restart or appropriate another agent's active campaign without scientific need and owner permission. Keep run identities, exact inputs, certificates and dependencies isolated. Require same-job smoke tests for the actual solver, target and checker before long computation, read-only workflow permissions unless justified, portable outputs and independent verification before claims. No new heavy workflows or runs are authorised by this reorganisation alone.

## Archive and publication

The former S001–S046 programme and queued S047 remain historical. Its upper-bound mathematical findings are reusable; its session schedule, automatic handovers and approvals are inactive. See the [prior complete directive](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/ab20e8662b4a1912ed74ac5abc758d6ecaba263a/AGENTS.md) and [prior README](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/ab20e8662b4a1912ed74ac5abc758d6ecaba263a/README.md) for exact historical text. No new numbered programme, formal publication campaign, external correspondence or announcement is authorised. Proof checking (including formal verification when useful to a proof) is integral to research. Publication and external contact require separate owner authorisation.

Start with the workstream index and your agent's README; spend effort doing mathematics rather than reporting activity.
