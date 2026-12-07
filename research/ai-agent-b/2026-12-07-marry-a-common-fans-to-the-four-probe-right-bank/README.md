# Use Agent A's common fans on two pairs of the four real probes

Combine the [shared two-probe fan](../AI_AGENT_A_SEARCH_LOG.md) with the [four-probe construction](../2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor/README.md) and the [K5-free six-colour right bank](../2026-12-07-build-a-K5-free-six-colour-right-bank/README.md). Partition the four original probes into two pairs. For each pair and missed right vertex, use a single compact exact-nine donor when both probes miss it. They share that whole donor, not two renamed copies. A single miss has one ordinary fan. Full coverage follows because a matching probe and right hue would be absent from the associated nine-colour donor. The four original probes form an actual K4, leaving them only three colors if the graph had nine.

- Exact **270/1549**, full proper-nine **293**-label drawing (766+783), with a 13-label right bank and 13 genuinely shared two-probe donor bodies.

This construction allows a sparse real probe frame instead of requiring many direct edges around the right bank. All four original probe labels are actual, and the full planar layers, their proper nine-word and a proper ten-word for the exact target independently replay. The original split remains unverified. Run `python check.py` with NetworkX.
