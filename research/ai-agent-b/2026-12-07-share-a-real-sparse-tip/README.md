# Share one real tip, or keep several tips free

The [sparse bridge splice](../2026-12-07-grow-sparse-donors-by-real-bridges/README.md) has two useful literal variants.

**Share a real tip.** Choose Agent A's 19-label base in which tip 18 is isolated on the bridge sheet and belongs to every K8. At each splice, identify both the ordinary hinge and the newly supplied isolated tip with their old labels. On the bridge sheet the extra tip identification is a vertex sum at an isolated vertex. On the opposite sheet the two pieces meet along their real common hinge–tip edge. The replacement bridge still works and the next hinge is again adjacent to the tip on the other sheet. The checked donors are **26/119 (57+62)** and **47/221 (106+115)**. Each step adds seven labels and 34 edges.

The exact-nine lower bound survives the extra loopless identification; the nine-word extends with the two shared colours fixed. A clique spanning the private portions of two pieces has at most one private vertex from each, since the only new cross edge is the bridge. Thus every K8 lies in one original piece and still meets tip 18. The shared tip is a real vertex in every displayed layer, not a projection.

**Keep the tips separate.** Alternatively align every added chart so its isolated tip is on the same sheet, without identifying the tips. Put a guard star on those previously isolated labels on that sheet. The guarded controls are **36/158 (76+82)** with three actual guard spokes and **68/302 (146+156)** with seven. No residual reaches the guard on either sheet. The literal connected components, colourings and splice histories are checked. This differs from the closed dense-centre grid, and gives more than the single guard contact in the original pendant selector.

These are exact-nine pieces, not a witness. For a guarded common-tip donor, leaving tip 18 as the sole missing contact is not a usable repair: two separate lobes that each supply a K7 adjacent to both guard and tip form disjoint K9-minus-edge pieces with the same missing edge. Any same-page path in one supplies the forbidden edge in the other. Leave further genuine apertures rather than simply adding all the other guard spokes.

    python audit.py literal-*.json.gz.b64
