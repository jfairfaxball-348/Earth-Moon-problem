# Starting mathematics — upper-bound team

This is an orientation and research agenda, not a proof of a new bound. Work from current main and inspect exact source hypotheses before using non-elementary lemmas.

## Baseline (target 11)

For a simple biplanar graph G with n ≥ 3 vertices and m edges, each planar layer has at most 3n−6 edges, hence m ≤ 6n−12. Every subgraph inherits biplanarity. Thus 11-degeneracy implies 12-colourability (small graphs are trivial).

If an 11-colouring counterexample exists, take a 12-critical subgraph. Write D=6n−12−m, L={vertices of degree 11}, H=V−L, Q=sum over H of (degree−12). Minimum degree ≥11 and the degree sum give the exact identity |L|=24+2D+Q. In particular at least 24 degree-11 vertices exist. A stronger source-stated critical-density bound gives n≥89+11D (Patil and Kostochka–Yancey, [S003](../research/S003_UPPER_BOUND.md)); independently check the theorem and non-Ore hypotheses before relying on it. The weaker published-density consequence n≥78+11D is reconstructed in [S002](../research/S002_UPPER_BOUND_ATTACK.md). Neither bounds n above. K9 is nonbiplanar (classical thickness result; do not infer it merely from the 6n−12 edge count).

Gallai's theorem: the induced degree-11 subgraph of a 12-critical graph is a Gallai forest, whose blocks are cliques or odd cycles. Here clique blocks have order at most eight. [S006](../research/S006_CRITICAL_DENSITY.md) sharpens an edge bound for such forests, but its extremal examples show a stronger bound cannot be obtained by treating only the abstract low forest. Need actual criticality and two-layer geometry.

## Archived upper-bound mathematics to reuse

| File | What survives / warning |
| --- | --- |
| [S002](../research/S002_UPPER_BOUND_ATTACK.md) | Degree identity; explicit 42-vertex min-degree-11 biplanar graph with a seven-colouring refutes universal 10-degeneracy. |
| [S003](../research/S003_UPPER_BOUND.md) | Double-wheel geometry at low deficit; large-deficit regime not eliminated. |
| [S004](../research/S004_KEMPE_LOCK.md), [S005](../research/S005_UPPER_ROUTES.md) | Explicit fixed-colouring single-swap lock (4-colourable); two swaps repair that example. Do not mistake either observation for general reducibility. |
| [S006](../research/S006_CRITICAL_DENSITY.md), [palettes](../research/S006_PALETTES.md), [S007](../research/S007_CRITICAL_PALETTES.md) | Gallai-forest density, heavy/light components and palette restrictions; all-order closure missing. |
| [S008](../research/S008_SHARED_SUPPORT.md), [no-spare criterion](../research/S008_NO_SPARE.md), [S009](../research/S009_GLOBAL_CHARGE.md), [simultaneous colours](../research/S009_SIMULTANEOUS_COLOURS.md) | Shared-support expansion, overlap-aware charges and exact list/equality formulations; local choices can be globally inconsistent. |
| [S010](../research/S010_BIPARTITE_RESET.md), [simultaneous extension](../research/S010_SIMULTANEOUS_EXTENSION.md) | Conditional exclusions and extension criterion; existence of safe global repeated-colour choices remains open. |
| [S023 comparative audit](../research/S023_UPPER_VS_LOWER_AUDIT.md) | Prior art, precise difficulty comparison, restricted universal results and caveats. |

## First proof obligations

1. Obtain a contradiction for an actual 12-critical biplanar graph at arbitrary D and n, not just a density equality case. Seek a new structural restriction on the low blocks and their shared high-neighbour supports; never substitute a stronger critical-density theorem outside its valid k/clique range.
2. Find unavoidable configurations with exact layer incidence/rotation and valid colour extensions. Separate proof of unavoidability from proof of reducibility. Low-degree double-wheel arrangements alone do not imply one-swap extension.
3. Explore whether two-layer geometry forces an independent or colour-compatible boundary set enabling many low components to extend simultaneously. Use actual graph adjacency and external lists, not an assumed common rotation.
4. Consider direct routes for 9 or 10, including independence number restrictions (Szeider's α≤2 theorem is source-stated and restricted), decomposition and simultaneous colouring. Two separate four-colourings give at most 16 ordered-pair colours, not automatically 9, 10 or 11.

When a proof needs a finite lemma, state its domain and quantifiers before computing. A universal reducibility claim normally requires extension for every admissible boundary assignment, or a rigorously justified weaker quantifier with an exterior recolouring theorem. For sound exclusions, use independently checkable proof traces and a completeness argument. Share negative controls with all teams.
