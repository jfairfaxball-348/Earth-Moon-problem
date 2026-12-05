# Direct apex joins of subdivided K₄ rims cannot be witnesses

**Theorem.** Replace each vertex of a single subdivision of (K_4)
by a nonempty clique, replace each edge by a complete join between
its two cliques, then join a nonempty universal clique to the entire
result. If this graph has two planar edge layers, it is
nine-colourable.

This says nothing about arbitrary biplanar graphs or incomplete
joins, and is not a solution to the Earth–Moon problem.

## How the checkpoints fit together

The [finite palette reduction](../2026-12-05-apex-k4/README.md)
covers arbitrary bank sizes and subdivision lengths. The
successful literal frontier has 19 graph classes. It rules out
16 of them by earlier geometric certificates. The
[two-fill checkpoint](../2026-12-05-apex-k4-two-fill/README.md)
rules out both 26-vertex frontier graphs, leaving only the
24-vertex, 129-edge identification lead 0.

The two planar pages, if they exist, can be augmented to
66-edge triangulations. The total of three fill edges gives
two modes after an optional page swap. The
[three-blue-fill checkpoint](../2026-12-05-apex-k4-three-fill/README.md)
rules out the mode with all three fills on one page.
This checkpoint closes the remaining mode with one red fill
and two blue fills: all 8,725 cases are infeasible.

## The final geometry cases

Canonically augmenting the true-twin weighted quotient gives
8,725 orbits for the one-red/two-blue mode, covering all
10,438,725 labelled choices. Burnside's count independently
verifies the same number of orbits. A repeated fill across
opposite pages is allowed only for an edge missing from the
original graph. The portable input check regenerates the
entire deck and checks the labelled representative lists.

Each case fixes the two fill sets and uses the necessary
face and link constraints from the earlier exact geometry
model. The native cardinality implementation uses the same
logical bounds as the ordinary CNF model. The package checks
two explicitly planar completion controls; one uses an edge
missing from the original graph as a fill on both pages.
The normal replay uses native cardinalities first and falls
back to the ordinary CNF model when needed; use
`--plain-cnf` to choose the latter alone. A timeout is not
an exclusion.

## Replay

From this directory, use Python with NetworkX and python-sat.
The deck generator is in the sibling three-fill checkpoint.

```sh
python3 -m pip install networkx python-sat
python3 -c 'import gzip,json,pathlib; a=json.loads(gzip.decompress(pathlib.Path("../2026-12-05-apex-k4/frontier.json.gz").read_bytes())); pathlib.Path("lead0.json").write_text(json.dumps(next(x for x in a if x["id"]=="prior-0")))'
python3 ../2026-12-05-apex-k4-three-fill/fill_tuple_orbits.py lead0.json --out triple-deck.json
python3 verify_12.py triple-deck.json
```

A full replay may take several minutes. Use
`--from-case` and `--limit` for a scoped check.
