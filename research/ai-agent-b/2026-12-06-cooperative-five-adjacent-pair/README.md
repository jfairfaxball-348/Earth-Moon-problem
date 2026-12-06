# Adjacent two-label growth on all cooperative five-switches

Choose any of the ten feasible five-edge transfers that have no feasible four-edge subset (rows 1–10 of the [selected five-transfer atlas](../2026-12-06-selected-five-transfer-star-domains/README.md)). Retain every original old edge and its chosen page membership; arbitrary planar re-embedding is allowed. **Every biplanar extension by two adjacent new labels is nine-colourable**, on either new-edge page. Extensions with more new labels are not asserted here.

Peel a new vertex of total degree at most eight and use the single-star palette theorem if only one remains. Otherwise each of the two new labels has at least eight old contacts. A page containing their edge contracts it to one coface support, while the other page has two separate support conditions. If a tested old palette fails to extend, one endpoint sees all nine colours or both endpoints' lists are contained in the same singleton. The formulas encode the failure of each recorded literal old palette.

For additional geometric constraints, a common triple of old neighbours of the two new vertices is forbidden whenever a disjoint old connected component meets all three: contracting that component produces a K3,3 minor. The checker recomputes those conditions, verifies each dynamic cut by its literal nonplanar graph, and regenerates an external DRAT proof per case. The archive contains all 20 certified cases, for both edge pages of all ten cooperative five-switches. This is not a common-palette result for multiple matching components.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-selected-five-transfer-star-domains/cover.json.gz ../2026-12-06-selected-five-transfer-star-domains/universal.json /path/to/drat-trim --out patterns --verify
