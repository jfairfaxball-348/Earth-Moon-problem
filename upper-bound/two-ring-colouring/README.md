# Earth–Moon research from twelve starting colours to two rings

The target is to colour every finite simple union of two planar graphs with eleven colours. **The interval remains 9 through 12.** A graph that *requires* twelve colours has chromatic number twelve. A displayed twelve-colouring alone gives only an upper bound on that graph.

**[Read the six proof notes in one PDF](earth-moon-proof.pdf)** with a one-page guide and bookmarks. To rebuild the review copy, run `python3 collect-proof.py` in this directory with pdfLaTeX and pypdf 6 installed. These optional tools are separate from the finite checks.

The [latest draft](interfaces/ORDERS.md) proposes eleven-colourability through order **114**, which would require at least **115 vertices** for a twelve-chromatic witness. The argument and its earlier inputs await independent mathematical review. The 86-page collection ends with the [order-105 draft](deficit/README.md) on pages 60–86. The two later drafts are available separately in Markdown.

In a minimum-order obstruction with deficit D = 6n − 12 − e(G), each cut of size W with at least two vertices on each side satisfies **W + D ≥ 20**. The proposed bound rises to **21** if both sides have at least three vertices. See PDF pages 61 and 81–83. Pages 62–64 give the stronger spanning count without a common-neighbour assumption. Pages 79–80 treat one split vertex and an arbitrary-order cut comparison. Pages 84–86 constrain the number of surviving colour labels and the deficit of a side with small potential drop.

1. [Original potential and lifting arguments](twelve/report.pdf) on pages 2–11.
2. [Eleven colours through order 99](through-99/report.pdf), including the two-cycle calculation and the exclusion of deficit one at order 100.
3. [Excluding order 100](through-100/report.pdf), including an arbitrary-order cut lemma and the remaining zero-deficit argument.
4. [Cuts in two triangulations](critical-cuts/report.pdf), including the order-101 argument, restrictions at 102 and 103, and a ten-site illustration of the recolouring step.
5. [Nonspanning identifications](nonspanning/report.pdf), including the twenty-edge cut lemma and the proposed exclusions of 102 and 103.
6. [Deficit and eleven colours](deficit/report.pdf), including orders 104 and 105, two cut bounds with overlaps, weighted clique counts and critical quotients.
7. [Shared neighbourhoods and eleven colours](overlap/README.md), including the repeated-edge restriction, a count valid at every order, and the proposed exclusions through 111.
8. [Repeated cliques and triangulated rotations](interfaces/README.md), with the proposed exclusions through 114, a stronger count at all orders and the [fixed-colour comparison](interfaces/ANCHOR.md).

For the separate approach via reversible recolouring, start with [Moving the uncoloured vertex](moving-vertex/report.pdf). It gives sufficient conditions valid at arbitrary order. The 642-vertex example on pages 7 and 10 defeats two proof attempts even though it admits seven colours. One attempted proof freezes all vertices of degree thirteen. The other replaces the neighbours sharing a colour by a set chosen solely by size. The [three-slide proof](slides/README.md) now repairs every one-hole eleven-colouring on that example in at most seven slides.

## Results and evidence

These are research drafts, with finite certificates where indicated. The original files retain their own sources and replay instructions. The original notes build on project work through revision `4f4496a5`. They make no claim of priority or independent review.

| Stage | What is established or proposed |
| --- | --- |
| [42-vertex control](earth_moon_12_to_6.py) | For the [project witness](../../validation/degree11_witness.json), first fit uses twelve colours and every pair of classes conflicts. An explicit six-colouring and exhaustive exclusion of five give the exact answer six. |
| [Starting classes](reverse/README.md) | On each of two nine-chromatic examples, the chromatic numbers of all 4,095 nonempty unions of the twelve starting classes are certified. Recolouring small unions can fail. |
| [Terminal tests](terminal-tests/README.md) | Two graphs needing ten fail the planar split. Eighteen examples admitting a split need nine. |
| [Two pairs](two-pairs/README.md) | A proposed computer-assisted classification through order 15 for two disjoint marked pairs with exactly one equality forced in every nine-colouring. Includes compressed reverse unit propagation proofs. |
| [Three matches](three-matches/README.md) | Small blocks, their possible drawings, and restrictions on attachments. |
| [Ten colours through order 26](through-26/README.md) | A proposed finite-order theorem and restrictions on six terminal configurations. |
| [Minimum order for twelve](twelve/README.md) | The draft proposes eleven-colourability through order 94. It supersedes the [first argument](twelve/first/). This would give a **lower** bound of 95 for a witness if one exists. Adding leaves would give unbounded orders of connected witnesses, without implying anything about the maximum order of critical ones. |
| [Two marked faces](all-orders/README.md) | The reduction selects a degree-eleven centre after completing the two layers. The 1,408 degree multisets per ring split leave the exterior and the arrangement of neighbours open. The 162-vertex example requires an exterior change. |
| [Moving the uncoloured vertex](moving-vertex/README.md) | Reversible moves, conditional extension theorems, a family with unbounded maximum degree, a check with a shared edge, and the 642-vertex obstruction to the coarse score inequalities. Independent of the proposed order bound. |

### Bounded repairs

[Seven slides suffice](slides/README.md) gives a sufficient criterion on arbitrary finite simple graphs. Both labelled examples pass, including all induced subgraphs.

### Connection to the rooted inequality cores in the earlier draft

The [order-95 analysis, page 10](twelve/report.pdf) leaves candidate first lifts of sizes 50, 61 and 72. In the size-50 row the first merged pair cannot be joined in one page by a path internal to the omitted set. Indeed the quotient core would have order 49, while the [one-page contraction inequality](../vertex-squeeze/README.md#2-size-of-one-inequality-core) gives order at least 56. In particular the two spokes at the deleted centre would be on different pages. This conditional restriction alone leaves the row open. The [follow-up comparison](through-99/report.pdf) treats all three rows via a different argument.

## Reproduce the finite checks

From this directory run `sh replay-all.sh`. Use a POSIX shell, Python 3.10 or later with assertions enabled, a C++17-capable g++, sha256sum, mktemp and diff. The script runs in a disposable copy, checks the supplied manifests, runs the finite verifiers, compiles the small C++ checkers and compares recorded logs where supplied. No network, SAT solver or external Python packages are required. The report PDFs and editable sources are included. Optional search and typesetting commands are separate from verification.

Replay tests the certificates and selected arithmetic. Arguments about all orders, exhaustiveness of mathematical reductions and applicability of cited results require reading the proofs. In particular a larger minimum order alone cannot lower the universal upper bound.
