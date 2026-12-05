# Residual two-edge exchanges: complete closure of RX0–RX4

The [residual exchange checkpoint](../2026-12-05-residual-two-exchanges/README.md)
contains five labelled 26-vertex, 142-edge graphs with chromatic
number exactly ten. All five now fail biplanarity:

| Graph | Geometry exclusion |
| --- | --- |
| RX0 | [Saturated triangle-free shell](../2026-12-05-residual-saturated-shells/README.md) |
| RX1 | [1,882 fixed-fill cases](../2026-12-05-residual-two-exchanges/README.md) |
| RX2 | 4,938 fixed-fill cases |
| RX3 | 4,692 fixed-fill cases |
| RX4 | [Saturated triangle-free shell](../2026-12-05-residual-saturated-shells/README.md) |

RX2 and RX3 each have a deficit of two from two
triangulations. In any bipartition into planar edge layers, fill
each page independently to a simple triangulation on the same
labelled vertices. Up to exchanging pages, the fill counts are
(0,2) or (1,1). A missing edge may be used on both pages only if
it is absent from the original graph; an original edge used as
a fill on one page belongs to the opposite original page. The
archive is exhaustive over these choices up to verified graph
automorphisms. Every representative is infeasible in the
necessary two-page triangulation model.

This closes only the five retained RX graphs. It says nothing
about other starting graphs, more edits, or the existence of
an Earth–Moon witness outside this checkpoint.

## Replay

With Python, NetworkX and python-sat, first confirm the short
colour certificate and the edits from the documented parent graphs:

```sh
python3 ../2026-12-05-residual-two-exchanges/verify_colour.py \
  ../2026-12-05-residual-two-exchanges/residual_graphs.json.gz
```

Then independently replay the fill orbit coverage and the
ordinary-CNF geometry models for RX2 and RX3:

```sh
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_RX2.json.gz
python3 ../2026-12-05-apex-k4-two-fill/verify.py geometry_RX3.json.gz
```

The exhaustive runs used native cardinality constraints. In
addition, for each graph and each page-count mode, two cases
were encoded as ordinary CNF, rerun with another solver, and
independently checked with DRAT-trim. `audit.json` identifies
the case names and counts. A timeout in any replay is not a
negative certificate.
