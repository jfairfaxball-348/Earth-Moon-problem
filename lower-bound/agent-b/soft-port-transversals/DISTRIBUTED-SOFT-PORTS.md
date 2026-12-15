# Geometric slack without losing the soft-port colour proof

## What one-edge thinning does and does not buy

In the old 45/258 graph every edge deletion admits nine colours. In the old 52/300 graph exactly one edge can be removed while retaining ten: **(5,26)** on the saved labels. The resulting **52/299** is genuinely ten-critical. A canonical proper-nine CNF was DRAT-refuted (the real anchor triangle is pinned only to break hue symmetry), its proper ten-word survives, and there is a literal proper nine-word for every one of its 299 single-edge deletions. A critical subgraph cannot be found by any further thinning of this graph alone.

It is also **nonbiplanar**. Any planar split has a 150-edge page and a 149-edge page. The former is a triangulation. The latter is 2-connected (a simple planar graph with a cut vertex on 52 sites has at most 148 edges), and hence it has one simple quadrilateral face and all other faces triangular. The necessary face-incidence CNF allows every literal triangle and every four-cycle, assigns exactly two selected faces to every owned edge and fixes no interface assignments. Its DRAT refutation was checked independently. Both proof generators are included; use a working directory with scratch space for the proof trace. No target was posted to the geometry frontier.

```
python certify-trim299-colour.py
python certify-trim299-faces.py /tmp/soft-proof
drat-trim trim299-colour.cnf trim299-colour.drat
drat-trim /tmp/soft-proof/trim299.cnf /tmp/soft-proof/trim299.drat
```

## Distribute the named anchors, preserving every comparison

For each of the three comparison lanes, use one actual anchor **per connected component of that lane**, rather than one anchor for the whole lane. Each comparison still tests two outlets attached to the *same* anchor label. Therefore the same equal-lane assignment proof rules out nine, regardless of whether distinct new anchors happen to share a hue. A ten-word can simply give all anchors of a given lane the original lane's hue, greedily colour the outlets with seven other hues, and fill each private four independently. This buys real extra slack without weakening the per-copy obstruction.

- From the six-copy table this gives **47/261**, with slack nine. It is isomorphic to [A #1476](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1476); no duplicate target is posted here. Independent min-cut verified every induced Euler constraint. A's 24/126 rung seed was replayed; exhaustive repairs within five old-edge transfers did not place its two omitted edges, and radius six was capped. No unrestricted geometry verdict.
- From the seven-copy table it gives **55/305**, with slack thirteen, clique number seven, and only two triangleless comparisons. Exact ten follows from the same 2,187 checked equal-lane assignments; the explicit ten-word is included. Every induced Euler inequality was verified (704 triangle-pinned min-cuts, with a separate trivial bound for triangle-free subsets). The repository's link, contacts, satellite, and forced-pair finders did not close it. Its anchors-and-outputs interface has an explicit **27/95 [60+35]** split. This is a partial seed, not a full split: the 28 private guard vertices remain unplaced. The full 55-site graph is geometrically open.

```
python distributed-soft.py soft-face-obstruction-7.json
python distributed-euler.py distributed-55.json
python replay-distributed55.py
```

For the induced Euler check, any minimal violating subset must have minimum degree at least seven. In a triangle-free induced subset every non-anchor has at most two neighbours in its own module, since the module has independence number two, and at most four bridge neighbours. Remove all of them, leaving at most six anchors. So a minimal violation contains a triangle. The min-cut certificate searches all vertex subsets containing each literal triangle. It is stronger than just testing unions of whole modules.
