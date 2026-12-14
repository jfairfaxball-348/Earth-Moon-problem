# Ten colours through order 26

Read report.pdf first. Theorems 1 and 2 are mathematical arguments. Theorem 3 also uses finite drawings and enumerations. This is a research note without independent peer review or a claim of priority. No ten-chromatic biplanar witness or universal ten-colour theorem is claimed.

## Results and scope

* Pages 1–10 prove that every finite simple biplanar graph on at most 26 vertices is ten-colourable. The proof needs only the absence of a nine-clique and the inequality e <= 6n - 12 on all subgraphs of order at least three, both necessary conditions for biplanarity.
* Pages 2–4 prove critical edge bounds at orders 2k-1 and 2k for k at least ten with no (k-1)-clique. At order 2k the lower bound is k squared. Page 5 treats 10-critical graphs without a nine-clique of independence number at most three at orders 21 and 22. Pages 8–9 treat order 23.
* Pages 11–13 determine the necessary exterior partitions for six specified seven-terminal configurations. The exterior with terminals includes all induced edges between terminals. Exterior component sizes count only vertices outside the block. These statements concern a graph of minimum order among all biplanar graphs failing nine colours, if any exist. The row bounds use the specified layer assignments up to relabelling and exchange of layers.
* Critical graphs in this report are vertex-critical. The lower bounds on edge counts apply by taking a spanning edge-critical subgraph. Keeping induced subgraphs when passing on an independence-number bound is important.

## Replay

No installation is needed beyond Python 3.10 or later. With a POSIX shell, run the following in the extracted directory.

    sh replay.sh

Alternatively run both files from this directory.

    python3 -B -S arithmetic.py
    python3 -B -S terminals.py

Compare with replay.log. Do not disable assertions. No graph package, SAT solver, Internet access or project checkout is needed for verification. The PDF can optionally be rebuilt from report.tex with pdfLaTeX.

* arithmetic.py calculates the table entries with integer arithmetic and checks the degree budgets. Sampling the general formulas for k from 10 to 150 is a transcription check. The proof for all k at least ten is algebraic and appears in the report. The script does not formally verify the mathematical arguments.
* terminals.py checks the two input blocks, enumerates the possible partitions up to nine colours and tests all role subsets used by the last three pages. The graph data and four auxiliary constructions are in graphs.json. The checker independently derives the patterns from the edges. The earlier identification of six interesting rows is background. The present proof does not require the earlier search to be exhaustive.
* In drawings.json, each key records a role count, two sets of edges and two ordered lists of triangle requests. The corresponding value contains a cyclic neighbour list at each vertex in each layer. The first r labels are roles. Later vertices are auxiliary tripod centres in request order. Separate centres are kept when different original faces project to the same triple. Each connected layer is checked by tracing directed edge walks and computing Euler characteristic. The checker verifies all positive requests. A missing certificate is never considered a proof of impossibility.
* Extra edges and edges duplicated between layers of an auxiliary drawing may be discarded after inserting the pieces of the exterior. The final graph only needs an edge partition into two planar layers. The two drawings of a graph need not share a rotation system.

## Inputs

The project graph sources were previously extracted at Earth-Moon-problem revision 4f4496a5ff83a75e508af5702e71c5292ea83896. X is the selector in lower-bound/agent-b/2026-12-12-fractional-signed-relay/certificates.json. E is the entry at index 1 of iff in lower-bound/agent-b/2026-12-13-native-reciprocal-match-transfer/cert.json. The six terminal sets use the numbering in the earlier notes Incompatible terminal colourings, Two pairs and nine colours, and Three matches and occupied faces. The restricted drawings include witnesses from the previous work. All information used in this replay is local to this archive.

## Mathematical references

* J. Battle, F. Harary and Y. Kodama, Every planar graph with nine points has a nonplanar complement, 1962. This rules out K9 in two planar layers.
* T. Gallai, Kritische Graphen I, 1963. For the small-order edge formula see Theorem 1 at https://kostochk.web.illinois.edu/docs/2016/cca14-y.pdf#page=2 .
* A. Kostochka and M. Yancey, Ore's conjecture on color-critical graphs is almost true, 2014, Theorem 3 at https://arxiv.org/abs/1209.1050 . DOI 10.1016/j.jctb.2014.05.002.
* Gallai's description of the graph induced by low vertices can also be obtained from the degree-choosability theorem. See P. Erdős, A. L. Rubin and H. Taylor, Choosability in graphs, 1980, https://www.renyi.hu/~p_erdos/1980-07.pdf . The argument is included on page 9.
* Other standard ingredients are Hall's marriage theorem, Mantel's inequality, Euler's planar edge bound, and the classification of connected orientable closed surfaces by Euler characteristic for checking the rotation certificates.
