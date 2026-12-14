# Earth–Moon • How small could a twelve-chromatic example be?

Read report.pdf first. This is an unreviewed mathematical research draft. It proposes that every finite simple biplanar graph through 94 vertices is eleven-colourable. If correct, the smallest example requiring twelve colours would need at least 95 vertices. We have no such example and no proof of existence. We make no priority claim.

## Contents

* Pages 1–5 of report.pdf give the starting bound of 89, a potential bound on induced subgraphs, and an operation that either raises the potential or restricts the neighbourhoods of low vertices.
* Pages 6–9 count edges in these neighbourhoods. The planar layers are used on the graph obtained by undoing the identifications. There is no assumption that arbitrary vertex identifications preserve planarity.
* Page 10 gives necessary conditions at 95, including induced subgraph sizes 50, 61 and 72. The row list is an inclusive filter. No example realising any row is asserted.
* report.tex is the editable LaTeX source. Run pdflatex twice to rebuild the PDF with a standard TeX Live installation.
* verify.py and checks.txt contain the finite consistency checks and their recorded output. The proposed theorem is an argument on paper. The program is a check of selected implications, with no graph census and no formal verification of the general steps.
* first/ contains the earlier argument through order 90 and an additional triangulation test. Its discussion of orders 91–95 records an intermediate stage, superseded by the main report. It shares the same critical density theorem and several counting ideas. It is not an independent review.
* SHA256SUMS records hashes of the supplied files.

## Replay

Python 3.9 or later is sufficient, with no external packages. Run these commands from the unpacked folder in a POSIX shell with sha256sum.

    sha256sum -c SHA256SUMS
    python3 verify.py | diff -u checks.txt -
    python3 first/verify.py | diff -u first/checks.txt -

The main program checks the potential constants, the pairing inequalities, local clique counts, added-edge charges and aggregate inequalities. It enumerates 1,478,721 parameter tuples, many of which no graph can realise. The single equality before the final strict inequality has order 81 after one identification, potential 80, deficit 5 and exactly one vertex above degree twelve. The last argument on page 9 uses that vertex's gap-free low neighbour. The program also checks the numerical consequences used on page 10.

The small sphere check in first/ uses one representative of each isomorphism class on four through seven vertices. It inserts a degree-three vertex into a face or a degree-four vertex across an edge shared by two faces. These inverse reductions suffice at these orders because the minimum degree is at most four, and when removing a degree-four vertex at least one diagonal of the resulting quadrilateral is available. It tries every assignment to the three sets in the triangulation fact from the earlier argument. No inference to arbitrary order is made from the test.

## Sources and limits

The source statements were taken from the Earth-Moon-problem project's records at revision 4f4496a5ff83a75e508af5702e71c5292ea83896, including shared/LITERATURE.md, research/S003_UPPER_BOUND.md, sessions/S042/PRIOR_ART.md and upper-bound/agent-1/2026-12-09-two-page-low-reduction/README.md. The primary papers were not independently rechecked for this note. This was not an exhaustive literature search.

* Digvijay Patil, Observation 7.1.1, is credited in the project for the minimum-order bound 89. https://doi.org/10.5281/zenodo.22103613
* Alexandr Kostochka and Matthew Yancey, A Brooks-type result for sparse critical graphs, Theorem 6. The project records the statement from arXiv version 3. https://arxiv.org/abs/1408.0846
* Classical non-biplanarity of K9, with a modern proof linked by the project. https://jgaa.info/index.php/jgaa/article/view/paper582

The most useful places to challenge the argument are the one-label pairing on page 4, the lifting and gap counts on pages 5–8, and the equality argument on page 9. The maximum-order observation concerns arbitrary connected examples. Attaching leaves gives no unbounded family of critical graphs.
