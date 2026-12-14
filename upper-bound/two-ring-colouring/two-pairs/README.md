# Two pairs and nine colours

Read report.pdf for the classification and its proofs. The two previous graphs X and Y have nine-colourings. The classification establishes the smallest biplanar graph that forces exactly one equality on two disjoint pairs, together with uniqueness at that size. The result does not determine the general Earth–Moon number. No independent peer review or priority search is claimed.

## Replay

Use an extracted, writable directory with a POSIX shell, g++ supporting C++17, and Python 3.10 or later. No Python packages, solver, Internet access or project checkout are needed for verification. Leave assertions enabled.

    sh replay.sh

Allow about 20 seconds on a machine comparable to the test machine. Compare output with replay.log. The script builds two executables and regenerates cores.txt. Verification uses the supplied proof files directly. The report can optionally be rebuilt from report.tex with pdfLaTeX.

## Reading the proof package

* blocks.json contains X, Y, E and the ten previous terminal rows, plus the four replacement maps and a relabelling from matrix 3110 to X. Vertices and layer arrays are indexed from zero. In the ten previous records, the field layer uses 1 and 2, consistent with the earlier table. The layer order of Y has been reversed from its project source.
* blocks.py walks the oriented faces using the cyclic orders, checks the Euler characteristic of each connected layer, disjoint edge sets, exact nine-colour patterns, edge and face containment at the four maps, and the overlap counts. It also independently recomputes the signatures of the six open rows. The earlier note is included for context. Its full previous search is outside this replay.
* cores.cpp enumerates potential complements of 10-critical subgraphs under the size and edge bounds in the report. Each row in cores.txt begins with p and gives the neighbour masks on the 2p+1 displayed vertices. The unlisted vertices are universal in the original graph. The generator uses only proven necessary tests and can retain isomorphic copies. The counts in the printed tables are computational cases, not counts of isomorphism types.
* closures.py verifies the small single-edge cases and all possible double deletions with permitted extra edges. It tests simultaneous equality by covering the complement of the quotient with at most nine cliques. An unsuccessful colouring search is accepted only if the original graph has a nine-clique. The K10 case has the separate counting proof on page 4.
* templates.py lists the six matrices and builds their labelled graphs. The pairs are 0,1 and 2,3. The common triple is 4,5,6. The other old triple is 7,8,9. The outside clique is 10 through 14. Matrix cells run in row order.
* cnf.py constructs the necessary conditions for two triangulations. A positive edge literal denotes layer 0. Each face variable denotes a particular triangle on its layer. Five additional bits per layer mark which terminal matching edge each outside component may touch. The extra cycles in cuts.json for 3002 are explicit necessary link constraints. Their use needs no assumption about a preferred drawing.
* check_splits.py regenerates each formula and sends it with the corresponding compressed proof to rup.cpp. Each added clause must pass reverse unit propagation, up to the empty clause. Deletion lines have been omitted, which leaves a stronger database of already proved consequences. The verifier also checks a satisfying assignment derived from the actual drawing of 3110 as a positive control.
* generate.py and linkcuts.py are optional generation scripts using python-sat 1.9.dev27 with Glucose 4 and CaDiCaL. Generation is unnecessary for replay. If regenerating in a scratch copy, run linkcuts.py before generate.py, then rerun the checks. Different solver versions can produce different proof files.

## Provenance

The previous project inputs were read at revision 4f4496a5ff83a75e508af5702e71c5292ea83896 of Earth-Moon-problem.

* X comes from lower-bound/agent-b/2026-12-12-fractional-signed-relay/certificates.json under selector.
* Y comes from lower-bound/agent-b/2026-12-11-free-pin-reference-nand/certificate.json under source_tile.
* E comes from lower-bound/agent-b/2026-12-13-native-reciprocal-match-transfer/cert.json under iff at index 1.
* The single-edge arguments use the project's lower-bound/agent-b/2026-12-10-split-terminal-square/README.md and lower-bound/agent-b/2026-12-13-Moser-four-port-return/README.md. The classification does not assume that these exclusions extend to any larger family.

The mathematical inputs include Gallai's critical graph decomposition theorem (T. Gallai, Kritische Graphen I, 1963), the classical result that K9 is not biplanar (J. Battle, F. Harary and Y. Kodama, Every planar graph with nine points has a nonplanar complement, 1962), Hall's marriage theorem and Euler's planar bound. The finite checks supplement the arguments in the report. They are not a complete formalisation of these arguments.
