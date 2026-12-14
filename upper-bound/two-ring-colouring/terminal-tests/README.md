# Incompatible terminal colourings in the Earth–Moon problem

Read note.pdf for the mathematical argument. The Earth–Moon interval remains 9 through 12. The two graphs proved to need ten colours do not admit a planar split. The eighteen large examples with a planar split all need exactly nine.

## Reproduce the checks

Extract this archive into a writable directory. Use a POSIX shell, Python 3.10 or later, and g++ with C++17 support. No network access or third-party Python packages are needed for verification. Leave assertions enabled. Running the script regenerates several output files in its own directory.

    sh replay.sh

Compare the output with replay.log. The script runs the following checks.

* verify.py walks the oriented faces of the supplied rotations. It checks the two individual blocks, every edge deletion of the 24-vertex join, the 39-vertex core and the hypotheses for its outside paths and stars. It enumerates the colour partitions and tests all six- and seven-terminal subsets of the two specified splits. It writes exceptions.json.
* sparse.py generates the 32-vertex join and verifies the ten-colouring. The lower bound and geometric argument appear on page 2. They use the classical theorem that every planar graph on nine vertices has a nonplanar complement, due to Battle, Harary and Kodama.
* contacts.py enumerates the actual contact requirements that still fail the sufficient test. It writes contacts.json and checks the row counts.
* pressure.py applies terminal deletion and minimises the necessary incidence counts. It writes bounds.json corresponding to page 6. A surviving set of classes in this program means a set that the test could not complete. These are necessary conditions for a minimum-order counterexample.
* examples.py reads realised.json and verifies all 18 actual graphs and all 46 colouring witnesses without importing the optional builder.
* spheres.py generates all small labelled triangulations. It writes tri4.in through tri7.in. The C++ program completion.cpp uses them to check the general results on distinct terminal colours. The assignment counts are counts within this enumeration, with complete unions omitted.

The scripts run in a few seconds on the test machine. Rebuilding note.pdf is optional and requires pdfLaTeX with TikZ. Optional regeneration of realised.json uses build_examples.py with NetworkX 3.4.2 after running the normal checks. The output graph data and the verifier are sufficient without that package.

## Graphs and labels

All vertex and colour labels start at zero. Layer numbers in the summary JSON files and the note start at one. Arrays of layers in the graph files start at index zero. Each rotation is a list giving the neighbours of each vertex in cyclic order on its layer.

In graphs.json, X and E are the two input graphs, H is the seven-terminal example and join10 is the explicit ten-colouring of the dense union. The map of E into the union is [0,1,3,4,15,16,17,18,19,20,21,22,23]. The list omit_one contains a nine-colouring for each edge deletion in lexicographic order of the union edges. The three graph entries include both edges and rotations. The larger examples in realised.json encode edges directly by the symmetric rotations.

The order of the 18 examples follows the ten rows of contacts.json and then the order in each row's minimal array. A pair in a profile requires a component of the indicated exterior layer to touch both endpoints. A triple also supplies its three pairs. Each profile is minimal by inclusion of pairs and triples for that particular row. Every minimal profile needs at least ten pairs, even though the intersection of all profiles in one row may have only nine. The note's 46 colourings count patterns separately across graphs.

## Input provenance and limits

The two blocks were extracted from the Earth-Moon-problem workspace at revision 4f4496a5ff83a75e508af5702e71c5292ea83896.

* X comes from lower-bound/agent-b/2026-12-12-fractional-signed-relay/certificates.json under selector.
* E comes from lower-bound/agent-b/2026-12-13-native-reciprocal-match-transfer/cert.json under iff at index 1.
* H uses a separate 24-site construction with X on labels 24 through 38. The labelled rotations certify it directly.
* The sealed-pair argument on page 2 is related to the project's lower-bound/agent-b/2026-12-10-sealed-two-root-seams/README.md.

The attached checkers use local copies of all graph inputs. The counts for X and E assume these specific layer assignments. Alternative assignments may change the surviving sets. A failed reduction says only that this test cannot certify an extension. The size conditions use a graph of minimum order among all biplanar counterexamples to nine colours. They do not apply automatically to every graph of chromatic number ten. The work is a computational research note with no claim of priority or independent peer review.
