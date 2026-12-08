# Join two sparse nine-chromatic donors along three real vertices

**Exact nine, not a ten-colour witness.** Both donors are independently checkable labelled biplanar graphs: 35 vertices and 155 edges (77+78), and 59 vertices and 260 edges (131+129). These are the sparse donor controls saved in the 7 December bridge work. Their proper nine-colourings and a plain SAT/DRAT replay for non-eight-colourability are included here.

The two assemblies below retain every edge of both donors, share three actual vertices, and have new edges joining the private sides. They do not use a single-apex donor or a complete cover of virtual frame edges. The actual overlap, map of the second donor and two literal planar layers are in each file.

| Assembly | Shared labels | New private-to-private edges | Actual layers | Global Euler slack |
|---|---|---:|---:|---:|
| 91/428 | 14, 20, 21 | 16 | 218 + 210 | 106 |
| 91/442 | 28, 30, 41 | 29 | 221 + 221 | 92 |

For the first assembly, tested three-vertex boundary matches and rejected any union of the two mapped donor layers that did not remain planar. After mounting both donors, added actual cross-links. The second starts from a different three-vertex mount. It uses live proper nine-colourings to prefer links whose endpoints repeatedly have equal colours, then inserts only links that pass a fresh native planarity check. Thus it does not spend edges protecting an untested complete cover. It nevertheless has a proper nine-colouring, and the edge count alone does not make it closer to a witness.

Useful next targets are genuine higher-arity colour constraints at the shared boundary or a third donor sharing separate private vertices with both bodies. Test actual boundary-face access; global Euler slack does not imply a routable contact. Do not read the listed connector density as evidence of non-nine-colourability.

## Replay

From this folder:

```sh
python -m pip install networkx python-sat
python verify.py
python verify.py --drat-trim /path/to/drat-trim
```

The replay rebuilds the graphs and mapped donor subgraphs, validates the literal rotations, tests both planar layers from scratch and checks the given proper nine-colourings. With the optional checker it also independently checks the regenerated DRAT proof for each donor's non-eight-colourability. These lower and upper certificates give exact nine for both assemblies.
