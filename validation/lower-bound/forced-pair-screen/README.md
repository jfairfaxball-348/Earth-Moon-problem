# Earth–Moon: static forced-pair screen

## Proof

Let H be a subgraph with nonadjacent vertices u,v. If H+uv is nonbiplanar, every two-page split of H connects u and v on **both** pages: otherwise the disconnected page can add uv as a bridge. Certify the premise either by a literal K9 after adding uv or by the two-planar Euler bound, m(H)+1 > 6|H|−12 (|H|≥3). Taking H induced in the input makes checking simpler and cannot invalidate either certificate.

Let S induce K9 minus ab. Work in the domain V(G) minus the other seven vertices of S. Suppose a walk connects a to b using forced pairs certified **entirely in that domain** and at most one literal edge. Use the page of the literal edge, or either page if there is none. On that page, replace every virtual leg by the path forced by its witness and erase loops. The resulting path has no internal vertex of S. Contract its interiors into a on this page, delete those interiors from the other page, and discard any duplicate edges. The restrictions on S now give a two-page partition of K9, contradicting its classical nonbiplanarity. Merely checking the endpoints of a witness is not enough. Witnesses on the same walk may overlap outside S.

## Run and replay

From this directory with Python 3.10+ and no optional packages:

    python -m unittest -v test_forced_pairs.py
    python forced_pairs.py screen /path/to/labelled-graph.json > result.json
    python forced_pairs.py verify /path/to/labelled-graph.json result.json

Input is a finite simple graph with zero-based labels, key n and edge pairs in edges. A positive result contains NOT-BIPLANAR, the labelled graph hash and an explicit support and walk, with all witness vertices for each leg. The verifier checks the certificate against the literal graph; it never repeats the search or calls a planarity package. A NO-CERTIFICATE result must go through normal solver intake. The screen does not decide biplanarity.

The default checks up to 384 K9-minus-edge supports and 64 Euler cut attempts. Either cap can be disabled with −1 (ASCII: -1); use --flow-budget 0 for the quick clique-only pass. For an attempted Euler pair, a min-cut maximizes induced edge count minus six times order subject to containing the two endpoints, breaking ties toward larger sets so that an edge-free two-vertex set cannot hide a real certificate. Certificates only count edges; they do not depend on the optimizer. The two attached non-biplanarity rules are the classical nonbiplanarity of K9 (Battle, Harary and Kodama) and Euler's bound.

## Solver handoff

For the Claude Code exact split session: use this as a positive-only pre-filter before any split search. First respect existing certified metadata, including the ten NOT-BIPLANAR switch assemblies. The five CONTROL records were not changed. For a remaining graph call screen(n, edges); verify(n, edges, result) before accepting any NOT-BIPLANAR result. Record it as a structural verdict with its independent replayable certificate, not as SAT/UNSAT output. Send every NO-CERTIFICATE result, timeout, or unsupported input to the existing planarity pipeline. This code does not replace that pipeline or edit its queue.

[Repository-wide survey, replay commands and machine audit](SNAPSHOT_RESULTS.md): 2,770 labelled targets and 315 independently replayable positives. [Priority pass](PRIORITY_RESULTS.md) and [individual switch controls](controls/README.md) are available separately.
