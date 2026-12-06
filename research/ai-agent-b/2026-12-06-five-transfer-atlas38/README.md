# Exact five-transfer atlas on the order-38 root

Retain the labelled 38-vertex, 193-edge root and move exactly five old edges to the opposite page. This census allows arbitrary re-embedding on both pages.

| Outcome | Labelled five-edge choices |
| --- | ---: |
| Both pages planar | 17,495 |
| At least one page nonplanar | 2,117,983,033 |
| Total | 2,118,000,528 |

**Ten feasible five-edge choices have no feasible four-edge subset.** The archived indices use the lexicographically sorted 193 edges. This does not address new contacts or change the lower bound.

The exact screen uses a four-edge prefix. If a verified literal obstruction already lies in a prefix page, the only way the final switch can remove it is to move out one of its retained old edges. The fifth edge must therefore lie in the intersection of the retained-edge masks of every obstruction active on the prefix. Edges outside that intersection are covered immediately. Survivors are checked again against all literal obstructions, including those that become active on the fifth switch. The checker accounts for every prefix completion; the optimization is not a monotonicity assumption on feasible transfers.

Independent replay validates 2,513 literal subdivision masks on the first page and 933 on the second. It checks both pages of every surviving assignment separately with NetworkX and compares the exact list with the archive. The count of cooperative-only choices uses the [complete four-transfer atlas](../2026-12-06-four-transfer-atlas38/README.md).

    g++ -O3 -std=c++20 screen.cpp -o /tmp/screen-five-transfers
    python check.py ../2026-12-06-all-drawing-single-stars38/full.json.gz ../2026-12-06-three-transfer-atlas38/atlas.json.gz ../2026-12-06-four-transfer-atlas38/atlas.json.gz atlas.json.gz /tmp/screen-five-transfers
