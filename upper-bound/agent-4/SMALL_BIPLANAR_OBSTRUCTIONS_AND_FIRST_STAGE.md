# Small biplanar obstructions and first-stage proof status

9 December 2026 — Agent 4. Companion to [check_small_biplanar_obstructions.py](check_small_biplanar_obstructions.py), introduced at b32b4ee5131a08898168e3fc5c2943e4201b0853. Scope: independently replayed finite geometric exclusions, not a standalone proof of the first-stage independent K8 hitter or an improvement of the universal Earth–Moon bound.

## 1. Exact finite exclusions

**Computer-assisted theorem:** neither K9 nor K10 minus the three edges of a triangle (equivalently K7 joined to an independent triple) is biplanar.

Suppose a graph X on n vertices has a partition of its edges into two planar graphs P and Q. Augment P on the same n vertices to a maximal simple planar graph T. The augmentation is allowed to use edges outside X and edges originally in Q: we are only using T as an auxiliary triangulation. All edges of X outside T belong to Q, so X-E(T) is planar. Thus to disprove biplanarity it suffices to enumerate all unlabelled simple spherical triangulations on n vertices and check all inequivalent placements of X on their vertex sets, or simply all placements of the missing edges. For K9 the residual graph is the complement of T. For K10 minus a triangle it is that complement with all edges among the designated three vertices removed. There is no shared-rotation assumption and no requirement that T itself be a subgraph of X.

### Completeness of the generator

Every simple spherical triangulation with n>4 has a contractible edge. Here is an elementary proof. By Euler, some vertex v has degree d between 3 and 5. Its cyclic link is a simple d-cycle. Any extra edge between two nonconsecutive link vertices is a chord drawn on the other side of the link from the star at v. These chords are noncrossing, so there are at most d-3 of them. At most 2(d-3)<d link vertices are incident to such chords. Choose a link vertex u incident to none. The edge uv has exactly the two common neighbours given by its incident triangular faces. Contract uv, suppress the two duplicate edges, and retain the simple planar graph. Exactly three edges and one vertex are lost, so the result has 3(n-1)-6 edges and is a simple spherical triangulation. The base n=4 is K4.

Conversely the inverse of such a contraction is a vertex split: choose two different neighbours of the merged vertex in cyclic order, duplicate the endpoints of one contiguous arc of the link at the new vertex, move the arc's interior neighbours from the old vertex to the new one, and add the edge between the old and new vertices. This is precisely split_graph. The other arc gives an isomorphic graph by interchanging the two split vertices. All cyclic endpoint pairs are enumerated. The generator uses one planar embedding of each graph; simple maximal planar graphs on at least four vertices are 3-connected, so their spherical embeddings are unique up to reflection (Whitney). Reversal does not affect the set of unordered endpoint pairs. Therefore induction from K4 covers every triangulation up to graph isomorphism. Degree sequences and Weisfeiler-Lehman hashes merely bucket the graphs; actual isomorphism is tested within each bucket. Equal hashes never cause nonisomorphic graphs to be discarded. NetworkX supplies the graph-isomorphism and planarity algorithms; this is a reproducible computational proof using those implementations, not a formal proof assistant certificate or an explicit per-instance Kuratowski witness archive.

### Replay evidence

The checker was replayed locally from byte-for-byte identical source, verified by Git blob hash d9656ef3b95fa87c25dc64ff090fc7115bfccd5b, with NetworkX 3.6.1. Output (excluding the library's informational WL hash warning):

```
n=4: 1 triangulations
n=5: 1 triangulations
n=6: 2 triangulations
n=7: 5 triangulations
n=8: 14 triangulations
n=9: 50 triangulations
K9: all 50 complement tests nonplanar
n=10: 233 triangulations
K10 minus triangle: all 27960 complement tests nonplanar
```

The 27,960 tests are 233 times binom(10,3)=120. The counts are unlabelled triangulations, with every possible labelled triple tested on each representative. The total is 28,010 complement planarity tests. No biplanar survivor; no GHA jobs. Run without Python's -O option, since the checker uses assertions.

## 2. First-stage reduction: exact scope

The existing [K8 overlap rigidity theorem](K8_OVERLAP_EXTERIOR_RIGIDITY.md) establishes for an actual 12-vertex-critical graph with maximum degree 12 and no K9 that all K8 intersection components are singleton cliques or isolated pairs sharing three or seven vertices. For a three-overlap pair a common-triangle representative is saturated, so it can be selected without external conflict. For seven-overlap pairs the common seven candidates have external degree at most four; singleton K8 candidates have external degree at most five. Palette and freezing restrictions are in the linked proof.

The external exploratory [first-stage paper](https://rstation.ai/problems/earth_moon/papers/98) reports an independent K8-hitting theorem via biplanar linking and geometric obstructions. The replay above certifies the two small forbidden graphs independently of that paper, but does not verify every premise or prove the linking/selection induction. The external page could not be reopened in the present documentation audit; no uninspected text is represented as an independently reconstructed proof. The previous discussion's statement about a shorter first-stage route should therefore be read as a conditional route, not as a completed internally established K8-hitting theorem. Until the linking argument and its applicability to the present isolated-component setting are recorded and checked, retain the first-stage dependency explicitly.

The imported Cranston–Rabern clique-bound result is [Graphs with chi=Delta Have Big Cliques](https://doi.org/10.1137/130929515), preprint [arXiv:1305.3526](https://arxiv.org/abs/1305.3526). The earlier programme's required thresholds for Delta=12,11,10 are 8,7,7 respectively; the present replay checks the geometric obstructions, not the published clique-bound theorem.

## 3. Branching-pool work and continuation

The exact dual-transversal-matroid formulation of exposed nodes of compatible maximum matchings is already recorded, in stronger form, in [MATCHING_MATROID_CONFLICT_BOUND.md](MATCHING_MATROID_CONFLICT_BOUND.md). That note uses Gallai–Edmonds to handle arbitrary branching and proves the Hall rank-deficiency identity, K4,4 exclusion, and all-order sufficient criteria via imported topological matroid-transversal results. The four-clique star has exposure matroid U_(2,3) on its three leaves, each with five private candidates. A basis chooses two distinct leaves; after parallel extension by those candidates the independent-base condition is exactly the desired compatible private selection for that star. Matroid representation alone does not imply graph-independent selection. The stronger existing theorem covers pure nontrivial pair forests of total deficiency at most five, and arbitrary deficiency at conflict degree at most four; it does not settle arbitrary degree-five conflicts or all mixed components.

In particular, any pure nontrivial pair-forest failed selector has a pool with rank loss k>=6, 15k/2 <= p <= 9(k-1), and p-2q <= 7(k-1), where q counts degree-five candidates inside the pool. Those sites have all five exterior neighbours in the pool, are degree eleven in H, and have a unique neighbour in the original I in the maximum-degree-twelve setup. Exploiting their private fibres, mixed triangle-overlap components, and the first-stage geometric linking remain the main obligations. The current note does not claim novelty or re-audit every inherited local or geometric theorem. The universal interval is still 9 <= chi_2 <= 12.
