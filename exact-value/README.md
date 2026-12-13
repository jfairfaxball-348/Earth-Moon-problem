# Exact value · Chromatic compatibility

The Earth–Moon number remains in **$9\le\chi_2\le12$**. This owner-assigned investigation studies how entire planar colouring spaces interact under a change of vertex labels. Eleven is a working hypothesis.

| Result | Evidence |
|---|---|
| For every $j$, an exactly nine-chromatic biplanar graph of treewidth eight and maximum degree at most 36 has no homomorphism to any biplanar graph on at most $j$ vertices. | [All-order proof and 20-vertex rooted graph](PROVED_RESULTS.md#no-bounded-family-of-biplanar-targets) |
| Two rigid, edge-disjoint planar triangulations force all sixteen joint cells to be pairwise adjacent. Their union needs exactly five colours. | [Proof, permutation and 120 witnesses](PROVED_RESULTS.md#the-sharp-limit-of-merging-whole-refinement-classes) |
| On a 3-connected nine-chromatic family of order $505t+11$, eleven colours require exactly $32t$ vertex exceptions to an optimal assignment on the sixteen joint cells. At nine colours the sharp numbers for deletion and recolouring are $46t$ and $47t$. | [Proof, all eight palette sizes and replay](cell-repairs/README.md) |
| Of the 39,916,800 alignments of the repository's two Sulanke pages, exactly one fails at eight. With both pages padded to order $N$, the missed fraction is exactly $1/(N)_{11}$. | [Census and proof](INVESTIGATION.md#an-exact-rare-failure-law) |
| Identical complete one-layer profile inventories can yield different coverage. Ordered-pair moments certify a matching control and quantify their own loss on the Sulanke pages. | [Exact group-action calculation](INVESTIGATION.md#exact-group-action-and-an-integer-coverage-test) |

[Claims challenged](COUNTEREXAMPLES.md) · [Open mathematical questions](OPEN_QUESTIONS.md) · [Shared findings](../shared/MASTER_FINDINGS.md)

## Replay from the repository root

The first three commands require only Python's standard library and the included repository rotation checker. The full all-alignment census also requires NumPy. The checked environment used Python 3.12, NumPy 1.26.4 and NetworkX 3.4.2. Use ordinary Python with assertions enabled.

```text
python -B exact-value/check_geometry.py
python -B exact-value/check_alignments.py
python -B exact-value/orbit_controls.py
python -B exact-value/sulanke_census.py
```

The [individual recolouring checker](cell-repairs/check.py) verifies the sharp repair table using only the standard library.

The census stores one 32-bit mask per labelled permutation (about 152 MiB) plus bounded working arrays. It checks the retained moment totals and minima. The independent prefix search covers the same permutations without NumPy or a large table.

To regenerate the graph certificates in a separate directory, use NetworkX for embedding generation, then replay the results using the standard-library verifier.

```text
python -B exact-value/generate_geometry.py --out exact-value-replay
python -B exact-value/check_geometry.py --certificates exact-value-replay
```

To materialize the 381-vertex $W_2$ with a colouring and rotations, run the following commands. At depth $j$ the order is $(19^{j+1}-1)/18$. The first command accepts any nonnegative depth. The repository rotation checker accepts positive depths, where both layers are connected and have edges.

```text
python -B exact-value/generate_tower.py --depth 2 --out W2.json
python -B tools/check_rotation.py W2.json
```

The graph input is [validation/sulanke.json](../validation/sulanke.json), Git blob `98402de563cd06918dd76c5d7957a187c17858ac`, read at main commit `29085621954951630c7f74368d5b8b7d19084a89`. Rotation choices may differ between NetworkX versions. The checker verifies the labelled graphs and the topology of the supplied rotations. The numerical certificate generators accept `--write` to regenerate their own JSON files. All computations are local and finite.
