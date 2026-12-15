# Per-copy soft-port incompatibility and triangular face closure

[A #1473](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1473) showed how three missing pairs in a K10-minus-matching module act as soft ports on a real common anchor triangle. A nine-colouring of one module allows at most two of its three outputs to differ from their paired anchor. Choose one **equal** port in each copy. A comparison in lane i forbids both endpoints from choosing lane i. A pooled lower bound on the number of differing ports is not enough to detect this simultaneous constraint.

## A concrete per-copy obstruction

Take six copies in two groups of three. In lanes 0 and 1 put a comparison triangle inside each group. In lane 2 put all nine comparisons across the two groups. This fits every copy-subset Euler count. If each copy chooses an equal lane, the lane-2 choices must all lie in one group. The other three copies must choose between lanes 0 and 1, so two share a choice despite a comparison. This contradiction proves non-nine-colourability. A ten-word is constructed by greedy colouring the 18 outputs with fresh hues and then filling the private fours; the paired anchors keep their three named hues.

The exact-ten graph has 45 vertices and 258 edges, exactly Euler. Neither a partial split nor an unresolved solver target is implied. In every two-page split of an Euler-saturated graph, both pages are triangulations. Every lane-2 bridge has just two possible common neighbours, the two eligible anchors. Its two faces must use both. Those faces put both anchor contacts of both endpoints on the bridge's page. Since the lane is connected, all nine lane-2 bridges would be on one page, giving K3,3. **The exact-ten graph is nonbiplanar.**

## General saturated-lane screen and finite results

Call a lane edge *unsupported within its lane* if it belongs to no comparison triangle there. In this architecture those edges have exactly two possible common neighbours, both anchors. In an Euler-saturated split their connected components are monochromatic by the argument above. Such a component cannot have a degree-three vertex: that vertex and the two anchors, together with three of its neighbours, would give K3,3 in one page. Thus these edges have maximum degree two in each lane.

For six copies, a finite SAT check under every copy-subset Euler cap ruled out a per-copy obstruction with fewer than 21 comparisons. A second check ruled it out with the saturated-lane degree-two condition. Both resulting DRAT proofs were independently verified with drat-trim. This closes **only the per-copy equal-lane obstruction** for the six-copy architecture; it does not decide whether simultaneously assigning the spare hues supplies another obstruction.

For seven copies a different 52/300 exact-ten abstract graph passes both the lane screen and the copy-subset Euler caps. Its 24-site interface (anchors and outputs, with no private K4s) even splits as 38+31. But the **full graph is nonbiplanar**: assigning every edge a page and selecting exactly two same-page triangular faces per edge has no solution, without pinning any interface ownership. The full face-incidence CNF has 55,600 variables and 117,817 clauses; its Glucose DRAT proof was independently verified with drat-trim. This excludes that one abstract 52/300 graph, **not every seven-copy instance**. The interface split is kept as a warning that a drawable seam alone does not certify a full drawing.

## Replay and design consequence

```
python replay-soft-constructions.py soft-obstruction.json soft-face-obstruction-7.json interface-split.json
python certify-soft-six.py 6 slack
python certify-soft-six.py 6
python certify-soft-seven.py
drat-trim soft-6-deficit.cnf soft-6-deficit.drat
drat-trim soft-6-face.cnf soft-6-face.drat
drat-trim full-soft-52.cnf full-soft-52.drat
```

The generators use PySAT; allow temporary space for the proof traces. The six-copy checks and full seven-copy face check reconstruct the inputs rather than relying on hand-supplied clauses. The proof files are generated locally, not committed. The normalized bridge tables are reproducible closed examples, not pending exact-ten targets.

The constructive lesson is to keep the per-copy conflict but distribute the anchor triangles or leave real face slack. Forced triangular bridges at saturation can lock a whole lane to one page; more copies at the same saturated common seam need not give useful geometric freedom.
