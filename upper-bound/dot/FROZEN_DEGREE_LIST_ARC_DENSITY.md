# Frozen degree-list arcs constrain arbitrary active profile frontier density

30 Dec 2026. **Unconditional arbitrary-size direct lock obstruction**, different from the uniform-count bicycle theorem and rainbow palette charge. No injectivity assumption. Works for arbitrary aggregate profile spaces in PARTIAL_PAYMENT_AFFINE_BOOTSTRAP.

## 1. Frozen vertices and the unique-arc digraph

Let B be any graph with lists L(v) of size>=d_B(v), admitting a proper list-coloring. Let W be a vector space of real vertex weights such that for EVERY w∈W the weighted color-count vector is fixed over all proper list-colorings of B. Equivalently use row vectors a_v∈W* giving weight at v. Assume every a_v≠0 (each vertex active in at least one profile).

Fix any proper B coloring f. Every vertex is frozen: any legal single-vertex recolor would change its nonzero row contribution in some color coordinate. Therefore every label of L(v) other than f(v) occurs among v's neighbors, and |L(v)|<=d_B(v)+1. There are precisely three possible types:
* Type A, list size d_B: all d_B neighbor colors distinct, one not in L(v), remaining d_B−1 in L(v).
* Type D, list size d_B: one duplicated pair of neighbor colors, all other neighbor colors distinct, all d_B−1 distinct neighbor colors in L(v).
* Type S, list size d_B+1: all d_B neighbor colors distinct and in L(v).

Draw an arc v→u when uv is an edge, f(u) is in L(v), and f(u) occurs uniquely among v's neighbors. Outdegree is d_B(v)−1, d_B(v)−2, or d_B(v) respectively. If t counts D vertices and j counts S vertices, total arcs exactly 2e(B)−|B|−t+j. Every vertex has at most TWO missing unique outgoing arcs on its actual incident edges.

## 2. Nonadjacent incoming pair forces exact additive row relation

Suppose a,b are nonadjacent incoming neighbors of c in the unique-arc digraph. Thus both a and b can receive f(c) once c changes.

If f(a)≠f(b) and c→a is allowed, recolor both a,b to f(c), c to f(a), keep rest fixed. Proper: a,b nonadjacent; f(c) was unique among each's neighbors; f(a) unique among c's neighbors. In color f(b) the weighted vector changes by −a_b (nonzero row), impossible. Likewise if c→b. If f(a)=f(b), c→a,c→b cannot be unique arcs anyway. Hence in ALL cases both arcs from c to a,b are missing. With at most2 missing, c MUST be type D and a,b are precisely its single duplicate pair, so f(a)=f(b), that color is in L(c), and occurs nowhere else in its neighborhood.

Recolor a,b to f(c), and c to the common old color of a,b. Again proper, since a,b are nonadjacent and both remove the only two occurrences of the desired color at c. The weighted color-count change in f(c) is a_a+a_b−a_c, so

    a_c = a_a + a_b.                                    (ADD)

This is a necessary VECTOR equality of evaluations on ALL profiles, independent of actual label identities. It is not merely cancellation under one selected profile. In particular if W contains a uniform nonzero weight profile, ADD is impossible. Also impossible if some profile has all weights in a positive interval [m,M] with M<2m, or if evaluation rows violate the exact additive relation in any other way.

More generally, if c has a nonadjacent incoming pair, that pair exhausts its only missing arcs, and every other incoming neighbor (if any) must be adjacent to BOTH a,b, and all other incoming neighbors form a clique. Indeed any other nonadjacent incoming pair would force a different two-missing set. Thus in a triangle-free B its indegree is exactly2, with ADD.

## 3. Arbitrary triangle-free density obstruction

If B triangle-free, every pair of distinct neighbors is nonadjacent. Hence each vertex has indegree<=1, EXCEPT vertices admitting (ADD) for two of their neighbors, whose indegree<=2. Let Z be set of positions c for which a_c=a_a+a_b for some distinct neighbors a,b in B (regardless of coloring); arbitrary graph order. Counting arcs:

    2e(B)−|B|−t+j <= |B|+|Z|,
    2e(B) <= 2|B|+t−j+|Z| <= 3|B|−2j+|Z|.              (D)

If aggregate rows admit no ADD (in particular uniform nonzero profile), Z empty, so e(B)<=1.5|B|−j. This also holds for EVERY induced subgraph Q of B in the weaker but structural form

    2 e(Q) <= 3|Q| + |Z∩Q|.

Indeed count arcs inside Q: at most2 missing per vertex, indegree<=1 or2 as above. With Z empty B is 3-degenerate, since every induced subgraph has average degree<=3. It need not be bipartite or rainbow. This is a useful all-order impossibility of uniform positive contact on dense triangle-free frontiers (e.g. any induced average degree>3).

If an even bichromatic cycle is present in the fixed coloring f, every vertex on it is type D with duplicate cycle-neighbor color (max2 in any neighbor color). All noncycle incidences at its vertices give unique outgoing arcs. Under Z empty, every outside vertex then touches at most ONE member of this cycle (else indegree>=2). Swapping the two colors on the cycle is legal (its internal vertices have both colors allowed, and no outside neighbor has either relevant other color, since duplicate pair exhausts it). If an outside neighbor has unique outgoing arc to a cycle vertex, that neighbor uniquely sees the old cycle color in its list, and after swap loses it (only one cycle contact), contradicting frozen condition. Hence every vertex of such an alternating cycle has indegree0. Distinct such cycles are vertex-disjoint since a vertex can duplicate only one neighbor color. Therefore the first inequality strengthens to

    2e(B) <= 2|B|+t−j−r_C

if Z empty, where r_C is total number of vertices on these bichromatic cycles in f. This is a true structural restriction in an actual lock, not a universal assertion such cycles occur.

## 4. Triangles, arbitrary dense induced graphs

If Z empty even with triangles, every in-neighborhood is a clique by §2. Thus for any induced Q⊆B,

    2e(Q) <= (omega(Q)+1)|Q|,

because internal arcs≥2e(Q)−2|Q| and internal indegree<=omega(Q)−1 (including center). More finely internal indegree beyond1 charges a triangle on each incoming-neighbor pair, at most3 per triangle, giving

    2e(Q) <= 3|Q|+3 t(Q).

For the whole B use exact outdegree 2e−n−t+j instead of 2e−2n if useful. The original rainbow palette bound is sharper where it applies; this theorem does NOT require B colorings injective, nor every B vertex adjacent to one active A vertex.

## 5. Direct use after arbitrary AT propagation

Let A be a partial-payment actual region, B any disjoint induced batch with current degrees<=11 in G−A and degree-list colorability, and let a_u be exterior aggregate evaluation rows on the actual profile space. Suppose all B rows nonzero. In a locking assignment on A∪B, every proper B coloring leaves A locked, hence these weighted color counts fixed. Apply (ADD) and (D). If the active B rows cannot satisfy the density constraints, A∪B is directly reducible. This gives strict payment without tracing terminal transfer or finding a uniform row, at arbitrary order/high degree.

In particular if a single aggregate p has all w_u nonzero equal, or near-uniform positive ratio<2, all ADD excluded. Dense triangle-free B then pays immediately even if odd cycles prevent the earlier bipartite bicycle criterion. More generally A profile dimension/evaluation differences may make ADD impossible; no sign restriction on the whole profile space needed.

Limitations: a sparse triangle-free odd theta can genuinely have a uniform fixed-count degree-list lock (unlike bipartite theta). E.g three paths of lengths 2,2,3 between a,b, internal vertices ordered by paths, lists at a,b each {0,1,2}, singleton interiors of the first two paths respectively {0,1},{0,2}, length3 path interiors {1,2},{1,2}; direct local DFS finds constant color counts. Thus do not extend two-cycle theorem to all triangle-free batches. The new arc test handles dense configurations and additive row restrictions; occurrence in G remains unproved. Universal upper bound unchanged.

## Independent local audit

[verify_frozen_arc_density.js](verify_frozen_arc_density.js) and [frozen_arc_density_audit.json](frozen_arc_density_audit.json) compute the FULL span of actual color-difference vectors from directly enumerated list-colorings, then use rank membership to check which weight rows are active and whether ADD is forced. Tested 133,160 degree-list assignments on eleven fixed shapes, 2,340 all-active invariant spaces including2,202 uniform-count locks. In 152 actual nonadjacent incoming-pair occurrences independently checked exact additive row relation in full invariant space (including nonuniform signed examples), all passed. Checked arc outdegree counts and triangle-free density. This tests the analytical arbitrary-order lemma, not a graph-order scan or occurrence theorem. 
