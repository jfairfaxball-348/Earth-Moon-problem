# Three blue fills for the last apex-rim lead

This is a scoped checkpoint for the 24-vertex, 129-edge
identification lead 0. In a putative split both pages can
be completed to 66-edge triangulations. The (0,3) mode
with one untouched page and three fills on the other
has 3,130 distinct fill orbits. All 3,130 are infeasible,
so neither original page can already be a triangulation. The (1,2) mode has 8,725
and is outside the geometric conclusion here.

The orbit generator creates representatives by augmentation:
preserve already used endpoints within a true-twin bank,
and introduce one or two fresh endpoints if needed. For
each extension canonicalise by relabelling within banks,
weight-preserving quotient permutations, and permutations
of edges within each page. It checks that the labelled
orbit sizes sum to the exact possible number of fills.

For an independent count, a bank-permutation cycle of length
(d) on banks of size (w) has ((w!)^d) within-bank lifts.
Classify them by the cycle type of the resulting permutation
around that bank cycle. Burnside averaging counts the fixed
fill sets. If (f_1,f_2,f_3) count cycles of those lengths
on possible edges, the fixed counts are
(inom{f_1}{3}+f_1f_2+f_3) for (0,3) and
(f_1(inom{f_1}{2}+f_2)-e_1(f_1-1)) for (1,2), where
(e_1) counts fixed original edges. The subtraction excludes
an original edge being added on both pages.

The three-blue-fill models use the same necessary triangular
face, link-cycle and symmetry constraints as the
[two-fill checkpoint](../2026-12-05-apex-k4-two-fill/README.md).
The full orbit ledger covers all 3,466,100 labelled (0,3) choices.
There is no conclusion here about the (1,2) geometries or
about arbitrary Earth–Moon graphs.

## Replay

Requires Python, NetworkX and python-sat.
From this directory:

```sh
python3 -c 'import gzip,json,pathlib; a=json.loads(gzip.decompress(pathlib.Path("../2026-12-05-apex-k4/frontier.json.gz").read_bytes())); pathlib.Path("lead0.json").write_text(json.dumps(next(x for x in a if x["id"]=="prior-0")))'
python3 fill_tuple_orbits.py lead0.json --out triple-deck.json
python3 verify_03.py triple-deck.json
```

Follow-on: the [final one-red/two-blue checkpoint](../2026-12-05-apex-k4-one-two-fill/README.md) closes the remaining mode and completes the exclusion for this construction family.
