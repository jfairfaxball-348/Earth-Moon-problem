# Arbitrarily many isolated high K4 components: private-helper batch repair

30 Dec 2026. Conditional on owner BK9 only, plus published Haxell independent transversal theorem. This extends the new Δ13 K4-free case to an unbounded family containing arbitrarily many K4s and arbitrarily many low-low edges between their neighborhoods. It is not a universal occurrence statement.

## 1. Theorem

Suppose G biplanar, Δ<=13, and H=G[degree13 vertices]. Assume every connected component of H either is K4 or is K4-free. For each K4 component B, suppose there are at least SIX original low vertices P_B having
- at least one and at most three neighbors in B;
- no high neighbor outside B.

Then G is 11-colorable. The sets P_B automatically disjoint. There is no assumption about G[P_B] or edges between different P_B, no order bound, and H's other components need not be 3-colorable.

### Proper 3-colored simultaneous helper selection

Let P=union P_B. The graph G[P] has maxdegree at most11 because each member has at least one high neighbor and original d<=12. Take arbitrary 3-label assignment of all P minimizing the number of monochromatic edges. Each vertex has at most floor(d_{G[P]}(x)/3)<=3 neighbors of its own label; otherwise some other label has fewer and switching reduces the edge count. Retain only monochromatic edges to form conflict graph C, maxdegree<=3. Haxell's theorem: any partition into parts of size >=2Δ(C) admits an independent transversal. Apply parts P_B (size>=6). Select one x_B from each, independent in C. In the original graph these helpers can share edges, but their already assigned labels form a proper 3-coloring. This follows the defective-coloring plus independent transversal trick used in Loh and Sudakov, [Independent transversals in locally sparse graphs](https://www.math.cmu.edu/~lohp/docs/research/2007-jctb-transversal.pdf), section on colored transversals; proof here is immediate. No assumption of independence between low neighborhoods.

### Add high seeds

For K4 B, choose one high h_B adjacent x_B to leave unselected, and one distinct high u_B nonadjacent x_B to carry the helper's assigned label. Both exist because x_B has between one and three neighbors in B. Select the three B−h_B high vertices, giving them the three distinct labels with u_B in same label as x_B. x_B now sees no selected high of its own label in B, and no highs outside B by privacy. h_B loses four neighbors (three clique partners and helper).

For K4-free components of H, independently choose a maximum-cardinality induced 3-colorable subset with minimum internal selected edges. By the saturated clique orbit lemma, every remaining high of those components sees at least four selected high neighbors: exactly3 loss would force an H K4. Component values and labels need not coordinate because H has no intercomponent edges, and all helpers private to their own K4.

Combined S is proper 3-colorable, every original high outside it loses at least four neighbors. Extend the three classes sequentially to maximal independent sets on G, avoiding already reserved other classes (or simply add vertices to any missing selected color until none). Every remaining low loses at least3, every remaining high still >=4. Residual Δ<=9, no K9; BK9 gives8, add3. QED.

## 2. Consequences and actual bottleneck

This settles arbitrary many isolated high K4 components even if their ordinary neighborhoods have maximal cross conflicts, provided enough private nonuniversal contacts. In particular if each K4's 40 outside high incidences are all to private nonuniversal lows, |P_B|>=ceil(40/3)=14, far above6. If a Δ13 counterexample has H consisting solely of isolated K4s plus K4-free components, at least one K4 has <=5 such private contacts, requiring >=40−15=25 outside high incidences to shared-with-other-high or universal-inside-B lows. This is a forced structural alternative at arbitrary graph size. If other components contain K4 but aren't isolated copies, separate unresolved case.

A simpler color-lift proof would need 3|P_B|>=22 and thus eight candidates; defective assignment above reduces threshold to SIX. For actual G[P] smaller Δ one can use |P_B|>=2 floor(Δ/3), with at least1 when threshold zero.

## 3. Remaining universal/private and shared contacts

For a low vertex universal to B one cannot use a single helper with three selected clique highs. One can select two high clique vertices plus a nonadjacent pair of universal low helpers in the third label, giving the two unselected highs four lost neighbors (as in repo Proposition1). With 10 universal lows and no K5 among them, nonedges exist locally, but many components need simultaneous compatible PAIRS, not one helper per component. Haxell above doesn't automatically select such pairs. Shared low contacts across multiple high components also introduce color constraints requiring simultaneous treatment. These are real remaining global cases, not bounded graph orders.

Possible next step: combine the helper batch with the actual saturation orbit clause constraints rather than generate large graph-order examples. Current theorem conditional BK9, universal upper bound remains12.
