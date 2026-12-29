# List rigidity of the other known one-high 8-critical graph

29 Dec 2026, 03:11 UTC. **Exact local list characterization (integer coefficient replay); does not exclude the graph.** In Theorem18, one known F1 is the cone over M=C5[3,2,3,3,2], with high universal w. This note gives strong palette restrictions replacing the open list-colour problem, and demonstrates why simple Catlin-cone contraction is insufficient: K2 join M is biplanar.

## 1. Weighted five-cycle list theorem

Label bags 0..4 with sizes3,2,3,3,2; bag0 has internal vertex degree6, all other vertices degree7. Graph M has13 vertices,44 edges, alpha2. Let A be bags1+2 (a K5), B bags3+4 (another K5), C bag0 (K3). Give vertices in C lists of size>=5 and rest size>=6. Then M is uncolourable from these lists **iff**:
- every vertex of A has the same six-element list S, every vertex of B has same six-element T;
- |S∩T|>=5, every C list is contained in S∩T.

If S=T, all lists contained in six colours, impossible by alpha2 and order13. If S != T, intersection size5. Each of S\T and T\S consists of one colour and is available only in its own K5, so at most two vertices use these extra colours; eleven others need five colours, impossible.

For necessity, exact Alon–Tarsi coefficient check shows any list at a high-size vertex (A or B) of length>=7 permits colouring, even if all others minimum. Thus A,B lists length exactly6. If two adjacent vertices x,y within A or within B have different lists, choose a colour c in L(x)−L(y) and assign it x. Other vertex lists shrink by at most one where adjacent x except y. Exact capped polynomial check of the remaining graph gives colourability for edge types (1,1),(1,2),(2,1),(2,2) and refl. These span both K5 regions, so lists constant within each. If a C vertex has colour absent from either S or T, there is neighbour y in corresponding bag1 or4 with such a difference. Again precolour x∈C with it, and the (0,1) cap polynomial check succeeds. Hence each C list contained in intersection, which must have >=5 elements.

[cone_list_coeff_verify.py](cone_list_coeff_verify.py) reconstructs weighted graph, checks seven explicit integer monomial coefficient witnesses with correct caps and total degree, via exact signed orientation recursion (coefficients -1,1,-1,-1,1,1,-1). Uses no external packages. Original modular frontier code was also tested independently (nonzero for same seven types, zero for certain unused types). No assertion of reducibility for unused cap cases.

## 2. Apply to F=K1 join M

In hypothetical minimum-order non-11-colourable biplanar G, suppose induced F with all M vertices low, w high and degree<=23. Colour J=G−F with eleven colours. Before w is coloured, low vertices in A,B have lists>=7 (F degree8, G degree<=12), C lists>=6 (F degree7). w list>=11−(d_G(w)−13)>=1. For every available p in w list, give w=p; the effective M lists meet hypotheses of Section1 and cannot colour. Thus all A original lists equal seven-set S', all B equal seven-set T', both contain L(w), and |S'∩T'|>=6. Every C original list contained in S'∩T': if c outside that intersection, it is outside L(w) and hence remains in effective C list after w colour, forbidden by theorem. Thus outside palettes on A and B are constant four-sets P_A,P_B, possibly differ by one colour; every C palette and w palette contains P_A∪P_B. All ten A/B vertices necessarily degree12 in G, having four distinct exterior colours; if P_A≠P_B, also all C vertices degree12 (five distinct exterior colours). All assertions hold for EVERY 11-colouring of J.

For H=K5 and w degree17 (minimum possible for this cone F since w has all13 low M plus other4 highs), its only exterior neighbours are the other four high vertices, a clique. Thus L(w) size7, forcing S'=T'=L(w). Palettes all A/B and w equal the four high colours; C palettes contain them. Hence every such exterior site s (neighbor of A/B or w) is non-free for every F vertex by identification lemma. Likewise a site meeting both A and B forces non-free to all F even when palettes differ, since its colour in both. This implies K1 join F biplanar, but that is NOT contradictory.

## 3. Cone K2 join M is indeed biplanar

Exact planar-split CEGAR search restricted to this graph (no lower-bound campaign): 1199 iterations, 36+35 edge split in [cone2_weighted_split.json](cone2_weighted_split.json). Independently checked exact edge coverage/disjointness and planarity of each layer with NetworkX. Thus cannot hope to extend Catlin's original cone nonbiplanarity proof directly to this weighted cone. This is a negative result for the proposed upper-bound mechanism, not new lower-bound search or a novelty claim. [cone2_split_search.py](cone2_split_search.py) reproduces the search (positive witness is faster to check). The graph with THREE universally joined vertices has 44+39+3=86 edges on16, exceeding Euler biplanar84; even if the two new exterior universal vertices not adjacent, 85>84. Therefore a possible next geometric target is two distinct exterior contracted branch sets each reaching all of F, or another palette-driven surgery rather than one cone.

Other one-high F remain open. No global bound improvement.