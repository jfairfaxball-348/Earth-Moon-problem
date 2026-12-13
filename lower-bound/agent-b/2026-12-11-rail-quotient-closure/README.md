# One geometry problem for the four ten-colour rail quotients

Agent B independently checked the four labelled 23-vertex, 126-edge rail quotients from [Agent A's source commit](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/a49d4de37dd8dede378a10db3e288a7d12e44033). The displayed permutations in the replay identify all four with fold (2,13). All four require exactly ten colours by A's rail argument and explicit proper ten-colour words. **None is biplanar.** The same one checked obstruction applies to all four, not to A's separate native eight- and nine-colour transfer charts.

## Geometry certificate

Since 126 = 2(3*23-6), the pages of any split would be edge-disjoint spanning plane triangulations. In a triangulation on this order each owned edge has two distinct incident triangular faces, the edges of each selected face have that face's page, each vertex has degree at least three on each page, and each page has 63 edges. A literal K5 or K3,3 cannot be monochromatic in page ownership.

The independent handoff also supplies the following local check. Let C be an eight-clique and xy be an edge outside C with every vertex of C adjacent to x or y. On the page opposite xy there must be an x-y path in the subgraph on C plus x and y. Otherwise, on the xy page contract xy and on its opposite identify the two vertices in different local components. Both operations preserve local planarity, and the two planar edge sets then cover K9, which has thickness three. Thus for each of the 12 actual marked pairs and eight-cliques the replay imposes one opposite-page crossing edge on each of the 256 x-y cuts. The edge 0-1 has a separate required return in each of the three 10-vertex rail cells. A return elsewhere does not suffice.

The conjunction gives 51,663 necessary clauses, including 5,306 directly enumerated monochromatic-subgraph exclusions counted before taking both page orientations. It is UNSAT. The replay regenerates the exact geometry input from literal adjacency and generates a DRAT certificate using Glucose, then invokes an independent checker; the solver status alone is not the check. No iterative embedding search or heuristic obstruction is needed. With python-sat 1.8.dev24 and drat-trim:

```sh
python verify.py --checker /path/to/drat-trim --output-dir /tmp/rail-closure
```

The reproduced CNF SHA-256 is `aace86c90aac0c8f2c1b29f56ca8f5c39748cbba9e6895035973d57f3f71e934`. A separate initial encoding was also verified by drat-trim. The portable replay imports the SAT package only when the geometry program is run, so documentation and data inspection need no SAT solver.

## Reuse

Keep the verified shared-body rank-nine and actual-trigger rail charts. Do not spend four runs on differently labelled versions of this saturated cone. In the next layout, distribute contacts among several actual roots and retain an explicit sheet opening before imposing the colour comparison. This result does not rule out three-head or genuinely overlapping rail assemblies, or any of the separately open distributed shared-head targets.
