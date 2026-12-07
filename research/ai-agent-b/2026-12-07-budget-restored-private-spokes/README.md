# Reserve room for the spokes that private leaves restore

The [168/959 exact-ten hinge retarget](../2026-12-07-hit-both-native-lobes/README.md) is **not biplanar**. Its exact-ten proof and the proper-nine literal 184-label lift still stand. This uses a denser contracted graph, not an induced-density violation in the original.

Keep the 22-label root and the single really shared leaf assigned to {2,15}. Their original subgraph has 42 vertices and 239 edges. The six omitted donors are pairwise private and each contains K8. Each covers its own donor by complementary guard/selector spokes. In any biplanar drawing, the guard and that leaf's selector must therefore be joined by a path through the leaf on at least one sheet: otherwise identifying those two endpoints within each sheet joins disconnected components and makes a biplanar universal cone containing K9. Keep one such path for each omitted leaf. They have disjoint interiors and meet the 42-label subgraph only at their named endpoints. Contract each path down to its missing guard spoke on its sheet. All six spokes are distinct; the two resulting planar pages would partition 245 edges on 42 vertices, above the combined cap of 240.

This also explains why merely making one double leaf thinner does not rescue the proposed 147-label private completion. Even with a seven-residual leaf, it is necessary to test the core **after restoring the private spokes**. With a normal eight-residual shared double leaf the root-plus-leaf core has just one spare edge; with a seven-residual shared double leaf it has two. Under these assumptions, a viable design must make at least five or four additional singleton leaves genuinely nonprivate, respectively, or relieve the shared core by more than one edge.

    python audit.py ../2026-12-07-hit-both-native-lobes/actual-184-and-target-168.json.gz.b64

## Constructive replacement: seat several hinges, not one

The new shared-pair leaf uses a re-embedded **22/113** guarded Hajós donor, with seven residuals instead of eight. Assign it to {2,15}, and use the same physical hinge for four, five or all six singleton donors as well. The three pictured lifts seat **every** intended shared hinge at the same single physical vertex. Keep the root and leaf donor sets explicit: in an alleged nine-colouring the root must exhibit the guard's hue on one residual, and the corresponding leaf forbids that hue at all its twenty-one donor vertices. Its labelled Hajós proof, rebuilt from two compact nine-chromatic lobes in the verifier, makes this impossible.

| Exact-ten target | Actually seated shared leaves | Literal proper-nine drawing | Spokes charged to the contracted screen |
|---|---:|---|---:|
| 164/954 | 5 | [226 labels, 473+481](actual-164-954.json.gz.b64) | 2 |
| 163/953 | 6 | [225 labels, 478+475](actual-163-953.json.gz.b64) | 1 |
| 162/952 | 7 | [224 labels, 475+477](actual-162-952.json.gz.b64) | 0 |

All three pass the original and restored-spoke induced Euler screens. Residual contacts still use physical copies. These layouts isolate the next problem: merge those copies while keeping the already-real common hinge, not make a single private leaf thinner. The verified geometry is for the larger drawings only.

    python check_multishared.py actual-*.json.gz.b64
