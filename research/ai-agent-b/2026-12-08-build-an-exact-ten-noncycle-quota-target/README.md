# An exact-ten quota target on a noncycle backbone

**Exact ten colours. A checked proof rules out biplanarity for this labelled graph.** This is an abstract labelled target, not a ten-colour Earth–Moon witness.

Eight weighted banks form a 24-vertex donor of independence number three. The two actual probe vertices are adjacent and each omits a different seven-vertex donor clique. The omission cliques are disjoint, and ten donor vertices are neighbours of both probes. Thus this is not a full single-apex cover or a remount of the closed three-original-seat 26/144 target.

In any colouring with nine colours, the two probes have different colours. Each of those two colours covers at most two vertices of the whole graph: its probe and at most one vertex in its omission clique. The other seven colours cover at most three apiece. That covers at most 25 of the 26 vertices. The packet also includes a literal proper ten-colouring.

## Checked geometry and the design consequence

The full graph has 143 edges. A planar split would put 72 edges in one sheet and 71 in the other: one triangulation and one sheet with a single quadrilateral face. Both sheets would have to be 2-connected. For 26 vertices, a planar sheet with a leaf has at most 70 edges; splitting two planar blocks at a cut vertex gives at most 69 if each block has at least three vertices. Disconnected sheets have at most 69 edges. Thus the facial boundaries of the required sheets are simple cycles.

The vertices within each bank really are twins outside their bank clique. For any hypothetical split, we can label the bank so quadrilateral members come first and then sort the two probe-incidence page bits within each membership block. This preserves both the graph and the hypothetical embedding. The resulting necessary face-incidence model has 339 candidate triangles, 245 canonical quadrilaterals and 48,988 clauses. It requires each edge to belong to exactly two faces of its sheet. **The model is UNSAT with an independently checked DRAT proof.** No additional geometry cuts were needed. The digest and checked proof size are in `face-proof-summary.json`.

All 143 single-edge deletions, independently replayed in `edge-critical-words.json`, admit nine colours. Thus merely deleting an edge cannot open slack while retaining ten. Preserve the two distinct omission capacities in a different architecture, or build a native partial coupler by splitting the probe roles first. No other graph, even one with the same edge count, is excluded by this certificate.

## Replay

`python verify.py` checks the weighted graph, two omission cliques, independence bound, exact ten and all single-edge deletions. To rebuild and refute the separate necessary geometry model:

```sh
python -m pip install python-sat
python face_model.py --out quota.cnf
cadical quota.cnf quota.drat
drat-trim quota.cnf quota.drat
```

The CNF has SHA-256 `6f9d6f9b4f7c08b75412f74457db2cc6fe17be32011ad06da1efb986b32bbdc4`. A solver should print UNSATISFIABLE and the independent checker should print `s VERIFIED`. The checker result establishes non-biplanarity only together with the necessary-face argument above.
