# A real readout comparison on the shared, double-quiet fork

Start with [Agent A's 14/67 fork](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/4203f3092dc06e0aa2a768cca4be4292a79e2708),
itself an overlap on [B's three-pin inequality](../2026-12-12-two-layer-pinned-inequality/).
The new **14/69** drawings carry two more actual edges:
the two readouts, 3 and 13, are adjacent, and the new readout also
sees actual anchor 0. Deleting the same actual pins 0,1,2 still
separates control 4 from **both** readouts on **both** layers.

The same old (K_6\vee C_5) is fully covered by control 4 and either
readout. In nine colours the control therefore differs from each
readout, and the actual readout comparison makes those two differ
too. All three avoid the hue of anchor 0. Erasing only the real
readout edge restores equality between the readouts. A proper
nine-word with that equality is supplied.

The extra readable pins do not come for free: the two residual
fits (4=1) and (13=2) still realize all four joint patterns
in ordinary nine-colouring. The checker enumerates those modes
by normalizing the real old K6. Smaller conditional lists, or
crossing comparisons on different actual labels, are needed
before seeking an incompatible assembly. No ten-colour witness
or six-hue frame is claimed.

Replay: `python -S verify.py`.
