# Triangular-prism clique-bank expansions, banks of sizes three through five

A biplanar direct complete-join expansion of a single subdivision of the triangular prism has a proper nine-colouring when every clique bank, including a bank internal to a subdivided edge, has size 3, 4, or 5. This is a finite computational exclusion. It does not cover other bank sizes, partial joins, or larger quotients. No witness is claimed.

## Scope and reduction

- The graph construction is defined in the [K₄ checkpoint](../2026-12-05-k4/README.md). Deleting a rung of the prism, then suppressing its two degree-two endpoints, gives a four-cycle with two doubled links, a series-parallel configuration. Deleting a triangle edge and suppressing its two endpoints gives K₄. Therefore deleting a thread gives a configuration already ruled out by the series-parallel or K₄ result, with any remaining tails attachable at individual clique banks.
- It follows that a vacuous terminal-overlap relation, or an internal bank greedily colourable after deletion given its two neighbour banks, cannot be needed in a counterexample in this family. The eight-edge vacuity bound gives a finite path catalogue with lengths one through seven.
- For a selected set of complete banks, both ordinary and triangle-free planar density bounds are necessary. In each of the two vertex-disjoint triangles formed entirely by direct threads, remove the cheapest cross join for the triangle-free bound. A direct triangle whose bank sizes sum to at least nine is already forbidden by its K₉. Each chosen thread also has a contribution to all odd-cycle inequalities in the resulting quotient.
- When compressing the catalogue, keep the direct flag and parity. A path can be replaced in this relaxation by a path that allows a subset of its terminal overlap values, is at least as permissive for every selected-bank budget, and gives no worse an odd-cycle budget. If the replacement problem has no candidate, neither does the original one.
- Every proper nine-palette assignment of the six branch banks supplies a sound cut: at least one selected thread must disallow its realised overlap. Positive evidence in this checkpoint consists only of such concrete palette assignments; the underlying budget and parity model is rebuilt by the verifier.

## Reproduce

All 92 branch-size classes (modulo the prism's symmetries) were independently checked by external DRAT replay. The evidence bundle retains only the concrete valid palette assignments used in the solver proof cores. The checker below regenerates the necessary geometric inequalities and checks the whole finite result with a different Boolean/pseudo-Boolean solver encoding.

Requires Python 3.10+ and the `python-sat` package. The replay regenerates an independently constructed finite SAT instance for each weight class.

```sh
python3 -m pip install python-sat
python3 verify.py palette-evidence.json.gz --ms 24000
```

A successful replay prints `VERIFIED: 92 prism weight scopes`. A timeout or `UNKNOWN` is not an exclusion.
