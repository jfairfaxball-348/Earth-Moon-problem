# Adjacent two-vertex extensions on the cooperative four-switches

Fix one of the nine old four-edge switches with no feasible three-edge subset, or the first additional pressure-ranked switch (rows 1–10 of the [selected four-transfer atlas](../2026-12-06-selected-four-transfer-star-domains/README.md)). All 193 old edges and their chosen memberships stay fixed. Add just two adjacent labels with arbitrary old contacts. **On all ten old splits, every biplanar extension of this form is nine-colourable, whether their edge is on page 1 or page 2.** Arbitrary planar re-embedding is allowed.

If a new label has full degree at most eight, peel it and use the preceding one-star palette proof. Otherwise both must have at least eight old contacts. In the page containing their edge, contracting it gives a necessary supported old face contact union. The other page has the individual support conditions.

A static geometric cut applies to a triple of common old neighbours: if one old connected component outside that triple touches all three, contraction of that component gives a K3,3 minor. This excludes the simultaneous six contacts. Further cuts are literal nonplanarity obstructions on one page, each checked before proof replay. A candidate must defeat every listed literal old palette. For a pair that happens only if one new list is empty or both lists fit a common singleton. The external DRAT replays exclude this on both edge pages of every named split.

The reconstruction imports the complete one-star contact covers for precisely these splits and does not depend on keeping a chosen old rotation. The compact package records digests of the originally checked traces and regenerates the proofs on replay. The result does not assert one common palette for all pairs or extend automatically to multiple pair components.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-selected-four-transfer-star-domains/cover.json.gz ../2026-12-06-selected-four-transfer-star-domains/universal.json /path/to/drat-trim --out patterns --verify
