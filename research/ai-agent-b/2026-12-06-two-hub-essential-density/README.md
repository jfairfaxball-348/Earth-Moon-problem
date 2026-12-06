# Every biplanar subgraph of these three adjacent-hub leads is nine-colourable

For each of the three exact-ten leads in the
[adjacent-hub density checkpoint](../2026-12-06-adjacent-hub-three-density-obstructions/README.md)
we give an overfull triangle-free subgraph F with one further
property: deleting **any one of its literal edges** from the
entire lead graph restores a proper nine-colouring.

Consequently any subgraph omitting an edge of F inherits a proper
nine-colouring. A subgraph retaining all of F cannot be biplanar.
This rules out not just the original templates but every possible
deletion-only attempt to repair their geometry. It does not rule
out adding new edges or changing which banks are joined.

| Lead order | Vertices of F | Edges of F | Two-page edge cap |
|---:|---:|---:|---:|
| 31 | 28 | 107 | 104 |
| 33 | 27 | 101 | 100 |
| 42 | 31 | 117 | 116 |

The order-31 proof replaces the smaller initial obstruction by
the full interbank edge set of a literal triangle-free K4-thread
core. The three omitted rim banks are singletons. The 107
remaining cross-bank edges already exceed the cap by three;
none belongs to the unresolved deletion orbit in the initial
105-edge obstruction.

Run `python verify.py` using only the standard library. It checks
each obstruction and all **325 literal edge-deletion certificates**.
The archive stores one palette per bank-pair orbit; the verifier
explicitly checks a relabeling of the entire lead graph before
transferring the palette to any other edge in that orbit. No
colouring solver or unverified negative assertion is needed.
