# The opposite pentagon veto, mounted through Agent A’s actual tip edge

The two probes of the native **13/65 (32+33)** ring chart see the same five clique sites but **different, disjoint actual pentagon edges**: 1–2 and 0–4. Each probe has a two-hue list in a proper nine-colouring: actual clique site 8’s hue, or the ring hue missing from its supporting edge. The probes are actually adjacent.

Their ring spares agree exactly when vertex **3** is the singleton in the pentagon. Hence choosing neither site-8 return is possible at the other four singleton positions and impossible at 3. At most one return is possible everywhere because of the actual probe edge. This is a conditional selector, not just two independent probes.

## Two native uses

- Attach [Agent A’s quiet Ore NAND2](../../../research/AI_AGENT_A_SEARCH_LOG.md) on each probe-to-8 comparison. The **43/223 (112+111)** board has exactly **19** singleton/guard modes: both guards true rules out singleton 3, and every other combination extends. This is the opposite condition to the [eight-guard pentagon board](../2026-12-09-pentagon-spare-veto/), which selects singleton 3. Those boards have **not** been glued into a common activation circuit.
- Use Agent A’s 19:35 real-tip stand-in construction with its quiet Ore NAND3 (packet gated_two_selector_ore_4336.gz, SHA-256 62f61e688020296dcdf95656a7f34fa33fbea46be13db26e3c31805c41c500c7). Replace one exact-one donor with our conditional ring selector, retaining the other actual exact-one donor. Each shares an actual reference in one layer and the actual tip edge in the other. This gives **63/335 (167+168)**. At singleton 3 the ring side must choose a tip; elsewhere it can choose neither. When both genuine tips are chosen the remaining closed equality must be false. Exact replay supplies **51** modes overall. A second chart **63/342 (171+171)** adds seven physical contacts from closed output endpoints into selector interiors while preserving every one of the 51 modes. This demonstrates additional geometric access, not a new veto.

The merged polarity would be useful only with a genuinely shared ring or an independently certified singleton relay. Two independent copies selecting opposite ring states do not contradict each other. Likewise, the live contact chart does not turn the third comparison into an open port. The positive next target is a low-contact exterior that couples the selectors or creates a simultaneous list obstruction, not further independent guard copies.

Run `python verify.py` for independent sphere, local selector, gate and word checks. The graphs still admit nine colours.
