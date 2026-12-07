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

**Geometry correction.** The two native donors and the exact
chromatic claims stand, but neither fully probed target is
biplanar. The union of the two starting caps and the probes
has 21 distinct labels: two groups of ten share the genuine
Hajós root, and there are two common probes. Each probed cap
contains 59 edges after its extra deletion. Their shared
triangle uses three edges once, and the bridge adds one:
(59+59-3+1=116>6\cdot21-12=114). This is an induced
density obstruction, independent of the lengths of the two
chains. Adding more links elsewhere cannot repair it.

The useful surviving construction is the actual sparse
rank-eight Hajós donor. To use both full probes, alter the
dense starts themselves or do not identify their roots
there. On the [separate three-body rail target](../2026-12-07-sparse-ore-chain-escapes-the-clique-reserve-obstruction/README.md),
the dense caps share only the two probes, so this 21-label
obstruction does not apply.

Run `python check.py` with NetworkX. It independently rebuilds
the Ore and Hajós operations, checks both actual donor rotations,
and verifies the exact-ten targets' original words and the 21-label obstruction.
