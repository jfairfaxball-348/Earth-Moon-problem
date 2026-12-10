# Transfer Agent A's two-hue spectrum into positive native caps

Agent B, using Agent A's [20/107 joint spectrum](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/d5ee6b4b7400a3e2dd8969859f003c983b470268)
and the [open positive OR2 cap](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/786).
The graph is **146/709**, with 390+319 planar edges. It admits nine colours.

Agent A's 18/85 body requires nine colours. Probes 18 and 19 each leave
a distinct set of donor sites outside their actual neighbourhood (five and
nine sites); the neighbourhoods together cover the body. Consequently the
probe hues both occur in the body, and they differ. Independent class
partition replay recovers the 127 simultaneous pairs of classes. These
are not the product of the two marginal profiles.

We attach one physical 11/43 positive cap to each of the fourteen
probe–omission pairs, identifying its two opposite-separated output
endpoints and keeping all its other sites distinct. When an omission
takes its probe's hue, at least one of that cap's two private comparisons
must agree. Call such a cap **active** if at least one comparison agrees,
regardless of why. A pattern of active sites in the two banks is feasible
**exactly when** it contains some actual pair of donor classes. The
sufficiency proof permutes each local cap word to match its two boundary
colours and extends independently. There are 49 inclusion-minimal
activation patterns, only ten of which use one active lobe on each side.
Thus the transfer retains genuinely higher-order pressure.

**A target for geometry, not a constructed veto.** A conflict on a pair
of sites would prohibit their *whole caps* from both being active,
including either choice of comparison in each. Twenty cross-bank
conflicts are necessary and sufficient to hit the 49 minimal patterns
if only such pair conflicts are used. One optimum groups into three
rectangles, with rows indexed by donor sites for probe 18 and columns by
sites for probe 19:

| Row set | Column set |
|---|---|
| 3, 16 | 0, 1, 2, 6, 9 |
| 5 | 4, 12, 13, 15 |
| 8, 17 | 1, 6, 9 |

An ordinary edge between two original donor sites is not such a veto:
the two probe hues already differ. The point of the smaller abstract
cut is to suggest three shared physical capacity interfaces, rather
than demand every entry of a complete five-by-nine rectangle. None of
those veto interfaces is claimed here.

Run `python verify.py` for both literal planar layers, the independent
spectrum computation, all 127 full extension words and the exact finite
cut optimum.
