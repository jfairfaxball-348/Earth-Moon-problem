# Rank-tier Gallai list obstruction and independent component permutation theorem

30 Dec 2026, 15:12 UTC. A new all-order alternative to nine-reserve odd-cycle approach: color integer harmonic ranks directly using eleven colors. Main result is a global exact restriction on a Gallai-tier obstruction that survives every permutation of the upper component colors, including arbitrarily many and large upper components. This is not an original-order enumeration.

## 1. Direct rank coloring

Use levels from DISCRETE_HARMONIC_LAYERING_TIGHT_FOREST. For a vertex v of level h, write U2(v), U1(v), E(v) for counts of neighbors >=h+2, at h+1, at h, so A(v)=2U2+U1+E<=11. Color the higher prefix G_{>h} properly with [11]. The available list at v has size at least 11-U1-U2>=E(v)=d_{G_h}(v). Consequently a same-level connected component C can be colored if it is not a Gallai tree, or if some vertex's list has size above its degree in C. Any uncolorable C has simultaneously:

    A(v)=11, U2(v)=0, U1(v)+d_C(v)=11,
    all higher contacts of v are in next tier and rainbow.

The degree-list obstruction characterization (Borodin, Erdos-Rubin-Taylor; see statement in original authors' graph coloring work or the displayed Theorem 2 in https://archive.birs.ca/files/2016/16w5120/files/Kostochka.pdf#page=7 and [Brooks' Theorem and Beyond](https://www.dwest.web.illinois.edu/pubs/brooks.pdf)) says that lists on a connected uncolorable C are represented as a disjoint union of block palettes:

    L(v)=disjoint union_{B block containing v} P_B,
    |P_B|=chi(B)-1 (clique or odd cycle block).

For singleton use its empty list separately. Biplanar no-K9 gives e(C)<=4(|C|-1), hence total next-tier anchor incidence >=3|C|+8 for every nontrivial C. A clique end block K_b has each noncut vertex seeing identical sets of 12-b>=4 higher colors; an odd cycle end block has identical 9-color higher sets. If all its upper contacts are forward tight, the cross-level graph is a forest; total distinct higher endpoints >=2|C|+9 (at least the edge count minus |C| plus1).

The highest tier never obstructs: its lists are full eleven and a Gallai connected 11-regular graph is impossible with clique cap8 (end block has noncut degree<=7 or2). Need extend each lower tier jointly; the following theorem addresses obstructions robust to permutations of the already colored prefix.

## 2. Exact upper component permutation theorem

General setting, not requiring biplanarity or levels: C connected finite graph, upper graph U disjoint and adjacent to C by arbitrary edges. Fix any proper coloring of U by palette [q]. For each connected component K of U, independently permute the q labels by pi_K. Let L_pi(v)=[q] minus colors at upper neighbors of v. Assume for every v,

    d_C(v)+|N_U(v)| <= q.

**Theorem.** If C has upper neighbors in at least two connected components of U, then there is some choice of the independent permutations pi for which C is L_pi-colorable. More precisely, if C is uncolorable for EVERY permutation, all upper neighbors of C belong to ONE connected component of U (unless upper neighborhood empty).

Proof. By degree-list theorem each list is tight in every assignment, else C extends. Thus the inequality is equality everywhere, all upper neighbors are always rainbow, and C is a Gallai tree. If v had upper neighbors in distinct upper components, choose their independent permutations to produce equal colors, yielding a surplus. Hence all upper neighbors of each individual v with any upper anchor are in one upper component K(v). In particular for any fixed color a, the indicator l_a(v)=1_{a in L_pi(v)} is a function of only pi_{K(v)} (or constant when no upper neighbors).

Suppose |C|>=2. Form the 0/1 vertex/block incidence matrix M, rows v, columns B, with M(v,B)=1 when v belongs to B. This matrix has linearly independent columns: in a leaf block, a noncut vertex's row selects just that block, so zero linear combination forces that block coefficient zero; delete that leaf block's noncut vertices, repeat on remaining block tree. The last block also has nonzero column. Thus for each color a, the vector p_a of binary block-membership indicators is uniquely determined by linear relations M p_a = l_a, because palette unions are disjoint at each vertex. In particular p_a is a fixed linear function of l_a (use any left inverse of M). For each block B, p_a(B) therefore decomposes as a constant plus a sum of functions of individual independent permutation variables pi_K.

An additive function of independent variables, taking only values 0 and1, can depend nontrivially on at most one variable. Indeed, fixing all the others, the difference between any two values of a nonconstant summand is a nonzero integer; if two summands were nonconstant, choose their maxima vs minima independently to produce range >=2. The function p_a(B) is nonconstant on the full assignment space, since all upper permutations can be composed with the same global palette permutation, and uniqueness of block palettes then permutes every block palette in the same way. Each block has 0<chi(B)-1<q: for a clique with q+1 vertices the incidence assumption allows no anchors and C containing that block cannot have attachments at its vertices; if C is exactly this clique, the theorem premise of two upper components is false; otherwise articulation would have d_C>q, impossible. Other blocks have palette size<=q-1; q=1 or2 exceptional full-palette odd-cycle/K2 cases likewise have all degrees q and cannot attach or share a block. Thus p_a(B) changes under some global permutation. So it depends on exactly ONE upper component K_B(a).

By global color-label symmetry K_B(a) is independent of a: composing all permutation variables with the same label relabeling is a bijection that changes no variable identities and sends p_a(B) to p_b(B) for any a,b. Call this component K_B. Moreover block palette P_B(pi) = pi_{K_B}(P_B(identity)), because its complete dependence only on pi_{K_B} lets us replace all other variables by that same permutation and use global equivariance.

If incident blocks B,D at a vertex v belonged to different upper components, their nonempty palettes could be made to intersect by independent permutations, contrary to the disjoint union requirement. The block-incidence tree is connected, therefore ALL blocks of C have the SAME K_B=K_0. Hence every L_pi(v) varies only with pi_{K_0}. For any v with upper contacts, 0<|N_U(v)|<=q-1 because d_C(v)>=1, so its forbidden set varies nontrivially with pi_{K(v)}. Necessarily K(v)=K_0. All upper contacts of C are in one component. For |C|=1, the conclusion follows directly from the rainbow property. This proves theorem.

Special cases q<=2 can also be handled directly: connected C with an upper contact and degree<=q is a path when q=2, and possible odd-cycle or full-palette obstruction with no attachments does not meet theorem hypotheses. No hidden dependence on size of U or C.

## 3. Consequences and limitation

For discrete harmonic rank coloring, any single same-level component with upper contacts in >=2 higher-prefix connected components can be extended by permuting a fixed higher coloring. A hypothetical C that fails throughout the entire permutation orbit has all anchor contacts to one connected component at higher ranks. Its anchor incidence >=3|C|+8 is forced into that same component, not many arbitrarily separate pieces. This replaces a local single-vertex exchange condition by an exact block-incidence linear constraint at arbitrary original order.

Several C's may require incompatible permutations of the same upper components; success for each individually does not prove simultaneous success. If their sets of upper components are disjoint, independent choices DO suffice. More generally this sets up a constraint satisfaction problem whose variables are entire connected-component color permutations and whose bad events are actual Gallai list obstructions. Need a global no-conflict or density/geometry contradiction.

Universal bound remains12. No new finite graph generation; rank-tier list obstruction conditions and all-order permutation result are self-contained apart from standard degree-list characterization.
