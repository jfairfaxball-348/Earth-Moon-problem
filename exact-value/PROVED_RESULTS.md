# Homomorphism targets and forced refinement classes

Throughout, a graph is finite, simple and loopless. A homomorphism preserves edges and may identify nonadjacent vertices. A biplanar graph admits an edge partition into two planar graphs on the same vertex set. Each layer has its own embedding.

## No bounded family of biplanar targets

**Theorem.** For every positive integer $j$ there is a connected, exactly nine-chromatic biplanar graph $W_j$ with no homomorphism to any biplanar graph on at most $j$ vertices. The examples have treewidth eight and maximum degree at most 36.

### The rooted graph

Write $S=K_6\vee C_5$, where the join adds every edge between the two factors. Use the repository's split with clique labels $0,\ldots,5$. In the first copy take $(r,s)=(0,2)$. In the second take $(r,s)=(1,7)$. Identify the two ordered edges, keeping all other vertices distinct. Thus $s$ is a clique vertex in the first copy and a rim vertex in the second. Call the result $D$, rooted at $r$. Its 20 vertices span 99 edges. The root is adjacent to all 19 other vertices. Both copies contain $S$, and their nine-colourings agree along the common edge after a permutation of colours. [Source split](../validation/sulanke.json) · [Labelled graph, nine-colouring and rotations](certificates/root.json)

The two inherited layers in this particular gluing have the following certificates. This explicit check matters because the two shared vertices need not be cofacial in both layers of an arbitrary edge gluing.

| Layer | Vertices | Edges | Facial dart orbits | Euler characteristic |
|---|---:|---:|---:|---:|
| 1 | 20 | 51 | 33 | 2 |
| 2 | 20 | 48 | 30 | 2 |

The checker reconstructs both edge sets from the two copies, verifies disjointness and checks both connected spherical rotations. [Independent replay](check_geometry.py) · [Repository rotation checker](../tools/check_rotation.py)

### Why the image of the root needs twelve neighbours

**Lemma.** For any homomorphism $f:D\to H$ to a $K_9$-free graph, $\deg_H f(r)\ge12$.

Suppose $X=H[N_H(f(r))]$ has at most eleven vertices. It is $K_8$-free. Write $T=K_5\vee C_5$. The neighbourhood of $r$ in each copy of $S$ is a copy of $T$.

1. Every homomorphism from $T$ to a $K_8$-free graph embeds an induced $T$. The five clique vertices have five distinct images. Their common neighbourhood is disjoint from them and triangle-free. The image of the five-cycle is a closed five-walk there. A repeated vertex in such a walk would give a shorter odd closed walk, hence a loop or triangle. A chord of the resulting five-cycle also gives a triangle. All remaining pairs of $T$ are already edges.
2. A $K_8$-free graph on at most eleven vertices containing an induced $T$ retracts to that $T$. There is at most one extra vertex $z$. If $z$ misses a clique vertex, map it to that vertex, which is adjacent to every other vertex of $T$. Otherwise its neighbours on the rim form an independent set. Every independent subset of $C_5$ has a common neighbour on the cycle, including each pair at distance two. Map $z$ to such a neighbour. Fix $T$ pointwise.
3. Compose the two maps $T\to X$ with this retraction. Each resulting endomorphism of $T$ is an automorphism by step 1 and finiteness. Clique vertices and rim vertices have different degrees in $T$. The common vertex $s$ would have to map to both types.

This contradiction proves the lemma. Enumerating the $2^{10}$ neighbourhoods for $z$ gives 1,003 admissible neighbourhoods, all admitting the required retraction. The argument also works when $H$ has vertices of arbitrarily high degree away from $f(r)$. [Finite cross-check](check_geometry.py)

### Iterating the lemma

Let $W_0$ be a single root. To form $W_{j+1}$, take a fresh $D$ and attach one copy of $W_j$ by its root to each of the 19 **nonroot** vertices of $D$. Keep the root of the top $D$. The order satisfies $w_0=1$ and $w_{j+1}=1+19w_j$. There is a rooted copy of $W_j$ in $W_{j+1}$ by truncation.

Vertex gluing preserves biplanarity since each planar layer can be glued at a single vertex in its own embedding. Nine-colourings agree at each attachment after relabelling, and $S$ supplies the lower bound for every $j\ge1$. A vertex belongs to at most two copies of $D$. The largest nonroot degree in $D$ is 17, giving the bound $17+19=36$. For treewidth, take a triangulation of the rim pentagon and put all six clique vertices into each triangular bag of its tree decomposition. The bags have size nine. Join the two decompositions along bags containing the common edge, and use bags containing the attachment vertex for subsequent copies. Every graph of treewidth $t$ admits a $(t+1)$-colouring, so nine-chromaticity gives treewidth at least eight.

For any $K_9$-free target $H$, put $H_0=H$ and let $H_{i+1}$ be induced by the vertices of degree at least twelve **in $H_i$**. We claim the image of the root of $W_j$ lies in $H_j$ under every homomorphism to $H$. The claim for $j=0$ is immediate. In a map from $W_{j+1}$ each nonroot vertex of the top $D$ is the root of an attached $W_j$. The top root also roots a truncated $W_j$. Induction puts the entire image of the top $D$ in $H_j$. Apply the root-degree lemma inside $H_j$ to put its root in $H_{j+1}$.

Every biplanar target is $K_9$-free. For every subgraph of order $n\ge3$ its two planar layers give at most $6n-12$ edges, so some vertex has degree at most eleven. Smaller subgraphs also have this property. Thus $H_j$ is empty for a biplanar target of order at most $j$, which proves the theorem. This also gives unbounded orders of biplanar cores by taking the core of each $W_j$ as a candidate target. [Classical clique exclusion and short proof](https://www.jgaa.info/index.php/jgaa/article/view/paper582) · [Independent repository exclusion](../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md)

The obstruction applies to targets required to be biplanar. The graphs $W_j$ themselves all map to the external target $K_9$. For $j\ge2$ they contain proper nine-chromatic subgraphs. Reductions confined to critical inputs and reductions by boundary states remain open.

## The sharp limit of merging whole refinement classes

**Theorem.** There are two edge-disjoint isomorphic planar triangulations with unique four-colour partitions for which all sixteen intersection classes are nonempty and every pair of classes has an edge between them. The ordinary chromatic number of the union is five.

For labels $0\le i<505$, write $i=5q+t$, $0\le t<5$, and put

$$p(i)=5\big((17q+11t+3t^2)\bmod101\big)+t.$$

On each fixed residue $t$, multiplication by 17 permutes the 101 possible quotients. Use two path orders, numerical order and order of increasing $p(i)$. In each order join vertices whose positions differ by one, two or three. The first four vertices form a tetrahedron. Each succeeding vertex stacks into the triangular face formed by its three predecessors, leaving the next required face available. This constructs a planar triangulation. Its first four colours determine all later colours by induction, so the unlabelled four-colour partition is unique.

A joint cell has label $4(i\bmod4)+(p(i)\bmod4)$. The checker verifies two disjoint 1,509-edge layers and reconstructs spherical rotations for both. It checks one actual edge for each of the $\binom{16}{2}=120$ cell pairs. Consequently the quotient under whole-cell merging is $K_{16}$. All choices of four-colourings, including layer Kempe transformations through proper four-colourings, give the same unlabelled cells. Sixteen is the largest possible number of cells, so this example attains the worst case. [Permutation and 120 edge witnesses](certificates/interaction.json) · [Independent replay](check_geometry.py)

Finally $i\bmod5$ is proper in both orders because $p(i)\equiv i\bmod5$. A common four-colouring would have to induce the unique partition of both layers. Their sixteen occupied intersections preclude this. Thus the union needs exactly five colours. Reassignments that split cells can succeed even when every merge fails.

The permutation coverage theorem for padded Sulanke layers, including its all-order formula, is proved in [the alignment investigation](INVESTIGATION.md#an-exact-rare-failure-law).
