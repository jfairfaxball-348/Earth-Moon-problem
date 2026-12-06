# Exact six-transfer atlas on the order-38 root

Keep the labelled 38-vertex, 193-edge root graph and move exactly six old edges to the opposite page. Both pages may re-embed arbitrarily. Of the 66,364,016,544 ways to choose six edges, **57,864** leave both pages planar. The other 66,363,958,680 are nonplanar on at least one page. **21** of the feasible choices have no feasible five-edge subset, so extending just the known planar five-transfer assignments would miss them. This census does not classify new vertex attachments and does not raise the lower bound.

The exact cover starts with a sorted three-edge prefix. If it contains an active literal nonplanarity obstruction on a page, any completion must move out at least one still-available edge of that obstruction. Branch by *which first* available obstruction edge is moved out, disallowing earlier choices in later branches. If there is no active obstruction, branch by the least next chosen edge. Re-evaluate the obstruction conditions after each move. The covered completions, counted by binomial coefficients, plus final survivors account for the entire deck. This argument does not assume feasible transfers are monotone.

The independent checker validates the 4,766 and 1,633 obstruction masks as literal subdivisions and runs a separate planarity implementation on both pages of all 57,864 surviving assignments. Edge numbers are zero-based in the lexicographically sorted root edge list. The 21 cooperative-only assignments are obtained by comparing the five-subsets against the [complete five-transfer census](../2026-12-06-five-transfer-atlas38/README.md).

    g++ -O3 -std=c++20 screen.cpp -o /tmp/screen-six-transfers
    python check.py ../2026-12-06-all-drawing-single-stars38/full.json.gz ../2026-12-06-three-transfer-atlas38/atlas.json.gz ../2026-12-06-four-transfer-atlas38/atlas.json.gz ../2026-12-06-five-transfer-atlas38/atlas.json.gz atlas.json.gz /tmp/screen-six-transfers
