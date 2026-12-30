# Apex contraction of arbitrary affine regions

30 Dec 2026. Direct all-order geometric repair using actual affine invariants, complementary to terminal chromatic/density reductions. Related component-cover apex in BIPLANAR_CUT_PAIRING and Szeider identification in main. Applies to ANY full-payment affine region and signed profile, irrespective of boundary size/high degrees. Unconditional.

Let G be minimum-order biplanar non-11-colorable, D full-payment affine region, H=G−D. Every profile p has boundary invariant w_u=sum_{v∈D~u}p_v, equal class total s=sum_D p_v in EVERY 11-coloring H.

## Full two-page connectivity forbids nonzero-total profile

If |D|>=2 and induced D CONNECTED IN EACH page, contract D in both plane layers independently onto same apex z, preserving all boundary adjacencies in union. Result H+z biplanar, smaller (suppress duplicate edges). Its proper 11-coloring restricts H, with z color absent from EVERY boundary neighbor of D. Its w-weight zero ⇒ s=0 for EVERY profile.

Thus full-payment affine region with SOME nonzero total profile AND both-page connectivity immediately reducible, no degree, high chromaticity, size or bootstrap-sink hypothesis. Clean wheel one-page so not covered. After mixed-page growth/gluing check geometry FIRST. It suffices if one connected D component in each page covers full support of one nonzero-total exterior profile.

## Partial component-cover weighted barrier

Choose any connected component A1 of D first induced page and any A2 of second. Contract them to common z in respective layers, delete rest D, preserve H. Smaller biplanar H+z. Let U be outside vertices reached by these chosen components in either page. In some H coloring one color avoids U, hence w-weight on H−U must equal s. Therefore

    sum_{u∉U,w_u<0}w_u <= s <= sum_{u∉U,w_u>0}w_u.

Replace crude sums by extrema over independent subsets of H−U if useful. For s<0 missing negative mass at least |s| for EVERY component pair. With several profiles P_D, any p annihilating exterior aggregate rows outside U must have s(p)=0, i.e. s functional belongs to span of missed boundary row functionals. This is exact rank-and-geometry barrier. One witness combination nonzero s supported inside cover pays. No sign coherence assumption.

## Zero-total profiles: active boundary vertices cannot coalesce with apex

Even if every s=0, both-page-connected D has strong geometry. Let u∈H with w_u≠0 in some profile. Contract D to z in both pages. If u,z can be identified in EACH page preserving planarity (e.g. u has actual contacts to D in both; more generally cofacial in both contracted embeddings, or different components), do so. Smaller biplanar graph colors; lift to proper H by assigning u merged color. Every OTHER boundary neighbor of D adjacent to merged apex, so merged color class weight exactly w_u. But s=0 from previous, contradiction. Therefore every active boundary vertex of a two-page-connected region is geometrically blocked from coalescence in at least one page; cannot touch D in both pages. More generally any independent boundary set I jointly drawable with apex gives s=sum_{u∈I}w_u for all profiles.

Next: grow/merge regions to both-page connectivity while retaining nonzero-total profile (or force active both-page boundary port). This is weaker target than swallowing all highs or achieving 10colorable exterior. Obstacles: union-connected D may disconnected on either page; s-functional can vanish upon gluing. Use partial cover inequality in one-page stationary settings. No universal occurrence theorem yet.
