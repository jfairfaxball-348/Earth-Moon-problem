# From a size bound to an all-order test

Read report.pdf first. Pages 1–3 reduce universal eleven-colourability to a question about two marked faces. The recolouring assertion on page 3 remains open. Page 4 provides another structural selection argument. Page 5 shows that the colours beyond the two cycles can matter even in a graph with the required degree pattern and no shared edges.

The previously proposed minimum order of 95 is unreviewed. The all-order reduction works independently of that bound and of the starting density comparison. No priority claim or change in the overall Earth–Moon interval is intended.

## Reproduce the checks

Use Python 3.9 or later without additional packages. In a POSIX shell run

    sha256sum -c SHA256SUMS
    python3 verify.py | diff -u checks.txt -

The first command checks the files. The second recomputes the numerical results and verifies the labelled example. The verification is of finite calculations and colourings. The general arguments, including minimum-order reasoning and Hall's theorem, are given on paper.

* report.tex is the LaTeX source. Compile with pdflatex.
* profiles.json stores the numerical high-degree lists grouped by length. An entry of 156 is the whole range from 156 upwards. Non-high degrees, placements, extra edges and exterior graphs are not part of a list. The independent branch uses the stronger selection within an independent minimal set on page 4.
* sphere.py constructs the icosahedron from two poles and a belt of ten triangles, then subdivides all triangular faces twice. Each edge gets one common midpoint, and each face is replaced by its four subtriangles. This construction preserves a sphere triangulation. The second layer is a relabelling. In example.json the permutation maps a common vertex label to its second-layer label in the original subdivided sphere.
* The locked colouring in example.json has -1 at the deleted centre. The free colouring colours every vertex. Colours and vertices are zero-based. verify.py tests each colouring, computes the lists by looking at neighbours outside the two rims, and tests all 2^11 assignments. It then checks every intermediate recolouring on every edge.
* search.py is the optional construction script. It writes example.json in its current directory. Run inside a fresh copy if regenerating the example. The saved graph and colourings suffice for verification, with no dependence on search or random-number conventions.

## Context and attribution

The earlier Earth–Moon research files are the starting point. Relevant project notes at revision 4f4496a5ff83a75e508af5702e71c5292ea83896 include the following.

* research/S003_UPPER_BOUND.md and sessions/S042/PRIOR_ART.md record the earlier order bound of 89, attributed to Digvijay Patil, Observation 7.1.1 (https://doi.org/10.5281/zenodo.22103613), and the density comparison from Kostochka and Yancey, Theorem 6 (https://arxiv.org/abs/1408.0846).
* upper-bound/agent-2/DEFICIT_AND_SIMULTANEOUS_FOLDING.md describes completion incidence and connected low-patch extension. Here the completed simple union is a minimum-order counterexample and both layer degrees are counted even on shared edges.
* upper-bound/agent-3/RAINBOW_LOCKS_AND_LOW_CAPACITY.md analyses rainbow constraints, including cycle lists. upper-bound/agent-4/ISOLATED_DEFECT_BARRIER.md uses permuted subdivided icosahedra. The example in this package is a separate 162-vertex instance with explicit exterior colours, an exhaustive boundary test and an explicit repair. The stronger separation properties in that project family are not assumed for this instance.

The earlier density references are given for context from the project's records. The proof on two boundary cycles uses only planar completion, Euler's formula, minimality and elementary counting. The optional tree argument additionally uses Hall's theorem.
