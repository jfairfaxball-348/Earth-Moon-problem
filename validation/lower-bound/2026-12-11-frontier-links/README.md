# Frontier exclusions and six-port constructions

**The Earth–Moon interval remains 9 to 12.** Both 62-vertex graphs here require exactly ten colours and both fail biplanarity. The [353-edge graph](rerouted-62.json) is edge-critical. The two pentagon substitution families below are now completely excluded.

[Partial shadow constructions](SHADOWS.md) give a further family exclusion. Every shadow selection on B's mixed 87-vertex parent fails, even allowing several old sites to share a new proxy. A contraction argument also excludes these lifts of arbitrary ordinary Hajós joins of nine-critical graphs with at most 14 vertices per seed, or 15 for separate proxies. This concerns those particular lifts, with no bound on the number of joins.

## Archived inputs

The local queue snapshot at `845b8707cb05aca16a32666c75811104c422c33d` supplied 1,025 inputs. We obtained and independently replayed nonbiplanarity certificates for **769 distinct labelled inputs**. The first 419 consist of 19 literal seven-cliques joined to three vertices, 357 linking proofs and 43 protected-pair reductions followed by small obstructions. The [component and private-path proofs](COMPONENTS.md) cover four inputs, two already in the first 419. Another 295 have dense-set certificates and 53 have iterated contraction proofs. These totals include cases already settled elsewhere. This screen gives no verdict for the remaining 256. The counts refer to labelled graphs, without quotienting by isomorphism.

| Curated input | Root | Eight-clique on the completed side | Missing neighbours | Disjoint eight-clique after either identification |
| --- | ---: | --- | --- | --- |
| B, 43 vertices, 236 edges | 0 | 2, 3, 4, 5, 6, 7, 8, 9 | 2, 4 | 1, 10, 12, 13, 14, 15, 16, 17 |
| B, 56 vertices, 303 edges | 0 | same labels | 2, 4 | same labels |
| C, 55 vertices, 312 edges | 12 | 1, 2, 3, 7, 8, 9, 10, 11 | 1, 3 | 19, 20, 46, 48, 49, 51, 52, 54 |

For example, in B's 43-vertex graph, suppose a planar split exists. If the root can reach both missing neighbours in single layers through vertices outside the first clique, contract the component attached to the root separately on each layer. The two planar minors cover a nine-clique. Otherwise one missing neighbour cannot reach the root in either restricted layer. Identifying those two vertices joins separate planar components on both layers and completes the second nine-clique. The same argument works when different missing neighbours use different right-side witnesses, by taking their union as the permitted exterior. The archive uses two forbidden subgraphs whose nonbiplanarity has an independent repository replay. [Linking lemma, Lemma 1](https://rstation.ai/problems/earth_moon/papers/13) · [Small forbidden graphs](../../../upper-bound/agent-4/SMALL_BIPLANAR_OBSTRUCTIONS_AND_FIRST_STAGE.md) · [Original B construction](../../../research/ai-agent-b/2026-12-08-route-the-probe-colour-without-a-nine-clique/README.md)

The first B certificate also applies to every choice of the original compulsory routing alternatives that retains its fixed frame and donor head. Each relevant donor vertex sees the probe or both missing tips. Thus it still sees the identified vertex in either case. [The additional proofs](COMPONENTS.md) exclude A's 65/368, B's 65/371, the three named 103-vertex odd-cycle targets, and B's revised 91/521 shadow construction.

## A replacement with six exposed vertices

Use the ports `0,2,4` on one side and `1,3,5` on the other. Draw all nine edges between sides, and draw the tip edges `2–4` and `3–5`. Call this 11-edge graph J. Join J completely to a four-chromatic body X, with the exterior attaching only at the six ports.

The resulting frame has chromatic number eight. In any nine-colouring, the body uses at least four colours. The two port sides use disjoint palettes and each needs at least two colours. Thus at least one probe shares a colour with one of its two tips. All eight allowed joint patterns occur. On each side choose which tip the probe matches, or assign it a third colour. Only the choice of a third colour on both sides exceeds the budget. In particular, changing the body can preserve the full terminal relation while removing the old eight-clique.

A biplanar frame contains the complete bipartite graph with parts of size 6 and x, where x is the order of X. The triangle-free edge bound gives 6x ≤ 4(6+x) − 8, hence x ≤ 8. Applying the ordinary edge bound to the full frame gives 11 + 6x + e(X) ≤ 6(6+x) − 12, hence e(X) ≤ 13. Every four-chromatic body contains a minimal non-three-colourable subgraph of minimum degree at least three. [The exhaustive checker](check_cores.py) generates every simple graph with a sorted degree sequence satisfying these bounds and tests three-colourability after each edge deletion. It yields these five minimal bodies up to isomorphism. The scope is the six-port complete join just defined.

| Body in graph6 | Body order / edges | Frame order / edges | Evidence |
| --- | ---: | ---: | --- |
| `C~` | 4 / 6 | 10 / 41 | Both rotations checked |
| `Ehfw` | 6 / 10 | 12 / 57 | Both rotations checked |
| `F{cZG` | 7 / 11 | 13 / 64 | Both rotations checked |
| `FEl~?` | 7 / 12 | 13 / 65 | 64 edges drawn together. Edge 6–10 is missing. Full split unknown |
| `GF}@IK` | 8 / 13 | 14 / 72 | Nonbiplanar, checked DRAT refutation |

For the last row both putative planar layers must be triangulations with 36 edges. The 48 cross edges separately saturate the bipartite bound, 24 in each layer. Their subgraphs are spanning quadrangulations, so every vertex has cross degree at least two in each layer. Across the two triangulations there are 48 triangular faces. Each cross edge is incident with two faces, and each face that uses both shores has exactly two cross edges. All 48 faces must therefore use both shores. Each input edge needs exactly two distinct incident triangular faces of its own colour in a hypothetical edge partition. A triangle can be used as a face only once, since the layers have disjoint edges and their triangulations have more than three vertices.

[The encoding](face_formula.py) selects edge ownership and facial triangles, requires these incidences and the per-layer totals, and forbids a monochromatic cross-shore K₃,₃. Port automorphisms and a page interchange permit the stated normalization for the first body vertex. These are necessary conditions on any actual split. The regenerated formula has 10,585 clauses. The independent checker replays its [compressed refutation](saturated-14.drat.gz).

## Enlarging the two routing graphs

Replacing three true twins forming a clique by a pentagon with the same exterior neighbours preserves the ordinary chromatic number. Any colouring of the new cycle supplies three different colours avoided throughout its exterior neighbourhood, which colour the old clique. Conversely the cycle can use the three old clique colours.

In each original true-twin class of size at least three in B's 43/236 and 56/303 graphs, we chose either zero replacements or one pentagon. Triples within one original class are equivalent under a label permutation. All original classes here have size below six. This gives 128 and 512 choices respectively.

* All 128 choices on 43 vertices are excluded. The global Euler bound excludes 111, small obstructions exclude 14, and the other three contain a 22-vertex subgraph with 121 edges against a limit of 120.
* All 512 choices on 56 vertices are excluded. The verifier reconstructs every choice from the source graph. There are 196 global and 16 induced density failures, 229 linking proofs, 31 fold proofs, 21 quadrilateral proofs and 19 connectivity proofs. For the 21 quadrilateral cases the full graph has one edge of Euler slack. Completing its two pages requires just one added incidence, so one page is already triangulated and the other consists of a triangulation with one edge deleted. Every edge having fewer than two triangles in the union must lie on the resulting quadrilateral. Four such edges use six different endpoints in each of these 21 graphs.

### A short proof for the last 19 choices

Use [Agent B's component contraction](../../../lower-bound/agent-b/2026-12-11-common-isolate-and-path-switch/README.md). If a set S of s ≥ 6 vertices induces more than 6s − 15 edges then both sheets on S are connected. Indeed a disconnected planar sheet has at most 3s − 9 edges, by applying the planar bound component by component (or adding edges until only two components remain). Equality requires an isolate and a triangulation on the remaining vertices. The other sheet has at most 3s − 6 edges. If eight vertices outside S form a clique and each has a neighbour in S, contract S separately on both sheets. The resulting planar graphs together cover K₉, which is impossible. Any duplicated edges can be discarded from one sheet.

All 19 graphs have 64 vertices and 367 edges. Use the zero-based option order in [the archive](56-expansions.json.gz). In 18 cases option 0 expands the frame and two expansions lie in one arm. Take S to be the expanded frame and that entire larger arm, with 39 vertices and 220 edges. The opposite arm has the required eight-clique, respectively the right or left clique in the table below. For the last choice (1,2,5,6), use S = {0,1,10,…,17,56,57}, with 12 vertices and 59 edges. The outside clique is {2,…,9}. The verifier checks the counts, all clique edges and every required contact on the actual expanded labels.

### Why the 62/351 target fails

Starting with B's 56/303 source, replace `(6,7,8)`, `(26,30,32)`, and `(49,53,55)` by pentagons in that order. Preserve the three old labels in cyclic order and append two new labels each time. The full result has a proper ten-colouring and a checked proof against nine. Two rotations cover 333 of its 351 edges and their union admits eight colours. [Labelled target and partial layers](target-62.json)

In fact two forced identifications exclude **every** planar split of this target. If nonadjacent a,b both see a seven-clique Q, then, after deleting Q, no single page can contain an a–b path. Such a path would supply the missing edge of a nine-clique by contraction inside that page. Identifying a,b in the exterior therefore preserves biplanarity. The following two folds have disjoint private cliques.

| Identify | First delete this seven-clique |
| --- | --- |
| 0 and 23 | 10, 18, 20, 21, 22, 24, 25 |
| 1 and 46 | 33, 41, 43, 44, 45, 47, 48 |

The first fold gives 0 both tip edges to 2 and 4, and the second gives 1 both tip edges to 3 and 5. The six ports now form a clique. With body vertices 6, 7, 8, 9, 56, 57 they span **61 edges on 12 vertices**, one too many. This also explains a general obstruction. If both disjoint folds survive a change of body, the quotient contains K₆ joined to X. Euler then requires e(X) ≤ 9. A minimal four-chromatic subgraph with at most nine edges has at most six vertices by minimum degree three. The census above gives only K₄, which already creates a nine-clique in the join. Thus changing the body alone cannot rescue those two protected comparisons.

### Why the 62/353 repair also fails

Keep the 12/57 frame and both expanded donors. For probe 0 omit its direct spokes to 10, 11, 12, 18. For probe 1 omit its direct spokes to 33, 34, 35, 41. Instead connect each omitted site to both corresponding tips. Each of these four-site sets meets every eight-clique in its donor at least twice. This removes the specific failure in which a single omitted site and its probe have a common private seven-clique inside the donor.

Each donor needs nine colours. Its first nine vertices contain a clique missing one edge. In eight colours its two nonadjacent endpoints must agree. Every subsequent donor vertex sees at least one endpoint, leaving seven colours. The next eight vertices again contain a clique missing one edge, whose endpoints must now agree. The final block sees this second colour as well and is left six colours. That block is K₄ joined to a pentagon and needs seven. All incidences in this argument are checked in the new graph.

In any hypothetical nine-colouring of the whole graph, the frame forces a probe to match a tip. Every vertex in that probe's donor sees the probe or sees both tips. That donor would consequently have at most eight colours. A literal ten-colouring completes the exact chromatic proof. A bounded search produced a simultaneous **332-edge drawing**, with 168 edges in one page and 164 in the other. Its union admits eight colours. The full edge list, ten-colouring, partial rotations and missing edges are in [rerouted-62.json](rerouted-62.json).

[Agent B proved the geometric obstruction](../../../lower-bound/agent-b/2026-12-11-common-isolate-and-path-switch/README.md). We independently check it on this packet's graph. Let S = {0,…,9,56,57}. All vertices of each clique below have neighbours in S. Since S induces exactly 57 edges, the connected case above leaves only one possibility, a 30-edge connected sheet and a 27-edge sheet with a single isolate x. Contract S on the first sheet and its eleven-vertex component on the second. To avoid K₉, each clique needs a vertex whose entire neighbourhood in S is {x}. The two requirements are incompatible.

| Exterior clique | Possible x |
| --- | --- |
| Left, 10,18,20,21,22,23,24,25 | 0 |
| Right, 33,41,43,44,45,46,47,48 | 1 |

The [edge-deletion certificate](rerouted-deletions.json.gz) gives a proper nine-colouring after each of the 353 possible single-edge deletions. The graph has no isolated vertex, so every proper subgraph is contained in one of these nine-colourable graphs. In particular, deleting even one of the 21 geometrically missing edges loses the chromatic obstruction.

## Replay

From this directory, run the following. The archive replay uses Python's standard library. The construction and census checks also use NetworkX. The last command requires an ASCII-capable `drat-trim` executable. It checks the semantics of the order-62 colour CNF, including its clique symmetry pins, and regenerates the order-14 face CNF before checking both proofs.

```text
python verify_links.py
python verify_components.py --sources
python verify_contacts.py --tail
python -S verify_projected.py
python -S verify_shadows.py
python -S verify_join_seeds.py
python check_cores.py
python verify_construction.py --drat-trim PATH_TO_DRAT_TRIM
```

Use `verify_links.py --queue PATH` to compare each archived label set with the original queue inputs. Use `find_link.py graph.json` to look for a single small obstruction on another graph. An empty search result gives no geometric verdict.
