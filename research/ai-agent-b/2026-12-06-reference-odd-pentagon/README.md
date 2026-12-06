# Reference-drawing odd pentagon: external boundary checks

Fix the literal order-38 reference page split and face rotations from the [face atlas](../2026-12-06-exact-two-face-stars/README.md). Add an induced five-cycle and arbitrary old contacts such that each connected component of new edges within either page uses a single one of that page's recorded old faces. Face choices may differ between components and between pages. Keep every old edge and page assignment.

The [fixed old nine-palette](../2026-12-06-unbounded-forest-fixed-drawings/README.md) extends to every biplanar graph in this scope for **every two-page assignment of the five cycle edges**. Cycle-edge assignments are listed up to rotation/reflection of new labels, without swapping old page names.

| Pattern | Literal geometric cuts | Final clauses |
| --- | ---: | ---: |
| `00000` | 72 | 41,998 |
| `10000` | 110 | 42,055 |
| `10100` | 139 | 42,096 |
| `11000` | 78 | 42,035 |
| `11010` | 119 | 42,080 |
| `11100` | 129 | 42,090 |
| `11110` | 115 | 42,072 |
| `11111` | 108 | 42,054 |

Any new vertex has at least two available colours in the fixed old palette. A cycle with any differing lists can be coloured by starting with a colour absent in its predecessor's list and then colouring toward that predecessor; equal lists of size at least three also suffice. Hence a failure would require all five lists to be the same two-set, so every new contact set sees the same seven old colours. The reconstructed SAT formula encodes that condition, page contact domains, and the two Euler caps. Every learned geometric clause deletes only a contact pattern containing a checked nonplanar subgraph. An external DRAT replay then excludes the remaining formula for each pattern. The receipt retains the trace digests; the verifier regenerates a DRAT trace rather than needing multi-megabyte trace files. Tree branches attached to the cycle are harmless: colour the cycle first, then extend outward using the two-list guarantee.

The package does not assert the result for other old drawings, other odd lengths, or contact sets outside the listed old face domains. The external check reconstructs the CNF from the old atlas and literal cuts, regenerates a proof, and checks it externally; it does not trust the archived solver status. It requires NetworkX, Python-SAT and a DRAT checker compatible with `drat-trim`.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json /path/to/drat-trim --out patterns --verify --complete-five
