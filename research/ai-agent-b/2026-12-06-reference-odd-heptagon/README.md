# Reference-drawing odd heptagon: external boundary checks

Fix the literal order-38 reference page split and face rotations from the [face atlas](../2026-12-06-exact-two-face-stars/README.md). Add an induced seven-cycle and arbitrary old contacts such that each connected component of new edges within either page uses a single one of that page's recorded old faces. Face choices may differ between components and between pages. Keep every old edge and page assignment.

The [fixed old nine-palette](../2026-12-06-unbounded-forest-fixed-drawings/README.md) extends to every biplanar graph in this scope for **every two-page assignment of the seven cycle edges**. Cycle-edge assignments are listed up to rotation/reflection of new labels, without swapping old page names.

| Pattern | Literal geometric cuts | Final clauses |
| --- | ---: | ---: |
| `0000000` | 60 | 63,942 |
| `1000000` | 172 | 64,081 |
| `1001000` | 130 | 64,059 |
| `1010000` | 102 | 64,031 |
| `1010100` | 112 | 64,053 |
| `1100000` | 102 | 64,031 |
| `1100100` | 152 | 64,093 |
| `1101000` | 166 | 64,107 |
| `1101010` | 198 | 64,143 |
| `1101100` | 150 | 64,095 |
| `1110000` | 150 | 64,091 |
| `1110100` | 144 | 64,089 |
| `1110110` | 188 | 64,129 |
| `1111000` | 134 | 64,079 |
| `1111010` | 186 | 64,127 |
| `1111100` | 130 | 64,071 |
| `1111110` | 238 | 64,167 |
| `1111111` | 128 | 64,038 |

Any new vertex has at least two available colours in the fixed old palette. A cycle with any differing lists can be coloured by starting with a colour absent in its predecessor's list and then colouring toward that predecessor; equal lists of size at least three also suffice. Hence a failure would require all seven lists to be the same two-set, so every new contact set sees the same seven old colours. The reconstructed SAT formula encodes that condition, page contact domains, and the two Euler caps. Every learned geometric clause deletes only a contact pattern containing a checked nonplanar subgraph. An external DRAT replay then excludes the remaining formula for each pattern. The receipt retains the trace digests; the verifier regenerates a DRAT trace rather than needing multi-megabyte trace files. Tree branches attached to the cycle are harmless: colour the cycle first, then extend outward using the two-list guarantee.

The package does not assert the result for other old drawings, other odd lengths, or contact sets outside the listed old face domains. The external check reconstructs the CNF from the old atlas and literal cuts, regenerates a proof, and checks it externally; it does not trust the archived solver status. It requires NetworkX, Python-SAT and a DRAT checker compatible with `drat-trim`.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json /path/to/drat-trim --out patterns --verify --complete-seven
