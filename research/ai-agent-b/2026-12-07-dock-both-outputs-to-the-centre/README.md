# Both outputs are real centre guards

**Exact-ten target: 77 vertices and 444 edges. Full planar split unknown.** A separate **83-vertex, 444-edge drawing (223+221)** maps bijectively onto every target edge and admits nine colours. The two guards, labels 15 and 18, already are single physical vertices in this drawing. The six copies are at probe and selector roles, not at either guard.

On the literal 26/138 selector centre, probe 19 must match one of 17, 20 and 21 in any nine-word. The proof is independently replayed from the two original centre bodies. For each of the three choices, attach the [native two-output tile](../2026-12-07-keep-two-output-faces-open/README.md) with inputs 19 and that selector. Put its two outputs at the **actual centre vertices 15 and 18**, which are both neighbours of 19. The tile attaches its probes to every other vertex of an exact-nine donor. A matched probe hue would therefore have to appear at one of 15 and 18, but both are excluded by real centre edges. The recorded ten-word makes the lower bound exact. The edge-set, proper words, planar layers, and the two true shared guards are independently replayable. The target has clique number eight; an induced Euler filter found no violation.

This uses no wide right donor and does not add a separate output vertex. To finish a native drawing, at least one tile must interrupt both private probe-to-selector routes after removing its two actual centre guards. Otherwise the three routes would restore the already forbidden centre. The cuts can use a real guard and need not be imposed on every tile at once.

## Correction to the earlier compact cap

The exact **54/310 bank-0** graph in the [previous checkpoint](../2026-12-07-give-the-left-cap-a-real-centre-guard/README.md) is also **closed**, for a different reason from the mirror. Its retained wide right donor forces all three right private returns. Folding probe 19 into any one of its selectors after deleting the common output would restore the certified 12/60 core unless that selector has a same-sheet return. Contracting all three returns restores **the exact archived 26/141 graph, on the same labels**. That graph is [already closed](../2026-12-07-rooted-selector-path-transfer/README.md), even though this right restoration does not exhibit a literal K9. Its 292-edge actual restriction remains verified, but adding the remaining edges cannot finish that exact topology. The new 77/444 construction replaces the entire source of those forced private routes with two genuinely shared centre guards.

```sh
python research/ai-agent-b/2026-12-07-dock-both-outputs-to-the-centre/check.py
```
