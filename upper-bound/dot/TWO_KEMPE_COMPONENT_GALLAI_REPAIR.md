# Two-Kempe-component sufficiency for a Gallai list lock

30 Dec 2026, 15:25 UTC. New exact arbitrary-length repair theorem for one fixed color pair. Uses block-incidence system, not graph-size search. Applies to actual rank-tier Gallai components (minimum degree11 tier in particular), including arbitrary higher graph order and degree.

Let C be a connected tight Gallai component with d_C(v)+d_U(v)=q, U properly q-colored, and suppose C not extendible from the resulting lists. All upper anchors at each v are rainbow. Choose two distinct colors a,b. Let K_1,...,K_m be all (a,b) Kempe components of U (connected components induced by those two colors). Independently choose whether to interchange a,b on each component; proper coloring of U remains.

**Theorem.** If SOME subset of these Kempe components can be interchanged to make C extendible, then interchanging just ONE or just TWO components already suffices.

Proof. For singleton C, if it ever extends then it loses a rainbow condition, requiring a,b upper anchors in different components: interchange just one makes a duplicate. Now nontrivial Gallai C:
- If a vertex has both an a-colored and b-colored anchor in different Kempe components, swap just one and obtain duplicate color at that vertex, list surplus, so done.
- Otherwise any v with both colors sees them in the same component, and any combination of swaps preserves their distinctness. A v with exactly one of a,b among its anchors simply changes missing color according to that single component's bit. Thus for any subset swap all lists remain exact degree, all indicators for other colors unchanged, and l_a (availability indicator for a at all vertices of C) is affine additive in the independent swap bits. l_b changes by the opposite vector.
- Let M be full-column-rank block-incidence matrix, p_a,p_b the baseline binary palette indicators of a,b. If any single-component swap gives a linear inconsistency or nonbinary solution M p=l for either a or b, C becomes extendible by the exact Gallai bad-list characterization. Done. Otherwise assume every single-component swap leaves C uncolorable.
- For each K_i its vector change has unique block coefficient delta_i in {-1,0,1}^{blocks}. The opposite color's change is -delta_i. For any subset S the unique putative block indicator vectors are p_a+sum_{i in S}delta_i and p_b-sum_{i in S}delta_i, by linearity. Other colors unchanged. Their total at each block is unchanged, so if all entries are binary, block palette cardinalities remain correct and the list decomposition is a true obstruction.
- At a fixed block B, because every single-component swap is bad, any nonzero delta_i(B) must have the same sign: +1 if p_a(B)=0, -1 if p_a(B)=1; also p_b(B) must be opposite p_a(B). If two components have nonzero coefficients on the same block, swapping exactly those TWO makes that block indicator outside {0,1}, hence extends C. If no two overlap in support, any subset swap leaves both vectors binary, hence C is bad under every subset.

This proves the theorem.

## Precise robust Kempe structure

If C cannot be repaired by any one/two swaps for the given pair, then it cannot be repaired by any subset, and:
- any vertex seeing both a and b anchors sees them in the same Kempe component;
- a block whose palette contains both or neither of a,b is unaffected by any component swap (binary indicators have no possible opposite change);
- a block whose palette contains EXACTLY one of a,b has exactly one controlling Kempe component. At most one follows from nonoverlap support; at least one because swapping ALL components globally interchanges a,b and hence toggles this block palette;
- two incident blocks at a vertex v containing opposite labels a and b must have the same controller (otherwise swapping one would give duplicate membership of a or b in the incident block palettes at v);
- if v sees exactly one of a,b as a forbidden upper label, the incident block containing the other available label is controlled by that forbidden anchor's actual Kempe component (all other incident blocks contain neither label). This follows by comparing availability toggle at v and the block membership toggle.

In particular, an end block B of C has a common forbidden upper-label set F across its noncut vertices, and a common list P_B=[q] minus F there. For a in F, b in P_B, all a-colored anchors of its noncut vertices lie in the SAME actual (a,b) Kempe component if the list lock survives all one/two swaps. For a,b both in F, their two anchors at any given noncut vertex must lie in the SAME Kempe component, irrespective of other vertices.

For minimum tier q=11, all these anchors have d_U<=11. If a appears at two distinct upper anchors of those noncut vertices and the pair-lock survives for every color pair, then each such a-anchor has a neighbor of EACH b in P_B (to support a nontrivial Kempe path reaching another a-anchor), and also each b!=a in F (because it must connect to the different-color anchor at its own root). This forces every split-color anchor a in that end block to see all TEN other colors within U, so d_U>=10. Consequently if any such split-color anchor has d_U<=9, some one/two Kempe swap repairs C (indeed a suitable missing neighbor color gives a single-anchor swap).

These are actual necessary constraints for robustness against a fixed color pair or all pairs; not every bad component is robust in this sense. In a globally minimal defect state, a successful swap may transfer a defect to another X-component, so the theorem is a local repair reduction rather than an assertion of full coloring. The transfer obligations can now be investigated for one or two whole Kempe components, instead of arbitrary subsets of unbounded alternating components.

## Next step

Analyze transfer capacity of these one/two Kempe swaps and simultaneous constraints. For a fixed pair, every full bad-state condition is linear in swap bits once anchor-rainbow equality constraints are enforced, via M p=l with binary p. This suggests exact small-color conflict models and potential global exchange principles. The local theorem means no unbounded search over subsets is necessary to repair a specific initial Gallai lock. Universal bound remains12.
