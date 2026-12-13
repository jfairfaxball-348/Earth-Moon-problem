# Protected comparisons force a forest on each cap sheet

A **protected comparison** of a biplanar selector S is a nonedge xy such that S+xy is not biplanar. In every plane split of S, the two labels are connected on both sheets: if disconnected on one sheet, adding xy between the plane components would preserve planarity. Conversely, an exterior xy-path on a sheet, internally disjoint from S, is forbidden in a split of an assembly. Contract its internal edges into x, retaining a final edge to y, to obtain the prohibited split of S+xy.

## Extraction lemma

Let C be a native cap in a putative biplanar assembly. Its compared pairs belong to distinct **vertex-disjoint selector modules**. For each pair, the selector meets C on exactly its two compared vertices and its comparison is protected. Compute a multigraph for either sheet: nodes are the connected components of that sheet of C, and each comparison contributes an edge between the components of its two ends.

This multigraph is a **forest**, including no loops or parallel double edges. Otherwise, choose one comparison on a cycle and go around the rest. Within cap components use actual cap paths. For each other comparison on the cycle, use the sheet path that exists in its selector by protection. These paths form an exterior walk between the two ends of the chosen comparison, avoiding all its other selector vertices. Delete repetitions to obtain the forbidden exterior path. A loop is just a cap path. Vertex-disjointness of the attached selectors is essential.

Consequently **all** these cap pairs can be identified simultaneously, preserving biplanarity. On each sheet the identifications are vertex sums following the forest, so they identify no original edge endpoints within a component. Delete duplicates if necessary to obtain a simple graph. If the cap cannot satisfy all these equations in nine colours, the resulting cap quotient itself is a ten-colour witness. Thus a collection of fully protected, private selectors cannot manufacture this type of contradiction unless the individual cap already does so after these geometrically safe identifications.

## Concrete application to the mixed candidate

The [94/531 mixed candidate](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1264) remains exactly ten chromatically but **has no biplanar split**. The same reasoning applies when substituting either of the stored binary selector templates or the alternate 19/89 cap with the same disjoint port layout. The two binary modules and the ternary module have all comparisons protected:

- In either binary selector, adding **one** missing comparison produces a literal 12-vertex 60-edge subgraph with a universal vertex. This contradicts [the 12-vertex extremal classification, Theorem 4.1](https://rstation.ai/problems/earth_moon/papers/124).
- For the 16/75 ternary selector, adding **any one** of its three comparisons overfills a literal 13-site subgraph to 67 edges, above the two-sheet limit of 66. This applies to both non-rim comparisons too.

The selector maps have distinct labels across modules; each cap holds the two compared labels of each attached module and no other vertex of it. Identifying the flags of a cap makes its distinct old anchors universal since each probe sees all old nonneighbours of its anchor. Discard other vertices. In the 17-site old body, two such universal anchors leave 15 alpha-two vertices, requiring at least eight more colours. In the 16-site even body the old universal anchor remains, so the three universals leave 13 alpha-two vertices, requiring seven more colours. These induced quotients would contradict [Szeider's nine-colour theorem for biplanar graphs of independence at most two](https://arxiv.org/abs/2609.28102).

The portable replay checks each restored-selector subgraph and independently checks the necessary component cuts of the two cap templates, using a small collection of explicit Kuratowski subdivisions. The latter is a second way to close the shown cap layouts, not an assumption of the forest lemma. The alternate 19/89 plate already cannot support even its first two quiet flags in any split. The shown 20/93 plate cannot support three. Both cap templates themselves remain native and useful.

## Design implication

Use genuinely overlapping selector interiors/ports, or develop restoration-safe comparisons (explicit drawings after adding a comparison). If each cap accommodates at most t simultaneous equality flags and the same private layout is retained, more than t protected incidences at that cap immediately invoke the extraction lemma. Therefore a global count with more demands than total cap capacity needs at least one selector with **no protected comparison**: each selector with even one protected comparison consumes at least one of those incidences. Adding a single safe comparison to just some otherwise protected selectors is not enough on its own. A safe comparison is a design freedom, not proof that several return paths fit simultaneously.
