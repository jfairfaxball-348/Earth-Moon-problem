# Exact seven-transfer atlas on the order-38 root

Retain all 193 edges of the labelled order-38 root. Change the old pages of exactly seven edges, allowing arbitrary re-embedding. There are **1,772,867,299,104** labelled choices. Exactly **170,977** leave both pages planar, and **41** of those have no feasible six-edge subset. Thus restricting to one-edge additions to the feasible six-transfer atlas would miss these 41 assignments.

The replay starts with every sorted three-edge prefix. If a literal Kuratowski subdivision is already present in a prefix page, any successful completion must move out one of its retained eligible edges. The cover branches by the least such edge chosen, rechecking all active masks at each stage. If none is active, it branches by the least next choice. This partitions the eligible seven-edge subsets without a monotonicity assumption. The independently checked archive contains 8,490 and 2,798 literal subdivision masks after including all inherited cuts. NetworkX independently checks both pages of all 170,977 surviving assignments. Old edge indices are zero-based in lexicographic order.

This is an exact old-page census. It neither classifies new contacts nor raises the lower bound.

    g++ -O3 -std=c++20 screen.cpp -o /tmp/screen-seven-transfers
    python check.py ../2026-12-06-all-drawing-single-stars38/full.json.gz ../2026-12-06-three-transfer-atlas38/atlas.json.gz ../2026-12-06-four-transfer-atlas38/atlas.json.gz ../2026-12-06-five-transfer-atlas38/atlas.json.gz ../2026-12-06-six-transfer-atlas38/atlas.json.gz atlas.json.gz /tmp/screen-seven-transfers
