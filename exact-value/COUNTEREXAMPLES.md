# Counterexamples to candidate proof mechanisms

| Proposed implication | Counterexample and scope |
|---|---|
| Biplanar graphs admit homomorphisms to biplanar representatives of uniformly bounded order. | Given a proposed bound $j$, the rooted construction $W_j$ defeats every target of that order or smaller. Its chromatic number is exactly nine for $j\ge1$. [Proof](PROVED_RESULTS.md#no-bounded-family-of-biplanar-targets) |
| Choosing four-colourings of both layers and merging whole intersection classes always achieves eleven, or even fifteen. | Two uniquely four-colourable path cubes on 505 vertices have a $K_{16}$ conflict quotient for every pair of layer four-colourings. They admit a common five-colouring. [Witnesses and proof](PROVED_RESULTS.md#the-sharp-limit-of-merging-whole-refinement-classes) |
| The complete two inventories of block-size profiles determine whether all alignments are covered. | On five vertices the same inventories give 112/120 and 120/120 covered alignments at four colours. Even the expected numbers of common partitions coincide. [Orbit controls](INVESTIGATION.md#controls-and-an-exact-census) |
| A sufficiently high constant coverage probability certifies universal coverage. | At eight colours the isolated-vertex extensions of the Sulanke pages have coverage $1-1/(N)_{11}$ for every $N\ge11$. An uncovered alignment exists at each order. [Proof](INVESTIGATION.md#an-exact-rare-failure-law) |
| The second-moment count of potentially missed permutations always detects complete coverage when combined with layer automorphisms. | The tree-complement five-vertex control is completely covered but the integer bound permits 21 missed alignments and the smallest double coset has size eight. The matching control verifies that the criterion can succeed. [Exact moments](certificates/orbit_controls.json) |

Each example addresses the stated implication. Which of nine, ten, eleven or twelve is the universal ordinary chromatic threshold remains open.
