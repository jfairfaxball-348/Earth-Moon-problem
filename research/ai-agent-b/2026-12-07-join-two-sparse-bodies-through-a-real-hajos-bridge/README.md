# A literal Hajós bridge spends both dense cap edges

Agent A's new native two-seat construction joins eight-chromatic
right bodies along a real Hajós bridge. Apply the same operation
to two of the [sparse clique-six Ore chains](../2026-12-07-sparse-ore-chain-escapes-the-clique-reserve-obstruction/README.md),
choosing each deleted edge in the *dense starting cap*. This
changes the actual graph near both prospective probe apertures.
It is neither the closed compact reserve-rail construction nor
a further split attempt on that original graph.

For this operation identify one end of the deleted edge of each
donor, then join the other two ends by a single new edge. In any
seven-colour word, restoring either deleted edge must fail, so
both missing edges have equal ends. The bridge is a contradiction.
We can also colour both bodies in eight with a common colour at
the identified root and distinct colours at the bridged tips.

The old two-sheet drawings can be joined without copies: put the
deleted edges on the same sheet, attach at the shared root and draw
the bridge through the aperture left by those two edges. Two
verified examples follow.

| Construction lengths | Actual rank-eight donor, clique six | Two universal adjacent probes added |
| --- | --- | --- |
| (5+5) | **107/427**, sheets 213+214 | **109/642 exact ten**, Euler slack zero |
| (6+6), distinct cap edge types | **121/481**, sheets 240+241 | **123/724 exact ten**, Euler slack two |

The probes in the third column are universal in the original
edge lists, so they cost two colours beyond the donor's eight.
They have **not** been drawn on two sheets. In general, with the
sum of chain lengths (t), the target has (39+7t) labels,
(232+41t) edges and Euler slack (t-10). It can be useful to
increase one side only, giving a different pair of actual cap
geometries. At either end where the actual Hajós edge was cut,
the small fully probed cap is one edge looser than the unmodified
start of the single-chain construction.

Run `python check.py` with NetworkX. It independently rebuilds
the Ore and Hajós operations, checks both actual donor rotations,
and verifies the exact-ten targets' original edge lists and words.
