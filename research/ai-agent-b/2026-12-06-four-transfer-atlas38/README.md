# Exact four-transfer atlas on the order-38 root

Keep the labelled 38-vertex, 193-edge root and switch exactly four old edges to the opposite page. Allow arbitrary re-embedding of the resulting pages. This checks every such labelled four-set, not just extensions of previously feasible transfer patterns.

| Outcome | Four-edge choices |
| --- | ---: |
| Both pages planar | 4,569 |
| At least one page nonplanar | 56,027,191 |
| Total | 56,031,760 |

**Nine feasible four-sets have no feasible three-edge subset.** In particular, a search that only takes one more move after a feasible three-set would miss them. The archive lists all feasible combinations in the old union's lexicographic edge order. The positive control is a page assignment only; these results do not certify any new contact support or change the lower bound.

The replay verifies 1,261 obstruction masks for page 1 and 502 for page 2 by contracting each literal degree-two subdivision path and checking K5 or K3,3. For any one of these obstructions to occur in a switched page, every required incoming edge must switch in and none of its retained edges may switch out. The C++ enumerator applies that exact rule to every four-set; the lists left uncovered by the obstructions must match the claimed feasible sets. NetworkX independently checks both pages on every positive. It also checks which positive sets lack a feasible three-subset using the [complete three-transfer atlas](../2026-12-06-three-transfer-atlas38/README.md).

    g++ -O3 -std=c++20 screen.cpp -o /tmp/screen-four-transfers
    python check.py ../2026-12-06-all-drawing-single-stars38/full.json.gz ../2026-12-06-three-transfer-atlas38/atlas.json.gz atlas.json.gz /tmp/screen-four-transfers
