# The four remaining near-saturated seam trials are excluded

The [four-seam theorem](../2026-12-06-near-saturated-four-seam/README.md) rejected 24 of 28 saved 23-vertex, 125-edge trial graphs. This refinement rejects the other four as well, with static formulas and external DRAT. These are labelled trial cases, not an exclusion of the entire two-hub construction.

## The extra saturated-page constraint

In the setting of the four-seam theorem, let D be the triangle in the saturated page T and h the fourth seam vertex. The paw's fourth edge lies on the deficient page, so h is not adjacent in T to any vertex of D. The triangle alone must disconnect T: otherwise deleting h from T−D would leave it connected, since h's full neighbour cycle survives the deletion of D.

The graph T−D has exactly two components. Each of its components attaches to every vertex of D by three-connectivity of T; three components would yield a K3,3 minor of the planar graph T. Removing h does not disconnect its component (again its neighbour cycle survives), and does not empty it since h has degree at least three. Thus the two components of T−D−h coincide with the two sides of the full graph's four-cut. Vertex h lies on one of those sides in T, so every contact from h to the other side is on the deficient page.

Consequently each edge of D must have a common neighbour on **both** sides in T, adding h to its chosen side. These are the two triangular faces incident with that edge, since D is separating. The two T restrictions, obtained by adjoining D to its two sides, are individually triangulated. The deficient page must still have the unique quadrilateral of the four-seam theorem.

All four supplied graphs fail the resulting literal choice test. The independent checker reconstructs the static face and seam CNFs and externally checks fresh DRAT refutations for all four. No learned geometry clauses or colourability assumptions are needed to exclude their biplanarity.

Run with NetworkX, python-sat and a local external drat-trim executable:

    python verify.py --drat-trim /path/to/drat-trim
