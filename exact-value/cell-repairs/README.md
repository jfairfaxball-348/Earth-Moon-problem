# How many individual recolourings does a cell merger need?

**Theorem.** For each integer $t\ge1$ there is a 3-connected, exactly nine-chromatic biplanar graph on $505t+11$ vertices with the following property. Four-colour each of its two specified planar layers, and assign one default colour to each of the sixteen possible ordered colour pairs. Even after optimising both layer colourings and all defaults, a proper eleven-colouring must disagree with the defaults on at least $32t$ vertices. Exactly $32t$ suffice.

The same construction gives exact optima for every palette from nine through sixteen. The two layers and a proper colouring are explicit. The result concerns a starting procedure for colouring the union. The universal Earth–Moon interval is still $9\le\chi_2\le12$.

| Available colours $k$ | Fewest individual changes, per copy | Fewest vertex deletions to leave the defaults proper, per copy |
|---:|---:|---:|
| 9 | 47 | 46 |
| 10 | 39 | 39 |
| 11 | 32 | 32 |
| 12 | 25 | 25 |
| 13 | 18 | 18 |
| 14 | 12 | 12 |
| 15 | 6 | 6 |
| 16 | 0 | 0 |

All entries multiply by $t$ exactly, including after the eleven-vertex attachment. For example, at nine colours the gap between removing conflicts and completing a proper assignment can be arbitrarily large.

## What is minimised

Fix two labelled layers. Choose proper four-colourings $a,b$ on the **full layers**, a function $h$ from the sixteen ordered colour pairs to a palette of size $k$, and a proper union colouring $f$ using that palette. Let $R_k$ be the minimum number of vertices where $f(v)\ne h(a(v),b(v))$. This measures disagreement between two complete words. There is no constraint on intermediate recolouring moves. Let $D_k$ be the minimum number of vertices to delete so that some such default word is proper on the remaining vertices. The original layer colourings still define the cells in this deletion experiment. Always $D_k\le R_k$.

For a fixed improper initial word the Hamming distance to a proper colouring is the classical Color-Fixing problem. Here the initial word is also optimised over all cell assignments and all four-colourings of the supplied layers. A vertex cover of the monochromatic edges certifies a feasible deletion. An extension to all vertices is a separate requirement. [Garnero et al., *Fixing improper colorings of graphs*](https://arxiv.org/abs/1607.06911)

## Lower bounds on the 505-vertex graph

Use the previously certified edge-disjoint path cubes in numerical order and in the order determined by the permutation $p$. Their four-colour partitions are unique. Write $C_i$ for the cell numbered $i=4(v\bmod4)+(p(v)\bmod4)$. Permuting the layer colour names just permutes the domain of $h$. [Base graph proof](../PROVED_RESULTS.md#the-sharp-limit-of-merging-whole-refinement-classes) · [Permutation](../certificates/interaction.json)

1. Partition the sixteen cells into the nonempty inverse images of the default colours. In a group of $s$ cells, every edge with both endpoints in the group is monochromatic. A matching of size $m$ in that group forces at least $m$ distinct changes or deletions. Different groups use disjoint vertices, so the lower bounds add.
2. For the 120 two-cell groups, the checker constructs matchings using four explicit edge orders. The bounds capped at eight are six on 4 pairs, seven on 15 and eight on 101. The only discounted pairs are $(3,15),(4,7),(6,10),(10,14)$. At most three of these can occur as separate groups.
3. For **every** subset of $s\ge3$ cells, the checker constructs a matching of size at least $7(s-1)+3$. It visits all 65,399 such subsets, in each case retaining only edges whose two vertices are unused. These finite bounds depend on the labelled graph. They require no matching optimality assumption. [Independent checker](check.py)
4. If the defaults use $g$ groups, put $d=16-g=\sum(s-1)$. Their total cost is at least $7d-\min(3,d)$, with an extra three available if any group has size at least three. This lower bound increases with $d$, and $g\le k$. The displayed proper words meet it for $10\le k\le16$. Each word consists of sixteen defaults and the labelled substitutions. [Proper words](repairs.json)

**Why nine costs one more.** To realise cost 46 at nine colours requires three disjoint discounted pairs, four more pairs of bound seven, and two singletons. Enumeration of the 4 and 15 eligible pairs leaves only

$$\{1,2\},\{3,15\},\{4,7\},\{5,6\},\{8,9\},\{10,14\},\{12,13\},\{0\},\{11\}.$$

A recorded set of 46 deletions works. There is also a matching of 46 monochromatic edges. With only 46 changes, exactly one endpoint of each must change and every vertex outside the matching must keep its default. Vertex 294 has nine neighbours outside the matching bearing all nine colours. In colour order zero through eight they are $136,243,293,297,106,295,291,296,42$. This leaves no permissible colour at 294. A different assignment of defaults has a checked 47-edit proper word. Thus $D_9=46$ and $R_9=47$. [Matching, deletion set and neighbours](repairs.json)

## Joining copies with an exact multiplication law

Consider six positions $0,\ldots,5$ in either path order. They induce the cube of a six-vertex path. The triples $L=(0,1,3)$ and $J=(2,4,5)$ are disjoint facial triangles both in this six-vertex graph and in the full triangulation. This follows by starting with a tetrahedron and tracking the face of the last three positions at every stacking step. Removing the interiors of $L,J$ from the spherical six-vertex triangulation leaves an annulus with six edges between the two boundary triangles.

Use $t$ disjoint copies of the base. In **each layer's own path order**, join the face $L$ of copy $i$ to $J$ of copy $i+1$ using those six annular edges. Explicitly add the cross edge from position $u\in L$ to position $v\in J$ when $|u-v|\le3$. The two seam faces at an internal copy are disjoint. Capping each chain produces a spherical triangulation (equivalently glue the two punctured spheres to the annulus). The two resulting triangulations are edge-disjoint. Every edge projects, by forgetting the copy index, to an edge in its own base layer, and the base layers are disjoint. The six-vertex path cube has a unique four-colouring up to names. Three distinct colours on either boundary triangle fix its fourth colour name and force the other boundary. In particular both global layer four-colourings are unique up to names.

Every global assignment restricts on each copy to an admissible instance of the original optimisation, giving $R_k\ge tR_k(\mathrm{base})$ and $D_k\ge tD_k(\mathrm{base})$. Conversely the projection pulls a proper word back to the chain. It also pulls back the two layer four-colourings, the defaults and any deletion set: a retained edge has a retained base edge as its image. This attains both bounds, for every $k$ for which the respective base assignment exists. The chain is exactly five-chromatic, since it contains the base and maps to it. Its union is 3-connected since a spanning layer is a simple planar triangulation.

## Raising the ordinary chromatic number to nine

Attach a disjoint copy of Sulanke's $K_6\vee C_5$ to the first copy of the chain. Its labels below are local labels $0,\ldots,10$. In Earth order join positions $(2,4,5)$ to Sulanke labels $(0,2,3)$ respectively. In Moon order join the same **positions** to labels $(0,1,5)$. These use the unused $J$ face in the first copy. The named Sulanke triples are faces in its supplied spherical rotations. Each triple of joining edges is a matching drawn between two triangular boundaries. Any pairing of three boundary vertices is cyclic up to reflection, which can be chosen independently on each page. The six new labelled edges are distinct. [Sulanke layers and rotations](../../validation/sulanke.json)

The union stays connected after deletion of any two vertices: both original unions stay connected and at least one edge of the Earth joining matching survives. Sulanke's graph needs nine colours. For each $k$ in the table the certificate gives four-colour words on both Sulanke pages which extend the layer colourings across the bridges, and for which applying the very same $h$ is proper on the whole attachment. The nine-colour word proves ordinary chromatic number exactly nine. The 46-deletion case has its own attachment word. No extra change or deletion is needed. Restriction to the $t$ disjoint base copies proves the matching lower bounds even if alternative four-colourings of the attachment are allowed. [Attachment words](repairs.json)

This excludes a uniform or sublinear budget of exceptional vertices for this whole-cell strategy on the given class of layer pairs. It leaves colouring methods with unrestricted reassignment open. The constructed nine-chromatic unions contain a proper nine-chromatic subgraph, so the argument gives no analogous obstruction restricted to nine-critical unions.

## Reproduce

The following commands use the Python standard library and the repository's spherical rotation verifier. The checker reconstructs the edges from the stored permutation independently of the witness finder. It verifies the matching bounds, the words, the nine-colour contradiction, the facial boundaries, layer disjointness and the donor extensions.

```text
python -B exact-value/cell-repairs/check.py
python -B exact-value/cell-repairs/find_repairs.py --out regenerated-repairs.json
python -B exact-value/cell-repairs/check.py --certificate regenerated-repairs.json
python -B exact-value/cell-repairs/model.py --copies 2 --with-sulanke --out example.json
```

The last command gives the 1,021-vertex nine-chromatic example in the original two-layer edge-list format. The coefficient table and the all-order proof use the base permutation at repository commit `3e79a1aadca7acd125b7d04990cab2e1b8f5f90e`. Priority for these particular constructions and numbers has not been established.
