# Partial apex contraction via Gallai block-cover obstructions

30 Dec 2026. Unconditional minimum-order biplanar argument. Extends [AFFINE_APEX_CONTRACTION.md](AFFINE_APEX_CONTRACTION.md) beyond nonzero-total affine profiles and [GALLAI_COMMON_COLOR_HIGH_REMOVAL.md](GALLAI_COMMON_COLOR_HIGH_REMOVAL.md) beyond BK. Actual all-order geometric repair condition.

Let D be an induced connected set of original degree11 vertices in minimum 12-critical biplanar G. D is Gallai tree; every proper 11-coloring H=G−D yields lists of size>=d_D(v). In any bad degree-list assignment, for each color c its availability set A_c={v∈D:c∈L(v)} is a union of vertex-disjoint whole blocks (canonical palette theorem). This applies even when every affine block-zero profile has total zero.

Choose A1⊆D and A2⊆D each connected in its respective planar layer (can be single vertex), contract A_i in page i to same apex z, delete remaining D vertices in each page, preserving H. If |D|>=2, graph H+z smaller and biplanar; minimality supplies an 11-coloring. Its apex color is absent from outside vertex union U touched by either chosen page component. Define

    S={v∈D: N_H(v)⊆U}.

Every v∈S has z color available. Thus **if S is not contained in any union of pairwise vertex-disjoint whole blocks of D, the region pays**. This is weaker geometry than covering ALL boundary support of a nonzero-total affine profile: only cover outside neighbors of sufficient internally obstructing positions.

Examples:
* If D has no whole-block partition and S=D, reduction, even when total vector lies in span of block rows (verified such Gallai trees exist in gallai_cone_audit.json).
* If u,v are private vertices of DIFFERENT blocks B1,B2 sharing a cutvertex, no union of vertex-disjoint blocks covers both u and v (each belongs only to its own block). It suffices to cover all exterior neighbors of u and v, no requirement on other D vertices or region-wide connectivity in either page.
* If a chosen covered vertex lies in a singleton component (no blocks), common color directly pays it; size-one D contraction does not reduce order unless deleting other vertices/regions simultaneously, so use proper smaller quotient.

The internal cover test is exact on finite block/vertex incidence tree and the reduction has no graph order cap. If S can be covered, no conclusion just from partial apex availability; remaining uncovered vertices might also have apex color available.

## Multiple apices and connected components

More generally construct a smaller biplanar quotient by choosing disjoint connected deletion parts for each of several apex labels in each page (the page-specific part may differ), contracting those and deleting unused D vertices. Let an apex clique Z survive in the union quotient, so its proper colors are all distinct. Each gives forced availability on S_z={v∈D:N_H(v) covered by that apex's outside neighborhood}. In a bad Gallai assignment, each z color must be assigned a vertex-disjoint block collection covering S_z; at each block B the number of distinct apex colors assigned there cannot exceed its palette size (|B|−1 for clique, 2 for odd cycle). Thus if no such collection family satisfies per-block capacities, contradiction. This is a finite local cover/capacity certificate of an arbitrary-size region. If D disconnected with multiple Gallai components, require the obstruction independently in EACH component to restore all; alternatively restore other components greedily/through another proven payment. Do not infer arbitrary apexcovers can be drawn or that apices receive different colors without their actual quotient adjacency.

This offers a physical layerwise occurrence target weaker than both-page connectivity of a full nonzero profile: only need shared access to private positions in intersecting Gallai blocks, or distinct apex colors oversaturating an endblock. It can be combined with existing quotient closure/greedy restoration if the extra removed vertices are restored before D while preserving the corresponding absent labels (needs explicit check). No universal occurrence proof yet.
