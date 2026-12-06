# The abstract two-page K8 split census

This is a catalogue of K8 edge partitions into two planar graphs,
not a catalogue of all plane embeddings and not a 10-colour witness.
It broadens the local cores used in the
[three-face carrier construction](../2026-12-06-wheel-disk-atlas/README.md).

* **2,198** classes up to simultaneous relabelling with the two pages
  distinguished.
* **1,104** classes if the pages may also be exchanged. Exactly 10
  ordered classes are fixed by page exchange.
* **66,121,776** labelled splits with the pages distinguished.

For completeness, delete vertex 7 from any split and relabel the
remaining graph to a representative in the seven-vertex atlas.
Both induced pages are still planar. There are 1,044 distinct
seven-vertex representatives, whose orbit weights sum to all
2,097,152 labelled seven-vertex graphs. Exactly 600 of those
representatives and their complements are simultaneously planar.
Extend each surviving fixed-labelled graph by all possible neighbour
sets for vertex 7, checking both pages independently. The planar
Euler bound leaves 74,222 extensions to test. Exact isomorphism,
not just a hash match, merges equivalent resulting splits.

The catalogue stores the red edge mask, the complementary class
index and the labelling count for each class. Every blue edge is
determined by that mask. Run `python3 verify.py` with NetworkX to
check every archived class, its layer planarity, the complement
involution and label weights. Run `python3 verify.py --full` to
re-enumerate all seven-vertex atlas extensions with the ordinary
NetworkX planarity routine. The search census used a fast Boolean
planarity implementation with separate literal checks of the accepted
representatives. No timeout or unverified hash collision affects the
counts.

## Every split admits three exposure carriers

For each ordered split, the companion catalogue gives a partition
of the eight vertices into three nonempty supports such that adding
one synthetic carrier on the first page and two on the second is
planar on both pages. The supports specify the respective carrier's
neighbours. This is a **universal result over the 2,198 abstract
splits**, not a sample of embeddings. The groups are disjoint
because we require exposure at least once; extra duplicate
exposures are not needed for the existence result.

One carrier on each page cannot suffice. If they collectively
touch all eight core vertices, identifying their labels produces
two planar pages of K9, which is impossible by the
[Battle–Harary–Kodama theorem](https://doi.org/10.1090/S0002-9904-1962-10850-7).
Thus the minimum number of carriers, requiring at least one per
page, is three for every split. The three labelled supports by
themselves do not prescribe a chromatic obstruction.

Run `python3 verify_carriers.py` to verify both augmented graphs
for every row independently with NetworkX.

## Two exceptions to seven reachable vertices

Although a single carrier on each page cannot reach all eight, it
can simultaneously reach **seven** in 2,196 of the 2,198 ordered
types. In the other **two**, the best is **six**. Both exceptions
are fixed by page exchange, and they are distinct up to relabelling.
The data give explicit positive support sets throughout. For those
two exceptions, the checker also exhausts all possible supports
using their inclusion-maximal planar synthetic apices; for the
remaining classes the impossibility of eight follows from K9.
Run `python3 verify_exposure.py` for the separate exact check.
