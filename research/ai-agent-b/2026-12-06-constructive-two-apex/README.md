# Searching with two fixed universal vertices and actual planar layers

This is a constructive search for a ten-chromatic biplanar graph of the form
`K2 join H`. It is not an exclusion of that family. All three generators
start with two edge-disjoint triangulations on the same labelled vertex set.
Labels 0 and 1 are universal in the union. The search works on successfully
constructed pairs, not on a density surrogate for planarity. Accepted local
changes are internal diagonal flips in one triangulation; they do not change
the universal spokes, and the proposed new edge cannot already occur in
either page.

* **Stacked** constructs complementary spoke patterns together, then favours
  large 7-cores with a small deficit. A sparse set of states reaches exact
  colouring after cheap greedy trials.
* **Coloured** retains proper 7-colourings of a body or a core and favours
  edges that invalidate them. A bounded exact colouring screen is run at
  frontiers. The purpose of the palette bank is to guide search, not certify
  non-colourability.
* **Packed** grows two triangulations separately, then searches for a
  permutation within complementary spoke classes that packs the pages
  without a duplicate edge. A local clique-pressure term and the palette
  bank guide subsequent flips.

If the body has an 8-chromatic subgraph then its 7-core is nonempty, and any
proper 7-colouring of that core extends over the peeled vertices. Conversely
the two universal vertices require two fresh colours. A search reservation
must still be checked independently on the whole labelled edge union, for
both planarity and exact chromatic number.

## A necessary boundary condition

Suppose two pieces each include the same universal pair `x,y`, and their old
vertex sets are disjoint. Let a piece on `n >= 4` vertices have deficit
`6n-12-e`. If one piece is saturated and the other has deficit at most two,
the union is not biplanar.

Indeed, restrict a hypothetical two-page split to the first piece. Both
pages of the restriction are triangulations. In the page without `xy`,
there is no face incident to both `x` and `y`. The other piece in that
page must disconnect the terminals: an `x-y` path would run through
vertices outside the first piece and therefore through one face of it.
A disconnected simple planar graph on `n >= 4` vertices has at most
`3n-9` edges (sum the planar bounds over components, treating orders 1 and
2 separately). Its other page has at most `3n-6` edges, forcing deficit
at least three. The same deficit threshold applies if the old sets share
exactly one vertex: the shared triangle has three edges, so Euler's bound on
the union directly implies that the two deficits add up to at least three.

This strengthens the saturated-overlap test for two single-deletion Hajós
pieces: a saturated one cannot coexist with a second one that is short by
only one or two edges, whether their old labels intersect in zero or one
places. It does not apply once the second deficit is three or more.

## Replay and evidence

```sh
python -m pip install networkx
python verify.py
for mode in stacked coloured packed; do
    g++ -std=c++17 -O3 dual_${mode}_apex_search.cpp -o ./search-${mode}
    mkdir -p out-${mode}
    ./search-${mode} 30 20261206 out-${mode} 2
done
```

The generator is time bounded; count receipts will vary by hardware.
`summary.json` records the campaign runs. Counts are visits, including
potential repeated graphs, and only the `screened` rows actually received
the exact internal colouring decision. These finite samples are not an
exhaustive search. `controls.json` contains one actual saved pair from each
variant. The independent checker recomputes each page's planarity, checks
edge disjointness, both universal labels, old 7-core size, and the supplied
proper colouring on every old edge. The controls are therefore not
ten-chromatic witnesses.
