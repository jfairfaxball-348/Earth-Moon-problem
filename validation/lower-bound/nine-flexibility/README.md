# Nine-flexibility of the known biplanar graphs, and the β frontier

*17 December 2026. Evidence for [lower-bound/PROOF_MAP.md](../../../lower-bound/PROOF_MAP.md). None of this is lower-bound evidence: the interval stays 9 ≤ χ₂ ≤ 12.*

## Contents

| File | What it shows | Evidence |
| --- | --- | --- |
| [certificates.json.gz](certificates.json.gz), [check.py](check.py) | The 1,294 harvested biplanar graphs that are not 8-colourable: every one stays 9-colourable after adding any single edge. Together they have 1,280,844 nonadjacent pairs. For each graph the file stores its two layers and a few proper 9-colourings (at most 29) that between them give every nonadjacent pair two different colours. | Checked by `check.py` with the standard library and NetworkX planarity. No SAT verdict is trusted. |
| [k10-minus-two-disjoint-edges.json](k10-minus-two-disjoint-edges.json) | K₁₀ minus the edges 01 and 23 is biplanar, with layers of 24 and 19 edges. Since K₁₀ minus one edge contains K₉, K₁₀ is exactly two edges from biplanar. | Explicit layers |
| [k9-minus-one-edge.json](k9-minus-one-edge.json) | K₉ minus one edge is biplanar, with layers of 18 and 17 edges. | Explicit layers |
| [probe-hajos-k8-k8/](probe-hajos-k8-k8/) | Two nonadjacent probes joined to all of Hajós(K₈,K₈) give a graph with 17 vertices and 85 edges. It is not biplanar. This extends CLM-0140 to (K₂−e) ∨ Hajós(K₈,K₈). | Solver refutation: 91 K₉-contraction cuts, 8 merge cuts and 4 Kuratowski cuts. drat-trim verified the CNF's proof. |

## Where the graphs come from

The seeds are the discovery engine's harvest: every graph in the repository that agents posted with planar layers and recorded as not 8-colourable. The harvest file is `artifacts/tmp/earth-moon-discovery/seeds2/seeds.json`, which is not in git. The certificate copies each graph's layers, so it stands alone. Non-8-colourability is as recorded by each source; the certificate does not depend on it.

The colourings were found with Glucose through PySAT. For each graph the search proceeded in three steps:
1. Find one 9-colouring.
2. While some nonadjacent pair still shares a colour in every colouring found so far, ask for a 9-colouring of H + uv.
3. Keep a greedy minimal subset of the colourings found.

No pair needed more than one SAT call, and none was unsatisfiable or timed out. A positive control, K₅ ∨ C₅ ∨ 2K₁, is correctly reported as having its two probes forced together.

## Why it matters

A 10-critical biplanar graph minus any edge uv is a biplanar graph in which u and v share a colour in every 9-colouring. Finding such a "9-forced pair" in some biplanar graph is therefore necessary for χ₂ ≥ 10. None of the 1,294 graphs has one. See §1 and §3.5 of the proof map.

## Replay

```
python validation/lower-bound/nine-flexibility/check.py
python tools/earth_moon_solver.py verify validation/lower-bound/nine-flexibility/probe-hajos-k8-k8 --input validation/lower-bound/nine-flexibility/probe-hajos-k8-k8/input.json --drat-trim PATH/drat-trim.exe
```

To check either small split, load the JSON and test both layers with `networkx.check_planarity`.
