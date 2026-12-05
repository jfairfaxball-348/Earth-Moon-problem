# E4 cannot have two planar layers: a saturated triangle-free shell

E4 is the labelled 26-vertex, 142-edge exact-ten graph in the
[edge-exchange checkpoint](../2026-12-05-edge-exchanges/README.md).
It contains a spanning triangle-free edge set (F) of size 96,
exactly (4n-8). The labelled shell is included here.
This checkpoint rules out E4 only.

## The shell forces two quadrangulations

If E4 had two planar pages, each would get exactly (2n-4=48)
edges of (F), since the restrictions are triangle-free. Equality
forces those spanning restrictions to be connected and
2-connected: isolated components, a bridge, or a nontrivial split
at a cut vertex loses at least one edge from the bound.
Every face of each restriction is therefore a simple
quadrangle, and each restriction is bipartite.

Give every vertex two bits, one for each page's shell
bipartition. An edge of (F) must differ in the bit corresponding
to the page it occupies. Every other edge of E4 must be a
diagonal of a quadrangle and hence agree in that page's bit.
At most one diagonal can be drawn inside any fixed quadrangle.
These rules constrain both page choices and the possible
bipartitions.

The enumeration groups vertices with the same closed
neighbourhood in E4 and the same open neighbourhood in F.
Permuting vertices within one of these banks preserves both
graphs. Flipping the two bipartition labels lets one anchor
vertex have signature zero, and swapping pages exchanges
signatures one and two. This gives an exhaustive finite
enumeration of label counts in the banks.

After quotienting by page swap, **13,018** profiles remain.
The shell degree, edge caps and forced nonplanar subgraphs
eliminate 12,968. For the remaining **50** profiles, an exact
necessary quadrangulation and diagonal model is infeasible.
The replay checks the labelled shell and all of these steps;
an unknown solver result is not counted as an exclusion.

## Replay

With Python, NetworkX and python-sat, run from this directory:

```sh
python3 verify_shell.py
```

The replay regenerates the label profiles before checking
the quadrangulation models. It also checks that the graph
matches the earlier labelled E4.
