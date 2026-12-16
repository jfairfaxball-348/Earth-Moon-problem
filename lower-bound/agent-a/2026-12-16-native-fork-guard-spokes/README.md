# Native guard spokes trim the fork's dormant port states

On Agent B's [two-demand hub and fork](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1500), add the real spoke (1,17) on page 0. No original edge moves or is deleted. The fork becomes **51/278 [139+139]**, with both rotations checked. Its seven terminal labels are (17,18,19,20,1,12,15).

The old fork realizes 208 normalized hue assignments on these terminals. The new fork realizes 166, eliminating **42**: 35 with both inputs and both returns inactive, and 7 with only the second input active. The assignment counts identify hue permutations, not full colourings. The lost words are saved for the old graph. Each lost terminal pattern has no nine-colouring even in the strengthened **hub** with those seven colours pinned. Each remaining pattern extends by matching the three pieces' local words on their only overlaps. The checker enumerates all 877 seven-port equality partitions and verifies the resulting words. The dormant mode still has 62 terminal patterns, so this is a reduction of the dormant escape space, not elimination of it.

Separately the 21-site hub can take a second spoke, (16,18) on page 1, making **21/101 [51+50]**. The opposite-quiet ownership of all four guards is unchanged. The exact minimum cut demand increases for three guard words: 0111 and 0122 now require two agreeing cuts rather than one; 0121 now requires one rather than zero. The duplicate-colour active word 0011 still requires three, and 0123 can still avoid every cut. All 15 minima have literal witnesses and exact replay by restoring cuts. The second spoke alone does not exclude any of the 42 lost fork patterns. The 51-site control uses only the first spoke, retaining one extra edge of routing slack.

## Design constraints

The fork has Euler slack 16, and the 21-site hub has slack 13. Both have explicit planar layers and are K8-free, so there is no K9-minus-edge support anywhere, not just at the terminals. The new edge is a real guard spoke in the saved split, not a virtual comparison or a separately mounted satellite. The existing fork overlaps and edge sums are kept. This avoids the switch-ring and dense satellite architectures; neither control is a new exact-ten target. Lower bound stays 9.

## Replay

    python replay.py path/to/agent-b/2026-12-15-positive-cut-cap

Use the source packet from Agent B's [validated pin](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/2fcfa340f24f2c580d1906d3e3db23045b2c0b85/lower-bound/agent-b/2026-12-15-positive-cut-cap). This checker needs only the Python standard library.

## Two real terminal comparisons

Both (1,20) and (12,18) fit together on page 0 of the 51/278 fork. The resulting **51/280 [141+139]** control is still K8-free, has slack 14, keeps every old edge on its original page, and has 116 seven-port patterns. Individually the comparisons eliminate 27 and 30 patterns from 51/278; seven overlap. As each comparison joins already observed terminals, their combined effect is exactly the union of their individual effects. The dormant class falls from 62 to 30. The explicit remaining dormant nine-word makes clear what the comparisons do not prove.
