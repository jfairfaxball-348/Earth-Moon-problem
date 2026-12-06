# Ambient triangular faces close two-edge apex repairs for root 01

This covers all replacements of up to two old edges of the fixed root 01, followed by adding a universal apex. Old page assignments and old proper palettes are not pinned. The earlier unrestricted two-edge repair proof dealt with roots 02 and 03.

The root's old two-vertex cut and the five-connectivity of a saturated biplanar cover force any nontrivial repair in scope to add two edges across the named cut. The old minimum degree, exact number of replacements and palette clauses use the same reasoning as the [two earlier repair refutations](../2026-12-06-unpinned-two-switch-repairs/README.md).

This proof adds a relaxation of the necessary face structure. A saturated biplanar split consists of two triangulations. In their union of triangular face lists, each literal edge belongs to exactly two selected triangles, both incident with it in its own page. The triangles are distinct, and a triangular face cannot occur in both layers because the layers are edge-disjoint. We use a Boolean for each potential triangular face and require the exact coverage at every present edge. A selected triangle requires all its edges to be present. **The formula deliberately forgets page colours.** Every genuine biplanar split still supplies a model of these necessary constraints.

The checked ledger contains the proper-colour assignment constraints and cut clauses, with no uncertified geometry blocks or omitted colour probes. Independently rebuilding and refuting its ordinary CNF therefore excludes every repair in the stated root 01 scope.

Run the portable verifier with NetworkX, python-sat and an external drat-trim executable:

    python verify.py --drat-trim /path/to/drat-trim
