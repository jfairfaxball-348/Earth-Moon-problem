# The Earth–Moon problem and twelve starting classes

Read [report.pdf](report.pdf) for the result and proofs. No general improvement of the 9–12 interval is claimed. The two families studied here admit nine colours. The examples demonstrate a sharp limit of the test that recolours one union of classes using its own palette.

## Verify the two labelled graphs

Python 3.10 or later suffices. The scripts use only the standard library. Run in this directory with assertions enabled.

```sh
python3 -B -S verify.py
python3 -B -S verify.py overlap.json
python3 -B -S local_proof.py
```

The two JSON certificates store explicit edges and cyclic neighbour lists for each layer, a proper nine-colouring in `coloring` and the twelve-colouring in `twelve`. All labels start at zero. The verifier reconstructs the face walks, checks connectedness and Euler characteristic two on each layer, checks edge disjointness, checks all edge colours and verifies the tile incidences and end blocks. It independently locates a full induced six-clique joined to an odd pentagon for each of 220 palettes. Page 1 proves why these certificates establish all 4,095 induced chromatic numbers. The verifier never assumes that failure of a search proves non-colourability.

The separate local checker evaluates every one of the 2,511 integer profiles in the proof on pages 2–4. It checks the inequalities in that proof. The deductions from Hall's theorem and the induction are mathematical arguments in the report.

## Regenerate the data

These commands overwrite the corresponding JSON examples in the current directory. The generators use randomness with a fixed seed. Reproducing the exact bytes is easiest with the Python version recorded below. Verification of the supplied certificates is independent of that randomness.

```sh
python3 -B -S build.py
python3 -B -S overlap.py
```

For the full additional sample, `python3 -B -S overlap.py 64` builds and checks seeds 0 through 63. It saves only seed zero as `overlap.json`. All 64 trials gave explicit proper nine-colourings and passed the twelve-class tests. These trials do not establish nonexistence beyond the two proved families.

## Provenance

The starting graphs come from [Earth-Moon-problem at 4f4496a5](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/4f4496a5ff83a75e508af5702e71c5292ea83896).

- The tile is Sulanke's six-clique joined to a five-cycle, with the labels of `validation/sulanke.json`. The new layer assignment uses four quadrilateral faces.
- The end blocks use the rotations of `validation/degree11_witness.json` and a checked six-colouring. In the overlapping construction one edge of the second layer of each end block is removed to expose a quadrilateral.
- `blocks.json` contains the inputs needed to regenerate the examples. `verify.py` does not import the generators or read `blocks.json`.
- `report.tex` is the source of the PDF. Graph verification does not require TeX.

Python 3.12.14
