# Three matches and occupied faces

The seven-page report gives the mathematical argument. The archive supplies finite certificates for the two smallest three-match blocks, four excluded matrices, critical subgraph tests, and the geometric and colouring facts needed for the assembly and exterior bounds. All three block types admit nine colours. The Earth–Moon problem and the six specific attachments remain open here.

## Verification

Extract into a writable directory. With a POSIX shell, Python 3.10 or later and g++ with C++17 support, run

    sh replay.sh

No solver, graph library, network connection or repository checkout is required for verification. Keep assertions enabled. The script builds cores and rup, regenerates cores.txt, and prints progress. Compare with replay.log. Report source is included for optional pdfLaTeX compilation. The replay checks the finite parts of the argument. It does not formalise the mathematical deductions in the report.

## Contents

* graphs.json supplies edge lists and cyclic neighbour lists on two layers, the marked isomorphism E_map, and the six terminal rows in order 1, 2, 3, 6, 9, 10. Labels start at zero. The layer field in each row is one-based as in the report. Each pattern records the colour classes in order on S with colours numbered by first appearance. The graph X is the previous 15-vertex example for two disjoint pairs. Its marked pairs are 01 and 34. Graph E uses the previous project labels and split.
* blocks.py verifies spherical rotations, absence of shared edges within each split, all colour partitions up to permutation, mode counts, the isomorphism, induced edge maxima, nonedge witnesses, triangle signatures and colour-class sizes.
* cores.cpp and paths.py verify the critical graph enumeration and the table on page 3. The first number in each line of cores.txt is p. The rest are neighbour masks of the complement on its displayed 2p+1 sites. Isomorphic repetitions cause no problem. The K10 case is treated by hand.
* matrices.py generates all six templates. The digits count neighbours of types ac, ad, bc, bd in this order. On the four marked sites the missing pairs are ab, bc, cd.
* surfaces.py and check_splits.py generate necessary clauses without additional cuts for all six matrices. Both positive cases are checked against actual rotations. For each excluded case a compressed file supplies a reverse unit propagation proof. The standalone verifier rup.cpp checks every addition through the empty clause. Deletions are omitted, so the database retains all previously verified consequences.
* contacts.py checks the complete list of three-request types, the six previously isolated terminal sets, and the restricted subsets of roles in each pattern. skeletons.json contains 376 pairs of cyclic orders. Each key encodes r, the two edge sets and the two ordered tripod lists as a Python tuple string. The first r vertices in each layer are the roles. The remaining vertices are tripod centres, in order of requests on that layer. Extra role edges and overlap between skeleton layers are allowed. Duplicate edges can be discarded after inserting patches.
* An absent certificate is never used as evidence that a drawing is impossible. For any remaining role subset the verifier checks the necessary bounds on its size, its all-role neighbour capacity and, for five roles, its completion using the triple requests and their edges alone. Each full triple is recorded separately even when several project to the same role triple. The two layers restrict contacts separately. For three requests in one layer on three roles the impossibility follows directly from K3,3.
* solve.py is optional generation code using python-sat 1.9.dev27 and NetworkX 3.4.2. Run only in a scratch copy if desired. It can overwrite the compressed proof files. Different solver versions may choose different drawings. The supplied positive drawings are already in graphs.json. The 376 small skeletons are direct existence witnesses. No search for them is needed to verify the results.

## Inputs and references

Project inputs were taken from Earth-Moon-problem at revision 4f4496a5ff83a75e508af5702e71c5292ea83896.

* X comes from lower-bound/agent-b/2026-12-12-fractional-signed-relay/certificates.json under selector.
* E comes from lower-bound/agent-b/2026-12-13-native-reciprocal-match-transfer/cert.json under iff at index 1.
* The previous notes Incompatible terminal colourings and Two pairs and nine colours supply the row numbering and motivation. The six sets and required contacts used here are verified directly. The earlier search over other sets and the earlier two-pair minimality theorem are outside this replay.
* J. Battle, F. Harary and Y. Kodama, Every planar graph with nine points has a nonplanar complement (1962), gives the obstruction K9.
* T. Gallai, Kritische Graphen I (1963), gives the critical graph decomposition. For Gallai's small-order critical edge bound see Theorem 1 at https://kostochk.web.illinois.edu/docs/2016/cca14-y.pdf#page=2 as referenced in the project's lower-bound/agent-b/2026-12-10-split-terminal-square/README.md. With k=10 and n=10+p, the lower bound on twice the number of edges is 9n+p(10-p)-2 for 2 <= p <= 8.

The assembly theorem applies to any split of the three specified blocks. The stronger six-row bounds use the supplied assignments up to relabelling and exchange of layers. All counterexample restrictions assume minimum order among all biplanar graphs without a nine-colouring. No independent peer review or priority search is claimed.
