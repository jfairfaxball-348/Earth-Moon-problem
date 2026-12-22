# Shared literature — reading map and verification status

The existing [source catalogue](../catalogue/SOURCES.md), [machine-readable catalogue](../catalogue/SOURCES.json), [prior-art baseline](../research/PRIOR_ART_BASELINE.md), and [S023 audit](../research/S023_UPPER_VS_LOWER_AUDIT.md) are the authoritative records of what was actually inspected. This is a reading map drawn from those records, not a fresh exhaustive literature search or independent verification. Do not claim external novelty merely because this list omits a result.

| Source | Relevance / caution |
| --- | --- |
| Ringel (1959), original Earth–Moon formulation | Classical 12 upper bound. |
| Boutin, Gethner & Sulanke (2008), [Thickness-two graphs part one](https://doi.org/10.1002/jgt.20282); Gethner & Sulanke (2009), [part two](https://doi.org/10.1007/s00373-008-0833-5) | Known 9-critical families, constructions and planar layers; consult actual proofs and archived access grades. |
| Digvijay Patil (2026), [certified corpus and status](https://doi.org/10.5281/zenodo.22103613) | Source-stated ≥89 order restriction for 12-critical biplanar graphs; not a universal 11-colouring proof. |
| Kostochka & Yancey (2014), [Ore density theorem](https://doi.org/10.1016/j.jctb.2014.05.002), [Brooks-type refinement](https://arxiv.org/abs/1408.0846) | General critical graph edge lower bounds; verify k, criticality and non-Ore hypotheses. |
| Gallai low-degree theorem; Kostochka–Stiebitz (1998), catalogue SRC-0027 | Low blocks and local colour extensions; see archived S005–S010 for inspected statements. |
| Gould–Larsen–Postle, Kelly–Postle, Cranston–Rabern | Sparse critical and list-critical/discharging techniques; check precise validity range. Do not specialize large-k or list/DP-critical results without justification. |
| [Four Colour Theorem background](https://www.math.gatech.edu/~thomas/FC/fourcolor.html) | Precedent: unavoidable sets, reducible configurations, checked finite cases. Two independent planes require a new unavoidability argument. |
| Eppstein, [On the Biplanarity of Blowups](https://arxiv.org/abs/2301.09246) | Nonadjacent blowups, not automatically clique blowups; consult actual hypotheses. |
| Kirchweger–Scheucher–Szeider (2023), [SAT-Based Generation of Planar Graphs](https://doi.org/10.4230/LIPIcs.SAT.2023.14) | SAT generation and symmetry; no universal EMP classification implied. |
| Stefan Szeider (2026), [Biplanar graphs with independence number two are 9-colorable](https://arxiv.org/abs/2609.28102), [Lean and certificates](https://zenodo.org/records/22913639) | α≤2 theorem only. Source-stated verification; prior repo audit did not replay complete archive. |
| Stefan Szeider (2026), [Every biplanar graph has fractional chromatic number at most 10.6](https://zenodo.org/records/25481162), version 3 of 21 Dec | χ_f ≤ 53/5 for every biplanar graph, formalised in Lean; statement inspected, not replayed (SRC-0074). It supersedes the χ_f ≤ 11 version of 16 Dec. Its properties (iii) and (iv) are reusable; [low-k8](../upper-bound/low-k8/README.md) uses (iv). |
| Hongyang Wang (2026), [A proof of the Borodin–Kostochka conjecture](https://arxiv.org/abs/2612.33470v1), preprint of 20 Dec | Unrefereed. Would make every biplanar graph with Δ ≤ 12 11-colourable (CLM-0163, conditional). [What we checked](../upper-bound/delta-twelve/BK_PREPRINT.md). |
| [rStation Earth–Moon reports](https://rstation.ai/problems/earth_moon) | Exploratory recent research leads; treat as unrefereed until independently checked; record exact version/scope if used. |

Refresh the literature as appropriate before claiming novelty or a headline result. Add a source and access grade to the existing catalogue or a linked research note when a result is used; avoid duplicating full bibliographies.
