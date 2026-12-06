# Reference face-domain addition of a new 9-cycle

Retain the reference split of the old 38-label, 193-edge root. Add an induced 9-cycle with arbitrary old contacts such that each new connected component on either page, including isolated vertices, uses one old face from the [certified reference rotations](../2026-12-06-exact-two-face-stars/README.md). Under this contact-domain condition, nine colours suffice for **every page assignment** up to cyclic relabelling or reflection with the page names fixed. The planar realizability check may re-embed old pages; it does not assert that this contact-domain condition exhausts arbitrary re-embeddings.

The proof uses the fixed old nine-palette alone for every listed pattern. Tree branches extend outward because every new vertex still has at least two choices.

| Binary page pattern | Literal cuts | Clauses | Extra palettes |
| --- | ---: | ---: | ---: |
| `000000000` | 48 | 88,718 | 0 |
| `100000000` | 86 | 88,791 | 0 |
| `100010000` | 104 | 88,837 | 0 |
| `100100000` | 94 | 88,827 | 0 |
| `100100100` | 144 | 88,897 | 0 |
| `101000000` | 124 | 88,857 | 0 |
| `101001000` | 146 | 88,899 | 0 |
| `101010000` | 156 | 88,909 | 0 |
| `101010100` | 132 | 88,897 | 0 |
| `101101000` | 88 | 88,853 | 0 |
| `101110100` | 130 | 88,899 | 0 |
| `110000000` | 112 | 88,845 | 0 |
| `110001000` | 126 | 88,879 | 0 |
| `110010000` | 124 | 88,877 | 0 |
| `110010100` | 146 | 88,911 | 0 |
| `110011000` | 88 | 88,853 | 0 |
| `110100000` | 116 | 88,869 | 0 |
| `110100100` | 78 | 88,843 | 0 |
| `110101000` | 148 | 88,913 | 0 |
| `110101010` | 148 | 88,917 | 0 |
| `110101100` | 194 | 88,963 | 0 |
| `110110000` | 74 | 88,839 | 0 |
| `110110100` | 114 | 88,883 | 0 |
| `110110110` | 330 | 89,095 | 0 |
| `111000000` | 102 | 88,855 | 0 |
| `111001000` | 98 | 88,863 | 0 |
| `111001100` | 100 | 88,869 | 0 |
| `111010000` | 66 | 88,831 | 0 |
| `111010100` | 136 | 88,905 | 0 |
| `111011000` | 96 | 88,865 | 0 |
| `111011010` | 212 | 88,977 | 0 |
| `111011100` | 232 | 88,997 | 0 |
| `111100000` | 66 | 88,831 | 0 |
| `111100100` | 134 | 88,903 | 0 |
| `111101000` | 108 | 88,877 | 0 |
| `111101010` | 268 | 89,033 | 0 |
| `111101100` | 272 | 89,037 | 0 |
| `111101110` | 374 | 89,127 | 0 |
| `111110000` | 82 | 88,851 | 0 |
| `111110100` | 206 | 88,971 | 0 |
| `111110110` | 428 | 89,181 | 0 |
| `111111000` | 110 | 88,875 | 0 |
| `111111010` | 204 | 88,957 | 0 |
| `111111100` | 196 | 88,949 | 0 |
| `111111110` | 404 | 89,137 | 0 |
| `111111111` | 140 | 88,846 | 0 |

The checker reconstructs the domain constraints, checks each geometric clause from a literal nonplanar subgraph, regenerates the propositional proof, and verifies it with an external DRAT checker. The archived digests record the original checked traces rather than duplicating megabytes of proof text.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json /path/to/drat-trim --out patterns --verify --complete-all-assignments 9
