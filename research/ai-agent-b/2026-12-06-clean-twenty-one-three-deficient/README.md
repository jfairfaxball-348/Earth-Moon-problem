# No critical 21-edge tail with exactly three deficient vertices

Let a K₇ in the eight-critical 15-label donor factor H
have a 21-edge tail on the other eight labels. For
H with 59 or 60 edges, the only three-deficient profiles
are (1,1,1) and (1,1,2) respectively. Neither admits
an eight-vertex-critical factor.

The [three-deficient Gallai-forest
restoration](../2026-12-06-clean-close-twenty-edge/README.md)
applies without requiring equal deficits. For each
component after deleting the three deficient labels,
some compatible ordinary colour tuple must block that
component alone, or deleting a vertex there would not
restore colourability. The residual graph has five
vertices and at least three edges, since at most eighteen
tail edges can meet the deleted set. The same complete
catalogue of five-label Gallai forests covers it.
We enumerate all attachments, qualifying equality
patterns of the blocking colours and their remaining
block palettes. With unequal deficits, label symmetry
is used only among vertices of equal deficiency.

No generated configuration satisfies all the ordinary
vertex-deletion checks. Run `python3 verify.py --out replay.json`
for the complete standard-library replay.

After the
[two-deficient exclusion](../2026-12-06-clean-twenty-one-two-deficient/README.md)
and the earlier equality and single-deficient cases,
the only remaining profile at this tail edge count is
a 60-edge factor with four unit-deficient vertices.
That case is not covered here.
