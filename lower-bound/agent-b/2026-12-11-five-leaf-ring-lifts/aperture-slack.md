# Full-apex 24/129: exact aperture accounting, not uncovered-edge scoring

Delete the universal apex x. The exact target is equivalent to finding disjoint planar edge sets for its 23/106 old graph, with one face per page whose boundary vertices together cover all 23 old labels. Necessity follows by deleting x from the full drawings, merging its incident faces; sufficiency by inserting x into the two selected faces, assigning each spoke once.

If both old sheets are connected, write d_i for the perimeter of the selected face, C_i for its set of distinct boundary labels, and D for the sum of (face length - 3) over all **other** faces on both sheets. Euler gives a combined old defect of 2(3*23-6)-106=20, hence D=26-d_1-d_2. Full aperture coverage is equivalent to the exact budget
 `D + |C_1 ∩ C_2| + (d_1-|C_1|) + (d_2-|C_2|) = 3`.
So all other nontriangular faces, overlaps and repeated occurrences together cost at most three. This is not a conclusion from a heuristic partial split.

For completeness, if one full sheet leaves x isolated, that sheet already spends 3 of the 3 available full-target planar edges of slack; the other sheet must triangulate. If x is present but a cut vertex, one singleton old component and one larger one cost at least 2 full-target edges; two old components of at least two vertices each cost at least 3; three components cost at least 4. This follows by applying planar Euler separately to each component plus x. Thus at most one sheet can have a disconnected old graph, and only in these tightly bounded cases. Separately, if a full sheet has a component not containing x, the same global planar bound requires a single isolated vertex at most because its deficit is at least three.

These constraints suggest a face-driven native construction: start with a near-triangulation of a long face on each sheet, minimizing duplicated exposed labels, and then arrange the five-leaf rows inside the two almost-exhaustive boundary orders. They do not prove nonbiplanarity.
