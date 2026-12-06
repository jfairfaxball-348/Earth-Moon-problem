# The full two-K₇ clean shadow case is excluded

In the one-universal order-16 branch, suppose the
eight-vertex-critical factor H on 15 labels contains two
disjoint K₇s. **No clean selective-shadow lift of this
donor is both biplanar and non-nine-colourable.** This
includes arbitrary extra old edges in H, not merely the
eleven [minimal two-clique templates](../2026-12-06-two-disjoint-k7-factors/README.md).

Keep the two cliques and find a spanning minimal factor
from the eleven-template normal form. The old graph is
the factor plus its universal vertex, with one cleared
edge. The selected groups stay disjoint and independent
in a subgraph, and shrinking the old graph only shrinks
each group's shadow neighbourhood. Thus every affordable
configuration of the full graph occurs in our minimal
enumeration, before adding back the extra old edges.

There are two cases, depending on whether the cleared
edge belongs to the minimal graph:

1. If it does not, the template retains **all** its old
   edges. The replay checks all 81 affordable group-orbit
   records. Every one retains an old K₈ with at most one
   selected vertex, so it already produces a literal
   K₉, independently of any extra edges.
2. If the edge does belong to the template, clear it.
   Of 2,880 affordable group-orbit records, 2,708 yield
   a literal K₉ the same way. Each of the 172 others
   has at most one unit of Euler slack left. Adding an
   old edge costs at least one: the graph keeps the new
   old edge and may also gain shadow incidences, but it
   cannot lose any edge while the groups stay fixed.
   Therefore at most **one** extra old edge can occur
   in a surviving full lift. Test every permitted one.
   There are 1,304 extensions over the Euler bound,
   102 with a literal K₉, and 2,394 remaining extensions.
   These and the 172 original cases have explicit
   proper nine-colourings.

The role stabilizers only permute genuine identical
old roles within each of the two cliques. The cleared
endpoints are fixed separately. A group record is the
multiset of its group role multisets, so matching
records can be related by a role-preserving permutation
extended over unused labels. Because the remaining
one-edge extensions are all tested, this reduction also
covers every labelled extra edge.

An old K₈ with one selected vertex produces a K₉ by
using its shadow, the other seven old vertices, and
the apex. If no vertex is selected, attach the apex
to the whole K₈. Neither case is biplanar. The check
uses the $6n-12$ edge bound and [Tutte's K₉ theorem](https://doi.org/10.4153/CMB-1963-026-x).

Run `python3 verify.py --out replay.json`. The standalone
replay regenerates the complete list of 2,566 labelled
graphs requiring colour checks, verifies the allocated
Euler slack and checks the 192-palette cover edge by edge.

In particular this closes the entire 55–57-edge
one-universal range: by the [small-excess family
theorem, summarized in item 5](https://rstation.ai/problems/earth_moon/papers/97),
its spanning eight-edge-critical factor contains two
disjoint K₇s, which remain present in H. Factors with
no pair of disjoint K₇s above that edge range are not
covered by this checkpoint.
