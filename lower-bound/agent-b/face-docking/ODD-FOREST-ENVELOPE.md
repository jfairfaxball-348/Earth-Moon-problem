# One word survives the whole chord envelope and every fixed-chart forest

On the joint A/B 37/205 graph ([#1385](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1385)), compare two operations.

* **Chords:** keep all 205 old edges. From the original 104+101 split, transfer at most two distinct edges between pages. In any embedding of a resulting planar partition, add any set of drawable edges on the old vertices.
* **Forest:** on each resulting partition use the particular pair of rotation systems saved in `odd-drawing-forest-envelope.json`. Add any number of new vertices that induce a forest, with any drawable edges to old vertices. Old-to-old chords are allowed at the same time.

One explicit nine-word works for all chord-only outcomes and extends to all of the stated forest outcomes. This verifies a local obstruction to completion, not a global redraw exclusion.

## Fixed-chart extension rule

Let the two old pages be connected with specified plane embeddings and let a proper old (k)-word colour every old-vertex chord allowed for consideration. Suppose every union of two facial vertex sets, one from each old page, uses at most (k-r) of the old hues. In any extension preserving those embeddings, every new vertex lies in a face of each old page and each old neighbour on that page belongs to the boundary of that face. This remains true when there are new chords or new-new edges, since deleting them restores the old drawings. Consequently at least (r) hues are available at each new vertex. If the induced graph on the new vertices is ((r-1))-degenerate, delete a vertex of degree at most (r-1) repeatedly and colour in reverse deletion order. The old word extends.

On this graph, the 1 + 205 + 20,910 possible transfer masks give 1 + 6 + 17 planar partitions. The union of single-edge chord possibilities has **11** edges, counted by testing the insertion into each page as an abstract planarity problem. Thus this part covers every embedding of each of the 24 edge partitions. All 11 chords are proper in the same archived nine-word. One explicitly checked embedding pair per partition has 53 inclusion-maximal face-union sets of size at least eight, and every face union uses at most **seven** hues under that word. Apply the rule with (k=9,r=2).

Design consequence: within these saved embeddings no forest of satellites, however large, can close the lower bound. A new topology must change the old edge partition or its facial apertures, introduce a cycle or denser interactions among new vertices, or modify the old graph. Do not read failure to extend in an alternate embedding as established. In particular we do not claim the same facial bound for every embedding of a partition.

Run `python replay-odd-forest-envelope.py odd-drawing-forest-envelope.json`; requires NetworkX for exhaustive chord and page tests. No SAT solver is needed to replay the saved word and rotations.

## Euler strengthening: even an arbitrary planar exterior is insufficient

This host has deficit five, `6*37 − 12 − 205 = 5`. The same word actually extends across **every planar exterior** in the saved rotation pairs, not just forests. Here “planar exterior” refers to the graph induced by all the new vertices in the union of the two pages, independently of how its edges are allocated. The same conclusion holds for a 3-degenerate exterior, even if it is not planar.

To see this, for any biplanar host of order at least three and deficit δ, keep the old vertices and repeatedly peel a new vertex whose **total degree** in the current graph is at most eight. Such vertices can be put back greedily when the rest has been nine-coloured. If t new vertices remain, write e for edges inside them and s for their contacts to the host. The degree sum gives 9t ≤ 2e+s. Hereditary two-page Euler gives s+e ≤ 6t+δ (any added chords on the host only tighten this). Thus **e ≥ 3t−δ**. With δ≤5, t≥3 contradicts e≤3t−6 for a planar or 3-degenerate residual. If t≤2, the archived word gives at least two choices per remaining vertex, enough to respect their possible one edge. Then restore the peeled vertices.

In particular a triangle, or any number of coupled exterior cycles inducing a planar graph, cannot suffice in these saved embeddings. A completion preserving these rotations and old edges must have a nonplanar exterior with a residual induced core of at least five vertices, at least 9 total neighbours per remaining vertex, and at least 3t−5 internal edges. At exactly five it must be K5. Changing the chart's aperture portfolio remains another option. This strengthening needs no additional solver experiment.
