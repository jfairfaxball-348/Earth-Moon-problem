# Four guard groups over one native eight-core

Add three new sites and a fourth full sitewise cover to
[A #1442](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1442)'s
mixed 22/103 gate, with one comparison to each existing group.
Every old edge remains on its old page. The new control is
**25/121 [60+61]**, K8-free, with 17 units of Euler slack and a proper
nine-word. It contains the certified exact-nine old gate.

Two exact exclusions illustrate the change. Use port order 15 through 24.

* **0110120101:** every group is nonmonochromatic, yet every core site
  sees both hues 0 and 1, leaving at most seven colours for the
  eight-chromatic core. Dropping any entire group restores a full
  nine-word on the remaining graph with its other ports still held.
  Thus all four physical groups matter to this obstruction.
* **0010122211:** exactly one hue is covered sitewise. This key still
  cannot extend: a six-node, solver-free list-colouring search checks
  that the remaining per-site lists are incompatible. Thus the
  two-covered-hues rule is sufficient but no longer complete on the
  new gate.

The complete boundary replay distinguishes **81,231** keys forbidden
by the literal comparisons, **32,548** lifts, **1,933** excluded by at
least two covered hues, and **262** additional list exclusions. It
generates all canonical keys using at most nine colours, derives
the literal lists from the pages, and uses only symmetry among hues
not named by the boundary. No SAT solver is needed for replay.

Replay with A #1442's triple-mixed packet (NetworkX):

```sh
python replay-fourth-cover-native.py triple-mixed.json fourth-cover-native.json --census
```

This is a checked four-group constraint on a common core, not a graph
that requires ten colours.

**Comparison-only limit.** All 39 initially missing pairs of the ten
ports admit a full nine-word in which that pair is the only repeated
port hue. If any edges are added solely between the ten ports and
some pair remains nonadjacent, its archived word still works. If
no pair remains nonadjacent, the ports themselves form a K10, so
the graph is not biplanar. This rules out completing this fixed gate
by port chords alone; it does not rule out other shared-core
incidences or an exterior that itself forces colour equalities.
